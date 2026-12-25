#!/usr/bin/env python3
"""Push local commits to GitHub through the Git Data API.

Fallback for when `git push` is blocked by a flaky local proxy. Uses the
credential stored by git (`git credential fill`) and rebuilds the same commit
object locally so refs stay aligned.

Usage: python tools/gh_push.py [--branch main] [--repo owner/name]
"""
from __future__ import annotations

import argparse
import base64
import json
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime

NO_PROXY = urllib.request.ProxyHandler({})
OPENER = urllib.request.build_opener(NO_PROXY)


def git(*args: str, input_bytes: bytes | None = None) -> bytes:
    r = subprocess.run(["git", *args], capture_output=True, input=input_bytes)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} failed: {r.stderr.decode('utf-8', 'replace')}")
    return r.stdout


def get_token() -> str:
    out = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        capture_output=True, text=True,
    ).stdout
    for line in out.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    raise SystemExit("no github token from git credential fill")


def api(token: str, method: str, path: str, payload: dict | None = None) -> dict:
    url = "https://api.github.com" + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with OPENER.open(req, timeout=60) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body.strip() else {}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:600]
        raise SystemExit(f"API {method} {path} -> {e.code}: {detail}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--branch", default="main")
    ap.add_argument("--repo", default="Bigmai-1234/AI-information-source")
    a = ap.parse_args()

    head = git("rev-parse", "HEAD").decode().strip()
    token = get_token()
    ref_path = f"/repos/{a.repo}/git/ref/heads/{a.branch}"
    remote = api(token, "GET", ref_path)["object"]["sha"]
    if remote == head:
        print("· remote already at HEAD", head)
        return

    # make sure the remote tip is known locally so we can diff against it
    chk = subprocess.run(["git", "cat-file", "-e", remote + "^{commit}"], capture_output=True)
    if chk.returncode != 0:
        git("fetch", "origin", a.branch)
    if subprocess.run(["git", "merge-base", "--is-ancestor", remote, head]).returncode != 0:
        raise SystemExit("remote is not an ancestor of HEAD; refusing to overwrite (rebase first)")

    # changed paths between remote tip and local HEAD
    raw = git("diff", "--name-status", "--no-renames", remote, head).decode("utf-8")
    entries = []
    for line in raw.splitlines():
        if not line.strip():
            continue
        status, path = line.split("\t", 1)
        if status == "D":
            entries.append({"path": path, "mode": "100644", "type": "blob", "sha": None})
            continue
        abs_path = subprocess.run(["git", "rev-parse", "--git-dir"], capture_output=True, text=True).stdout.strip()
        # read file bytes from the committed tree, not the worktree
        blob_bytes = subprocess.run(["git", "show", f"HEAD:{path}"], capture_output=True).stdout
        created = api(token, "POST", f"/repos/{a.repo}/git/blobs", {
            "content": base64.b64encode(blob_bytes).decode("ascii"),
            "encoding": "base64",
        })
        ls = git("ls-tree", "HEAD", "--", path).decode().split()
        mode = ls[0] if ls else "100644"
        entries.append({"path": path, "mode": mode, "type": "blob", "sha": created["sha"]})
        print("  blob", status, path)

    remote_tree = api(token, "GET", f"/repos/{a.repo}/git/commits/{remote}")["tree"]["sha"]
    tree = api(token, "POST", f"/repos/{a.repo}/git/trees", {
        "base_tree": remote_tree,
        "tree": entries,
    })
    print("  tree", tree["sha"], f"({len(entries)} changes)")

    fmt = "%an%n%ae%n%at%n%cn%n%ce%n%ct%n%cI"
    an, ae, at, cn, ce, ct, ciso = git("log", "-1", f"--format={fmt}", head).decode("utf-8").splitlines()
    # timezone offset as +HHMM
    offset = datetime.fromisoformat(ciso).strftime("%z")
    message = git("log", "-1", "--format=%B", head).decode("utf-8")
    if not message.endswith("\n"):
        message += "\n"

    # GitHub may normalize/strip the trailing newline; try both to keep SHAs identical
    new_sha = None
    for msg_candidate in (message, message.rstrip("\n")):
        created = api(token, "POST", f"/repos/{a.repo}/git/commits", {
            "message": msg_candidate,
            "tree": tree["sha"],
            "parents": [remote],
            "author": {"name": an, "email": ae, "date": datetime.fromtimestamp(int(at)).astimezone().isoformat()},
            "committer": {"name": cn, "email": ce, "date": datetime.fromtimestamp(int(ct)).astimezone().isoformat()},
        })
        new_sha = created["sha"]
        obj = (
            f"tree {tree['sha']}\nparent {remote}\n"
            f"author {an} <{ae}> {at} {offset}\n"
            f"committer {cn} <{ce}> {ct} {offset}\n\n{msg_candidate}"
        ).encode("utf-8")
        local_sha = subprocess.run(
            ["git", "hash-object", "-t", "commit", "--stdin"],
            input=obj, capture_output=True,
        ).stdout.decode().strip()
        if local_sha == new_sha:
            subprocess.run(["git", "hash-object", "-t", "commit", "-w", "--stdin"], input=obj, capture_output=True)
            break
    else:
        raise SystemExit(f"local commit object could not match remote sha {new_sha}")

    api(token, "PATCH", f"/repos/{a.repo}/git/refs/heads/{a.branch}", {"sha": new_sha, "force": False})
    git("update-ref", f"refs/heads/{a.branch}", new_sha)
    git("update-ref", f"refs/remotes/origin/{a.branch}", new_sha)
    print("✓ pushed", new_sha[:7], "to", a.repo, a.branch)


if __name__ == "__main__":
    main()
