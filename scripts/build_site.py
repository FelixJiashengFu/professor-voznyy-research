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

# OpenAlex titles lose sub/superscript markup ("CO 2"); restore the ones in this data set.
TITLE_FIX = [
    (r"\bCO 2\b", "CO₂"), ("Rb 2 HfCl 6", "Rb₂HfCl₆"), ("Bi 3+", "Bi³⁺"), ("Cs + Alloying", "Cs⁺ Alloying"),
    ("AgBi 2 I 7", "AgBi₂I₇"), ("19 F– 13 C", "¹⁹F–¹³C"), ("CdSe 1– x S x", "CdSe₁₋ₓSₓ"),
]
CHAPTER_NO = {f"{i:02d}": r for i, (r, *_rest) in enumerate(CHAPTERS[:8])}  # 00 bio … 07 methods
CHAPTER_NO.update({"08": "glossary", "09": "sources"})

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
    """Pull the leading H1 lines out: first = title, second (if any) = subtitle.
    A single bilingual H1 ("数学推导 · Mathematical Derivations") is split at its last " · "."""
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
    if len(h1) == 1 and " · " in h1[0]:
        head, _, tail = h1[0].rpartition(" · ")
        h1 = [head, tail]
    return (h1[0] if h1 else ""), (h1[1] if len(h1) > 1 else ""), "\n".join(lines[body_start:])


def plain(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment)).strip()


def label_tables(out: str) -> str:
    """Prepare tables for the stacked phone layout.

    Tables that would not fit a phone (4+ columns, a DOI column, or long cells) get class "stk";
    each of their body cells starts with a hidden <span class="lab"> holding its column header
    (as HTML, so MathJax can typeset it), shown as the cell's label on phones."""
    def one(m):
        tbl = m.group(0)
        heads = [re.sub(r'<span class="ev [^"]*"[^>]*>.*?</span>', "", h, flags=re.S).strip()
                 for h in re.findall(r"<th(?:\s[^>]*)?>(.*?)</th>", tbl, re.S)]
        if not heads:
            return tbl
        cells = [plain(c) for c in re.findall(r"<td(?:\s[^>]*)?>(.*?)</td>", tbl, re.S)]
        long_cells = cells and sum(len(c) for c in cells) / len(cells) > 28
        if not (len(heads) >= 4 or "https://doi.org" in tbl or long_cells):
            return tbl

        def row(r):
            k = -1

            def cell(c):
                nonlocal k
                k += 1
                h = heads[k] if k < len(heads) else ""
                key = html.escape(plain(h), quote=True)
                lab = f'<span class="lab">{h}</span>' if h else ""
                return f'<td data-l="{key}"{c.group(1) or ""}>{lab}'
            return re.sub(r"<td(\s[^>]*)?>", lambda c: cell(c), r.group(0))
        tbl = re.sub(r"<tr>.*?</tr>", row, tbl, flags=re.S)
        return tbl.replace("<table>", '<table class="stk">', 1)
    return re.sub(r"<table>.*?</table>", one, out, flags=re.S)


