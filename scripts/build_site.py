#!/usr/bin/env python3
"""Build the Lumen & Lattice website (site/) from the Markdown sources.

生成 site/content/{zh,en,uk}/*.html（各章节，三种语言）、site/site.json（路由/锚点/章节元数据）、site/papers.json（论文库）。
英文、乌克兰文译文与原文放在一起：docs/02-halide-perovskites.en.md、docs/02-halide-perovskites.uk.md；缺译文时回退到中文。
Translations sit next to their source (…/name.en.md, …/name.uk.md); a missing one falls back to the Chinese original.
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

LANGS = ("zh", "en", "uk")  # 中文原文 + 英文、乌克兰文译文 · Chinese original + English and Ukrainian translations

# Navigation labels of the translated editions (the Chinese ones are in CHAPTERS).
NAV = {
    "en": {"bio": "Biography", "qd": "Quantum dots", "perovskite": "Perovskites", "catalysis": "Catalysis",
           "ml": "Machine learning", "batteries": "Batteries", "early": "Early work", "methods": "DFT methods",
           "math": "Derivations", "key-papers": "Key papers", "stats": "Statistics", "glossary": "Glossary",
           "sources": "Sources"},
    "uk": {"bio": "Біографія", "qd": "Квантові точки", "perovskite": "Перовскіти", "catalysis": "Електрокаталіз",
           "ml": "Машинне навчання", "batteries": "Акумулятори", "early": "Ранні роботи", "methods": "Методи DFT",
           "math": "Математика", "key-papers": "Ключові статті", "stats": "Статистика", "glossary": "Глосарій",
           "sources": "Джерела"},
}
PAGES = {"zh": {"home": "首页", "papers": "论文库"}, "en": {"home": "Home", "papers": "Papers"},
         "uk": {"home": "Головна", "papers": "Публікації"}}
RELATED = {"zh": "相关章节", "en": "related chapter", "uk": "пов’язаний розділ"}
LIST_SEP = {"zh": "、", "en": ", ", "uk": ", "}
PSV_NOTE = {"zh": "（即本站{papers}的数据）", "en": " (the data behind this site's {papers} page)",
            "uk": " (дані сторінки «{papers}» цього сайту)"}
# Evidence badges: label, tooltip
EVIDENCE_TEXT = {
    "zh": {"ok": ("已核实", "已对照原文摘要或官方页面核实"), "bg": ("背景", "教科书级背景知识，不是对该论文的断言"),
           "wa": ("待核实", "推断，或未能对照原文核实")},
    "en": {"ok": ("Verified", "Checked against the paper's abstract or an official page"),
           "bg": ("Background", "Textbook background, not a claim about this paper"),
           "wa": ("Unverified", "An inference, or a detail not checked against the original paper")},
    "uk": {"ok": ("Перевірено", "Звірено з анотацією статті або з офіційною сторінкою"),
           "bg": ("Довідка", "Знання рівня підручника, а не твердження про цю статтю"),
           "wa": ("Не перевірено", "Припущення або деталь, не звірена з оригінальною статтею")},
}
# Ukrainian names of the topic tags (Chinese and English ones live in build_index.TAGS)
TAG_UK = {
    "QD": "Колоїдні квантові точки та нанокристали", "PVK": "Металогалогенідні перовскіти",
    "CAT": "Електрокаталіз та уловлювання вуглецю", "BAT": "Акумулятори та накопичення енергії",
    "ML": "Машинне навчання та обчислювальний пошук матеріалів", "SURF": "Наука про поверхню та самоорганізовані моношари",
    "THEORY": "Теорія електронної структури: квантові точки, графен, тверді розчини", "OTHER": "Інші спільні роботи",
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


def translated(src: str, lang: str) -> str:
    """docs/02-halide-perovskites.md -> docs/02-halide-perovskites.en.md (zh is the source itself)."""
    return src if lang == "zh" else re.sub(r"\.md$", f".{lang}.md", src)


def single_title(md_text: str):
    """Translations carry one H1 ("# 02 · Title"); everything after it is the body."""
    lines = md_text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return line[2:].strip(), "", "\n".join(lines[i + 1:])
    return "", "", md_text


def evidence_html(lang: str) -> dict[str, str]:
    e = EVIDENCE_TEXT[lang]
    span = lambda cls, key: f'<span class="ev {cls}" title="{html.escape(e[key][1], quote=True)}">{e[key][0]}</span>'
    return {"✅": span("ok", "ok"), "📘": span("bg", "bg"), "⚠️": span("wa", "wa"), "⚠": span("wa", "wa")}


def render_language(lang: str, anchors: dict[str, str] | None):
    """Render all chapters in one language. Returns (meta per route, html per route, anchors)."""
    found: dict[str, str] = {}
    explicit: dict[str, set[str]] = {}
    rendered: dict[str, tuple[str, str]] = {}
    heads: dict[str, list] = {}
    meta: dict[str, dict] = {}

    # pass 1: render, collect anchors
    for route, src, label, colour in CHAPTERS:
        path = ROOT / translated(src, lang)
        fallback = not path.exists()
        if fallback:
            print(f"WARNING [{lang}] {translated(src, lang)} missing: using the Chinese original", file=sys.stderr)
            path = ROOT / src
        raw = path.read_text(encoding="utf-8")
        title, subtitle, body = (split_titles if lang == "zh" or fallback else single_title)(raw)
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
            found[hid] = route
            return f'<{m.group(1)} id="{hid}">'

        out = re.sub(r"<(h[23])>", head_id, out)
        heads[route] = [(i, plain(t)) for i, t in re.findall(r'<h[23] id="([^"]+)">(.*?)</h[23]>', out, re.S)]
        for i in sorted(ids):  # sorted: deterministic site.json
            found[f"{route}-{i}"] = route
        rendered[route] = (src, out)
        title = re.sub(r"^\d\d · ", "", title)
        meta[route] = {"label": label if lang == "zh" else NAV[lang][route], "title": title, "subtitle": subtitle}
        if fallback:
            meta[route]["fallback"] = True
    if anchors is not None and set(found) != set(anchors):
        diff = sorted(set(found) ^ set(anchors))
        print(f"WARNING [{lang}] anchors differ from the Chinese original: {diff[:12]}", file=sys.stderr)

    # pass 2: rewrite links, evidence badges, table wrappers
    labels = {r: m["label"] for r, m in meta.items()}
    labels.update(PAGES[lang])
    pages = {}
    for route, (src, out) in rendered.items():
        base = (ROOT / src).parent  # translations resolve links exactly like their source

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

        def fix_text(m):  # "<code>math/derivations.md#brus</code>" -> readable label
            target = next((r for r in labels if m.group(1) == r or m.group(1).startswith(r + "-")), None)
            return f'<a href="#{m.group(1)}">{labels.get(target, RELATED[lang])}</a>'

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
        out = re.sub(r'<a href="#papers">(?:<code>)?index-by-year\.md(?:</code>)?</a>\s*(?:与|和|and|та|і|й)\s*'
                     r'<a href="#papers">(?:<code>)?index-by-topic\.md(?:</code>)?</a>',
                     f'<a href="#papers">{labels["papers"]}</a>', out)
        out = out.replace('<a href="#papers"><code>data/openalex_works.psv</code></a>',
                          '<code>data/openalex_works.psv</code>' + PSV_NOTE[lang].format(papers=f'<a href="#papers">{labels["papers"]}</a>'))
        if route == "glossary":  # bare chapter numbers in the last column become links
            def see(m):
                parts = re.split(r"\s*[,，、]\s*", m.group(2))
                if not all(re.fullmatch(r"\d\d", x) and x in CHAPTER_NO for x in parts):
                    return m.group(0)
                links = LIST_SEP[lang].join(f'<a href="#{CHAPTER_NO[x]}">{labels[CHAPTER_NO[x]]}</a>' for x in parts)
                return f"{m.group(1)}{links}</td>"
            out = re.sub(r'(<td[^>]*>)([0-9 ,，、]+)</td>(?=\s*</tr>)', see, out)
        ev = evidence_html(lang)
        out = out.replace("⚠️", ev["⚠️"])
        for k in ("✅", "📘", "⚠"):
            out = out.replace(k, ev[k])
        out = label_tables(out)
        out = re.sub(r"<table( class=\"stk\")?>", lambda m: f'<div class="scroll">{m.group(0)}', out)
        out = out.replace("</table>", "</table></div>")
        pages[route] = out
    return meta, pages, found


def build():
    SITE.mkdir(exist_ok=True)
    for old in (SITE / "content").glob("*.html"):  # pre-i18n layout kept chapters directly in content/
        old.unlink()
    metas, pages, anchors = {}, {}, None
    for lang in LANGS:
        metas[lang], pages[lang], found = render_language(lang, anchors)
        if anchors is None:
            anchors = found
        out_dir = SITE / "content" / lang
        out_dir.mkdir(parents=True, exist_ok=True)
        for route, out in pages[lang].items():
            (out_dir / f"{route}.html").write_text(out, encoding="utf-8")

    meta = [{"route": route, "colour": colour, "src": src, **{lang: metas[lang][route] for lang in LANGS}}
            for route, src, label, colour in CHAPTERS]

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

    tags = {t[0]: {"zh": t[1], "en": t[2], "uk": TAG_UK[t[0]]} for t in build_index.TAGS}
    tags["OTHER"] = {"zh": build_index.OTHER[1], "en": build_index.OTHER[2], "uk": TAG_UK["OTHER"]}
    counts = {"glossary": pages["zh"]["glossary"].count("<tr>") - 1,
              "derivations": len(re.findall(r"^## \d+\.", (ROOT / "math/derivations.md").read_text(encoding="utf-8"), re.M)),
              "records": len(recs)}
    site = {"langs": list(LANGS), "chapters": meta, "anchors": anchors, "tags": tags, "repo": REPO, "counts": counts,
            "snapshot": "2026-12-04", "openalex": "A5051815230"}
    (SITE / "site.json").write_text(json.dumps(site, ensure_ascii=False, indent=1), encoding="utf-8")

    # offline.js：直接双击 site/index.html（file://）时浏览器不许 fetch 本地文件，
    # 所以把同样的数据再以 <script> 的形式存一份，只在 file:// 下才加载。
    # offline.js lets the page work when opened straight from disk (file://), where fetch() of local
    # files is blocked. index.html loads it only under file://; over http(s) it is never requested.
    bundle = {"site.json": site, "papers.json": json.loads((SITE / "papers.json").read_text(encoding="utf-8"))}
    for lang in LANGS:
        for route in pages[lang]:
            bundle[f"content/{lang}/{route}.html"] = pages[lang][route]
    payload = json.dumps(bundle, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    (SITE / "offline.js").write_text("// 自动生成 · generated by scripts/build_site.py — do not edit\n"
                                    f"window.__OFFLINE={payload};\n", encoding="utf-8")
    missing = [f"{lang}:{c['route']}" for c in meta for lang in LANGS if c[lang].get("fallback")]
    print(f"chapters={len(meta)} anchors={len(anchors)} papers={len(recs)} langs={','.join(LANGS)}"
          + (f" untranslated={len(missing)}" if missing else ""))


if __name__ == "__main__":
    build()
