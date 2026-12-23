#!/usr/bin/env python3
"""Rebuild index.html, data/wikis.csv and data/categories.json from data/wikis.json.

Usage:  python tools/build_index.py
"""
from __future__ import annotations

import csv
import html
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
WIKIS_JSON = DATA_DIR / "wikis.json"
CATS_JSON = DATA_DIR / "categories.json"
CSV_PATH = DATA_DIR / "wikis.csv"
TEMPLATE = ROOT / "tools" / "template.html"
INDEX = ROOT / "index.html"
MARKER = "/*__WIKI_DATA__*/"
REPO_URL = "https://github.com/Bigmai-1234/AI-information-source"

CSV_HEADER = [
    "归档时间", "标题", "类别", "收录方式", "简介", "标签",
    "来源平台", "来源作者", "发布时间", "来源链接", "附图", "Wiki 路径",
]

HEADING_RE = re.compile(r"^(#{1,4})\s+(.*)$")
UL_RE = re.compile(r"^\s*[-*+]\s+(.*)$")
OL_RE = re.compile(r"^\s*\d+[.)]\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
HR_RE = re.compile(r"^(-{3,}|\*{3,}|_{3,})$")
STASH_RE = re.compile(r"\x00(\d+)\x00")
PUNCT_TAIL = ".,;:!?)]}'\"。，；：！？、）】》」』"


# --------------------------------------------------------------------------- #
# Minimal Markdown -> HTML (headings, lists, tables, quotes, code, links, bold)
# --------------------------------------------------------------------------- #
def strip_frontmatter(md: str) -> str:
    if md.startswith("---"):
        m = re.match(r"^---\s*\n.*?\n---\s*\n?", md, flags=re.S)
        if m:
            return md[m.end():]
    return md


def resolve_url(url: str, base: str) -> str:
    if re.match(r"^(https?:|mailto:|#|data:)", url):
        return url
    rel = url[2:] if url.startswith("./") else url
    return f"{base.rstrip('/')}/{rel}" if base else rel


def render_inline(text: str, base: str = "") -> str:
    stash: list[str] = []

    def put(fragment: str) -> str:
        stash.append(fragment)
        return f"\x00{len(stash) - 1}\x00"

    def img(m: re.Match) -> str:
        src = html.escape(resolve_url(m.group(2), base), quote=True)
        alt = html.escape(html.unescape(re.sub(r"<[^>]+>", "", m.group(1))), quote=True)
        return put(f'<img src="{src}" alt="{alt}" loading="lazy">')

    def link(m: re.Match) -> str:
        href = html.escape(resolve_url(m.group(2), base), quote=True)
        label = render_inline(m.group(1), base)
        return put(f'<a href="{href}" target="_blank" rel="noopener">{label}</a>')

    # 1. images & links first (their inner text is rendered recursively)
    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", img, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)

    # 2. escape everything else
    text = html.escape(text, quote=False)

    # 3. inline code
    text = re.sub(r"`([^`\n]+)`", lambda m: put(f"<code>{m.group(1)}</code>"), text)

    # 4. bare URLs -> clickable, keep trailing punctuation outside the link
    def bare(m: re.Match) -> str:
        raw, trail = m.group(1), ""
        while raw and raw[-1] in PUNCT_TAIL:
            trail = raw[-1] + trail
            raw = raw[:-1]
        if not raw:
            return trail
        href = raw.replace("&amp;", "&amp;")
        return put(f'<a href="{href}" target="_blank" rel="noopener">{raw}</a>') + trail

    text = re.sub(r"(https?://[^\s\x00<]+)", bare, text)

    # 5. emphasis
    text = re.sub(r"\*\*([^*\n]+)\*\*", lambda m: put(f"<strong>{m.group(1)}</strong>"), text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", lambda m: put(f"<em>{m.group(1)}</em>"), text)

    # 6. restore
    text = STASH_RE.sub(lambda m: stash[int(m.group(1))], text)
    return text


def split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def md_to_html(md: str, base: str = "", skip_title: bool = False) -> str:
    md = strip_frontmatter(md.replace("\r\n", "\n"))
    lines = md.split("\n")
    out: list[str] = []
    i, n = 0, len(lines)
    skipped_h1 = not skip_title

    while i < n:
        raw, s = lines[i], lines[i].strip()
        if not s:
            i += 1
            continue

        # code fence
        if s.startswith("```"):
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue

        # heading
        m = HEADING_RE.match(s)
        if m:
            level = len(m.group(1))
            i += 1
            if level == 1 and not skipped_h1:
                skipped_h1 = True
                continue
            out.append(f"<h{level}>{render_inline(m.group(2), base)}</h{level}>")
            continue

        # blockquote
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote><p>" + render_inline(" ".join(x for x in buf if x), base) + "</p></blockquote>")
            continue

        # table
        if "|" in s and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            header = split_row(s)
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_row(lines[i]))
                i += 1
            parts = ['<div class="table-wrap"><table><thead><tr>']
            parts += [f"<th>{render_inline(c, base)}</th>" for c in header]
            parts.append("</tr></thead><tbody>")
            for r in rows:
                r = (r + [""] * len(header))[: len(header)]
                parts.append("<tr>" + "".join(f"<td>{render_inline(c, base)}</td>" for c in r) + "</tr>")
            parts.append("</tbody></table></div>")
            out.append("".join(parts))
            continue

        # horizontal rule
        if HR_RE.match(s):
            i += 1
            out.append("<hr>")
            continue

        # lists
        if UL_RE.match(raw) or OL_RE.match(raw):
            ordered = bool(OL_RE.match(raw))
            item_re = OL_RE if ordered else UL_RE
            items: list[str] = []
            while i < n and lines[i].strip():
                mm = item_re.match(lines[i])
                if not mm:
                    break
                items.append(render_inline(mm.group(1), base))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{it}</li>" for it in items) + f"</{tag}>")
            continue

        # paragraph
        buf = [s]
        i += 1
        while i < n and lines[i].strip():
            nxt = lines[i]
            ns = nxt.strip()
            if HEADING_RE.match(ns) or ns.startswith((">", "```")):
                break
            if UL_RE.match(nxt) or OL_RE.match(nxt):
                break
            if "|" in ns and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
                break
            buf.append(ns)
            i += 1
        out.append("<p>" + "<br>".join(render_inline(x, base) for x in buf) + "</p>")

    return "\n".join(out)


# --------------------------------------------------------------------------- #
# Build
# --------------------------------------------------------------------------- #
def load_wikis() -> list[dict]:
    if not WIKIS_JSON.exists():
        return []
    data = json.loads(WIKIS_JSON.read_text(encoding="utf-8"))
    return data.get("wikis", []) if isinstance(data, dict) else list(data)


def build() -> dict:
    wikis = load_wikis()
    wikis.sort(key=lambda w: w.get("archived_at", ""), reverse=True)

    cats_old = json.loads(CATS_JSON.read_text(encoding="utf-8")) if CATS_JSON.exists() else {}
    cats_new: dict[str, dict] = {}
    enriched: list[dict] = []

    for w in wikis:
        cat = w.get("category") or "未分类"
        slug = w.get("category_slug") or (cats_old.get(cat) or {}).get("slug") or "misc"
        w["category"] = cat
        w["category_slug"] = slug
        w["capture"] = w.get("capture") if w.get("capture") in ("copy", "summary") else "copy"

        c = cats_new.setdefault(cat, {"slug": slug, "count": 0, "latest": ""})
        c["count"] += 1
        c["latest"] = max(c["latest"], (w.get("archived_at") or "")[:10])

        wiki_path = w.get("wiki") or ""
        md_file = ROOT / wiki_path if wiki_path else None
        md = md_file.read_text(encoding="utf-8") if md_file and md_file.exists() else ""
        base = Path(wiki_path).parent.as_posix() if wiki_path else ""

        # the cover is already shown as the modal hero -> drop its markdown line
        md = re.sub(
            r"^\s*!\[[^\]]*\]\((?:\./)?cover\.(?:jpe?g|png|webp|gif)\)\s*$",
            "", md, flags=re.M,
        )
        content_html = md_to_html(md, base=base, skip_title=True) if md else ""
        content_text = html.unescape(re.sub(r"<[^>]+>", " ", content_html))
        content_text = re.sub(r"\s+", " ", content_text).strip()

        item = dict(w)
        item["content_html"] = content_html
        item["content_text"] = content_text
        enriched.append(item)

    cats_sorted = sorted(cats_new.items(), key=lambda kv: (-kv[1]["count"], kv[0]))
    categories = [{"name": k, **v} for k, v in cats_sorted]
    CATS_JSON.write_text(json.dumps(cats_new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "repo": REPO_URL,
        "total": len(enriched),
        "categories": categories,
        "wikis": enriched,
    }

    # index.html (data embedded so it works from file:// and GitHub Pages alike)
    js = json.dumps(payload, ensure_ascii=False, indent=2).replace("</", "<\\/")
    template = TEMPLATE.read_text(encoding="utf-8")
    if MARKER not in template:
        raise SystemExit(f"template is missing the data marker: {MARKER}")
    INDEX.write_text(template.replace(MARKER, js), encoding="utf-8", newline="\n")

    # record table as CSV (UTF-8 BOM so Excel opens it cleanly)
    with CSV_PATH.open("w", encoding="utf-8-sig", newline="") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(CSV_HEADER)
        for w in enriched:
            src = w.get("source") or {}
            wr.writerow([
                w.get("archived_at", ""), w.get("title", ""), w.get("category", ""),
                "综述+链接" if w.get("capture") == "summary" else "原文复制",
                w.get("summary", ""), " / ".join(w.get("tags") or []),
                src.get("platform", ""), src.get("author", ""), src.get("published_at", ""),
                src.get("url", ""), w.get("image", ""), w.get("wiki", ""),
            ])
    return payload


if __name__ == "__main__":
    p = build()
    print(f"built index.html · {p['total']} wiki(s) · {len(p['categories'])} category(ies)")