def fix_title(t: str) -> str:
    for a, b in TITLE_FIX:
        t = re.sub(a, b, t) if a.startswith("\\b") else t.replace(a, b)
    return t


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
    heads: dict[str, list] = {}
    meta = []

    # pass 1: render, collect anchors
    for route, src, label, colour in CHAPTERS:
        raw = (ROOT / src).read_text(encoding="utf-8")
        title, subtitle, body = split_titles(raw)
        body, store = protect_math(body)
        out = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists", "nl2br"], output_format="html")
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
        heads[route] = [(i, plain(t)) for i, t in re.findall(r'<h[23] id="([^"]+)">(.*?)</h[23]>', out, re.S)]
        for i in sorted(ids):  # sorted: deterministic site.json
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

        def section_id(target, sec):
            pat = re.compile(re.escape(sec) + r"(?:\.?\s|\.?$)")
            return next((i for i, t in heads.get(target, []) if pat.match(t)), None)

        def relabel(m):  # "01 §2.1" / "docs/04" -> "量子点 §2.1", pointing at the section
            href, text = m.group(1), m.group(2)
            t = re.match(r"^(?:<code>)?(?:docs/)?(\d\d)(?:</code>)?(.*)$", text, re.S)
            if not t or t.group(1) not in CHAPTER_NO:
                return m.group(0)
            target = CHAPTER_NO[t.group(1)]
            rest = t.group(2)
            if rest.strip() and not rest.strip().startswith("§"):
                rest = ""  # e.g. "04 机器学习": the chapter label already says it
            new_href = href
            sec = re.search(r"§\s*(\d+(?:\.\d+)?)", rest)
            if href == target and sec:
                sid = section_id(target, sec.group(1))
                new_href = sid or href
            return f'<a href="#{new_href}">{labels[target]}{rest}</a>'

        out = re.sub(r'<a href="#([^"]+)">((?:<code>)?(?:docs/)?\d\d(?:</code>)?[^<]*)</a>', relabel, out)
        out = out.replace('<a href="#papers">index-by-year.md</a> 与 <a href="#papers">index-by-topic.md</a>',
                          '<a href="#papers">论文库</a>')
        out = out.replace('<a href="#papers"><code>data/openalex_works.psv</code></a>',
                          '<code>data/openalex_works.psv</code>（即本站<a href="#papers">论文库</a>的数据）')
        if route == "glossary":  # bare chapter numbers in the last column become links
            def see(m):
                parts = re.split(r"\s*[,，、]\s*", m.group(2))
                if not all(re.fullmatch(r"\d\d", x) and x in CHAPTER_NO for x in parts):
                    return m.group(0)
                links = "、".join(f'<a href="#{CHAPTER_NO[x]}">{labels[CHAPTER_NO[x]]}</a>' for x in parts)
                return f"{m.group(1)}{links}</td>"
            out = re.sub(r'(<td[^>]*>)([0-9 ,，、]+)</td>(?=\s*</tr>)', see, out)
        for k, v in EVIDENCE.items():
            out = out.replace(k + "️", v) if k == "⚠" else out
            out = out.replace(k, v)
        out = label_tables(out)
        out = re.sub(r"<table( class=\"stk\")?>", lambda m: f'<div class="scroll">{m.group(0)}', out)
        out = out.replace("</table>", "</table></div>")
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
            "ti": fix_title(r["title"].strip()), "tags": r["tags"], "dev": r["devices"],
            "j": r["type"] in main_types and not r["dup"], "dup": r["dup"],
        }, ensure_ascii=False))
    (SITE / "papers.json").write_text("[\n" + ",\n".join(recs) + "\n]\n", encoding="utf-8")

    tags = {t[0]: {"zh": t[1], "en": t[2]} for t in build_index.TAGS}
    tags["OTHER"] = {"zh": build_index.OTHER[1], "en": build_index.OTHER[2]}
    gloss = (SITE / "content" / "glossary.html").read_text(encoding="utf-8")
    counts = {"glossary": gloss.count("<tr>") - 1,
              "derivations": len(re.findall(r"^## \d+\.", (ROOT / "math/derivations.md").read_text(encoding="utf-8"), re.M)),
              "records": len(recs)}
    site = {"chapters": meta, "anchors": anchors, "tags": tags, "repo": REPO, "counts": counts,
            "snapshot": "2026-12-04", "openalex": "A5051815230"}
    (SITE / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")

    # offline.js：直接双击 site/index.html（file://）时浏览器不许 fetch 本地文件，
    # 所以把同样的数据再以 <script> 的形式存一份，只在 file:// 下才加载。
    # offline.js lets the page work when opened straight from disk (file://), where fetch() of local
    # files is blocked. index.html loads it only under file://; over http(s) it is never requested.
    bundle = {"site.json": site, "papers.json": json.loads((SITE / "papers.json").read_text(encoding="utf-8"))}
    for m in meta:
        bundle[f"content/{m['route']}.html"] = (SITE / "content" / f"{m['route']}.html").read_text(encoding="utf-8")
    payload = json.dumps(bundle, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (SITE / "offline.js").write_text("// 自动生成 · generated by scripts/build_site.py — do not edit\n"
                                    f"window.__OFFLINE={payload};\n", encoding="utf-8")
    print(f"chapters={len(meta)} anchors={len(anchors)} papers={len(recs)}")


if __name__ == "__main__":
    build()
