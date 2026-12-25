#!/usr/bin/env python3
"""Add (or update) one wiki entry and rebuild everything.

Steps: create wikis/<category>/<slug>/ -> copy cover -> write README.md ->
update data/wikis.json -> rebuild index.html + CSV -> (optional) git commit & push.

Usage:
    python tools/add_wiki.py --spec path/to/spec.json [--push]

Spec fields:
    title          required, ~10 chars content summary
    category       display name, e.g. "设计规范"
    category_slug  folder name, e.g. "design-spec" (auto-derived when omitted)
    slug           entry folder name (auto-derived from title when omitted)
    summary        one or two sentences shown on the card
    capture        "copy" (default) for podcasts / tweets / self-media posts whose
                   content is copied, or "summary" for websites / GitHub repos
                   (write a review and record the link only)
    source         {platform, url, author, published_at}
    tags           [..]
    image          {path, alt} or "path"   (at most one image -> cover.*)
    content_file   path to markdown, or inline "content"
    archived_at    optional ISO time, defaults to now
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index  # noqa: E402

DATA_DIR = ROOT / "data"
WIKIS_JSON = DATA_DIR / "wikis.json"
CATS_JSON = DATA_DIR / "categories.json"
WIKI_DIR = ROOT / "wikis"
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".gif"}


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")


def resolve_category_slug(name: str, explicit: str | None, cats: dict) -> str:
    if explicit:
        return slugify(explicit) or explicit
    known = (cats.get(name) or {}).get("slug")
    if known:
        return known
    ascii_slug = slugify(name)
    if ascii_slug:
        return ascii_slug
    return "cat-" + hashlib.md5(name.encode("utf-8")).hexdigest()[:6]


def resolve_wiki_slug(title: str, explicit: str | None) -> str:
    if explicit:
        return slugify(explicit) or explicit
    ascii_slug = slugify(title)
    if len(ascii_slug) >= 3:
        return ascii_slug[:48]
    return "w-" + hashlib.md5(title.encode("utf-8")).hexdigest()[:8]


def run(cmd: list[str]) -> None:
    print("$", " ".join(cmd))
    code = subprocess.run(cmd, cwd=ROOT).returncode
    if code != 0:
        raise SystemExit(f"command failed ({code}): {' '.join(cmd)}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Add or update one wiki entry.")
    ap.add_argument("--spec", required=True, help="path to spec.json")
    ap.add_argument("--push", action="store_true", help="git add/commit/push after building")
    ap.add_argument("--message", default=None, help="custom commit message")
    args = ap.parse_args()

    spec = json.loads(Path(args.spec).read_text(encoding="utf-8"))

    title = (spec.get("title") or "").strip()
    if not title:
        raise SystemExit("spec.title is required")
    if not 4 <= len(title) <= 14:
        print(f"! note: title is {len(title)} chars (target is about 10)")

    category = (spec.get("category") or "未分类").strip()
    summary = (spec.get("summary") or "").strip()
    capture = (spec.get("capture") or "copy").strip()
    if capture not in ("copy", "summary"):
        raise SystemExit('spec.capture must be "copy" or "summary"')
    src = spec.get("source") or {}
    if not src.get("url") and not (src.get("platform") or src.get("author")):
        raise SystemExit("spec.source.url is required (or set platform/author for text material)")

    cats = json.loads(CATS_JSON.read_text(encoding="utf-8")) if CATS_JSON.exists() else {}
    cat_slug = resolve_category_slug(category, spec.get("category_slug"), cats)
    slug = resolve_wiki_slug(title, spec.get("slug"))
    wiki_id = spec.get("id") or slug

    entry_dir = WIKI_DIR / cat_slug / slug
    entry_dir.mkdir(parents=True, exist_ok=True)

    # ---- content -------------------------------------------------------- #
    content = spec.get("content") or ""
    if spec.get("content_file"):
        content = Path(spec["content_file"]).read_text(encoding="utf-8")
    content = content.replace("\r\n", "\n").strip() + "\n"
    if not re.search(r"^#\s+\S", content, flags=re.M):
        content = f"# {title}\n\n" + content

    # ---- cover (at most one image per wiki) ------------------------------ #
    image_rel, image_alt = "", ""
    img = spec.get("image")
    if isinstance(img, str):
        img = {"path": img}
    if img and img.get("path"):
        img_path = Path(img["path"]).resolve()
        if not img_path.exists():
            raise SystemExit(f"image not found: {img_path}")
        ext = img_path.suffix.lower()
        if ext not in IMAGE_EXTS:
            raise SystemExit(f"unsupported image type: {ext}")
        for old in entry_dir.glob("cover.*"):
            old.unlink()
        cover_name = "cover" + (".jpg" if ext == ".jpeg" else ext)
        shutil.copyfile(img_path, entry_dir / cover_name)
        image_rel = f"wikis/{cat_slug}/{slug}/{cover_name}"
        image_alt = (img.get("alt") or title).strip()

    # ---- README.md with frontmatter -------------------------------------- #
    archived_at = spec.get("archived_at") or now_iso()
    fm = [
        "---",
        f"title: {title}",
        f"category: {category}",
        f"source: {src.get('url', '')}",
    ]
    if src.get("author"):
        fm.append(f"author: {src['author']}")
    if src.get("published_at"):
        fm.append(f"published: {src['published_at']}")
    fm.append(f"archived: {archived_at}")
    fm.append(f"capture: {capture}")
    if spec.get("tags"):
        fm.append("tags: [" + ", ".join(spec["tags"]) + "]")
    if image_rel:
        fm.append(f"image: {Path(image_rel).name}")
    fm.append("---")
    (entry_dir / "README.md").write_text("\n".join(fm) + "\n\n" + content, encoding="utf-8", newline="\n")

    # ---- record table ---------------------------------------------------- #
    data = json.loads(WIKIS_JSON.read_text(encoding="utf-8")) if WIKIS_JSON.exists() else {"wikis": []}
    if isinstance(data, list):
        data = {"wikis": data}
    wikis = [w for w in data.get("wikis", []) if w.get("id") != wiki_id]
    wikis.append({
        "id": wiki_id,
        "title": title,
        "category": category,
        "category_slug": cat_slug,
        "summary": summary,
        "capture": capture,
        "source": {
            "platform": src.get("platform", ""),
            "author": src.get("author", ""),
            "url": src.get("url", ""),
            "published_at": src.get("published_at", ""),
        },
        "tags": spec.get("tags") or [],
        "image": image_rel,
        "image_alt": image_alt,
        "wiki": f"wikis/{cat_slug}/{slug}/README.md",
        "archived_at": archived_at,
    })
    wikis.sort(key=lambda w: w.get("archived_at", ""), reverse=True)
    data["wikis"] = wikis
    data["updated_at"] = now_iso()
    WIKIS_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    # ---- rebuild --------------------------------------------------------- #
    payload = build_index.build()
    print(f"✓ wiki    : {title} ({len(title)} chars)")
    print(f"✓ capture : {capture}")
    print(f"✓ folder  : wikis/{cat_slug}/{slug}/")
    print(f"✓ cover   : {image_rel or '(none)'}")
    print(f"✓ index   : {payload['total']} wiki(s) / {len(payload['categories'])} category(ies)")

    # ---- sync ------------------------------------------------------------ #
    if args.push:
        msg = args.message or f"wiki: {title}"
        run(["git", "add", "-A"])
        staged = subprocess.run(
            ["git", "status", "--porcelain"], cwd=ROOT,
            capture_output=True, text=True, encoding="utf-8",
        ).stdout.strip()
        if staged:
            run(["git", "commit", "-m", msg])
        else:
            print("· nothing to commit")
        run(["git", "push"])
        print("✓ pushed to origin")


if __name__ == "__main__":
    main()
