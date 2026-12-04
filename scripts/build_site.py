#!/usr/bin/env python3
"""Build the Lumen & Lattice website (site/) from the Markdown sources.

生成 site/content/*.html（各章节）、site/site.json（路由/锚点/章节元数据）、site/papers.json（论文库）。
site/index.html 为手写的外壳（导航、首页、论文库、公式渲染），不由本脚本生成。

Requires:  pip install markdown
Run:       python3 scripts/build_site.py
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "scripts"))
import build_index  # noqa: E402

# route, source, nav label, thread colour key
CHAPTERS = [
    ("bio", "docs/00-biography.md", "履历", "INK"),
    ("qd", "docs/01-colloidal-quantum-dots.md", "量子点", "QD"),
    ("perovskite", "docs/02-halide-perovskites.md", "钙钛矿", "PVK"),
    ("catalysis", "docs/03-electrocatalysis.md", "电催化", "CAT"),
    ("ml", "docs/04-machine-learning-materials.md", "机器学习", "ML"),
    ("batteries", "docs/05-batteries-energy-storage.md", "电池", "BAT"),
    ("early", "docs/06-early-work.md", "早期工作", "SURF"),
    ("methods", "docs/07-dft-and-methods.md", "DFT 方法", "INK"),
    ("math", "math/derivations.md", "数学推导", "INK"),
    ("key-papers", "papers/key-papers.md", "关键论文", "INK"),
    ("stats", "papers/statistics.md", "统计", "INK"),
    ("glossary", "docs/08-glossary.md", "术语表", "INK"),
    ("sources", "docs/09-sources-and-methodology.md", "来源与方法", "INK"),
]
# Markdown files that have no page of their own map onto a route.
ALIASES = {
    "README.md": "home",
    "papers/index-by-year.md": "papers",
    "papers/index-by-topic.md": "papers",
    "data/openalex_works.psv": "papers",
}
REPO = "https://github.com/FelixJiashengFu/professor-voznyy-research"

EVIDENCE = {
    "✅": '<span class="ev ok" title="已对照原文摘要或官方页面核实">已核实</span>',
    "📘": '<span class="ev bg" title="教科书级背景知识，不是对该论文的断言">背景</span>',
    "⚠️": '<span class="ev wa" title="推断，或未能对照原文核实">待核实</span>',
    "⚠": '<span class="ev wa" title="推断，或未能对照原文核实">待核实</span>',
}

DISPLAY = re.compile(r"\$\$(.+?)\$\$", re.S)
INLINE = re.compile(r"(?<![\\$])\$(?!\$)([^$\n]+?)(?<!\\)\$")


def protect_math(text: str):
    store: list[str] = []

    def keep(m):
        store.append(m.group(0))
        return f"@@MATH{len(store) - 1}@@"

    text = DISPLAY.sub(keep, text)
    text = INLINE.sub(keep, text)
    return text, store


def restore_math(text: str, store: list[str]) -> str:
    return re.sub(r"@@MATH(\d+)@@", lambda m: html.escape(store[int(m.group(1))], quote=False), text)


def split_titles(md_text: str):
    """Pull the leading H1 lines out: first = title, second (if any) = subtitle."""
    lines = md_text.splitlines()
    h1 = []
    body_start = 0
    for i, line in enumerate(lines):
        if line.startswith("# "):
            h1.append(line[2:].strip())
            body_start = i + 1
            continue
        if line.strip() == "" and h1 and i < 4:
            continue
        if h1:
            body_start = i
            break
    return (h1[0] if h1 else ""), (h1[1] if len(h1) > 1 else ""), "\n".join(lines[body_start:])


def route_of(path: Path) -> str | None:
    rel = path.resolve().relative_to(ROOT).as_posix()
    for route, src, *_ in CHAPTERS:
        if src == rel:
            return route
    return ALIASES.get(rel)


def build():
    SITE.mkdir(exist_ok=True)
    (SITE / "content").mkdir(exist_ok=True)
    anchors: dict[str, str] = {}
    explicit: dict[str, set[str]] = {}
    rendered: dict[str, str] = {}
    meta = []

    # pass 1: render, collect anchors
    for route, src, label, colour in CHAPTERS:
        raw = (ROOT / src).read_text(encoding="utf-8")
        title, subtitle, body = split_titles(raw)
        body, store = protect_math(body)
        out = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists"], output_format="html")
        out = restore_math(out, store)
        ids = set(re.findall(r'<a id="([^"]+)"', out))
        explicit[route] = ids
        out = re.sub(r'<a id="([^"]+)"', lambda m: f'<a id="{route}-{m.group(1)}"', out)
        n = 0

        def head_id(m):
            nonlocal n
            n += 1
            hid = f"{route}-s{n}"
            anchors[hid] = route
            return f'<{m.group(1)} id="{hid}">'

        out = re.sub(r"<(h[23])>", head_id, out)
        for i in ids:
            anchors[f"{route}-{i}"] = route
        rendered[route] = (src, out)
        title = re.sub(r"^\d\d · ", "", title)
        meta.append({"route": route, "label": label, "colour": colour, "title": title, "subtitle": subtitle, "src": src})

    # pass 2: rewrite links, evidence badges, table wrappers
    for route, (src, out) in rendered.items():
        base = (ROOT / src).parent

        def fix_href(m):
            href = m.group(1)
            if re.match(r"^(https?:|mailto:)", href):
                return f'href="{href}" target="_blank" rel="noopener"'
            path, _, frag = href.partition("#")
            target = route if not path else route_of(base / path)
            if target is None:  # a repo file without a page: link to GitHub
                rel = (base / path).resolve().relative_to(ROOT).as_posix()
                return f'href="{REPO}/blob/main/{rel}" target="_blank" rel="noopener"'
            if frag and frag in explicit.get(target, set()):
                return f'href="#{target}-{frag}"'
            return f'href="#{target}"'

        out = re.sub(r'href="([^"]+)"', fix_href, out)
        labels = {c["route"]: c["label"] for c in meta}
        labels.update(home="首页", papers="论文库")

        def fix_text(m):  # "<code>math/derivations.md#brus</code>" -> readable label
            target = m.group(1).split("-")[0] if m.group(1) not in labels else m.group(1)
            target = next((r for r in labels if m.group(1) == r or m.group(1).startswith(r + "-")), target)
            return f'<a href="#{m.group(1)}">{labels.get(target, "相关章节")}</a>'

        out = re.sub(r'<a href="#([^"]+)"><code>[^<]*\.md[^<]*</code></a>', fix_text, out)
        for k, v in EVIDENCE.items():
            out = out.replace(k + "️", v) if k == "⚠" else out
            out = out.replace(k, v)
        out = out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
        (SITE / "content" / f"{route}.html").write_text(out, encoding="utf-8")

    # papers.json — one record per line
    rows = build_index.load()
    rows.sort(key=lambda r: (-r["year"], -r["cited_by"]))
    main_types = {"article", "review", "letter"}
    seen: set[str] = set()
    for r in sorted(rows, key=lambda r: (r["type"] not in main_types, -r["cited_by"])):
        r["dup"] = build_index.is_dup(r, seen)
    recs = []
    for r in rows:
        recs.append(json.dumps({
            "y": r["year"], "c": r["cited_by"], "t": r["type"], "d": r["doi"], "v": r["venue"],
            "n": r["n_authors"], "p": r["voznyy_pos"], "fa": r["first_author"], "la": r["last_author"],
            "ti": r["title"].strip(), "tags": r["tags"], "dev": r["devices"],
            "j": r["type"] in main_types and not r["dup"], "dup": r["dup"],
        }, ensure_ascii=False))
    (SITE / "papers.json").write_text("[\n" + ",\n".join(recs) + "\n]\n", encoding="utf-8")

    tags = {t[0]: {"zh": t[1], "en": t[2]} for t in build_index.TAGS}
    tags["OTHER"] = {"zh": build_index.OTHER[1], "en": build_index.OTHER[2]}
    site = {"chapters": meta, "anchors": anchors, "tags": tags, "repo": REPO,
            "snapshot": "2026-12-04", "openalex": "A5051815230"}
    (SITE / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"chapters={len(meta)} anchors={len(anchors)} papers={len(recs)}")


if __name__ == "__main__":
    build()
