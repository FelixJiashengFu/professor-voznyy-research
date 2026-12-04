#!/usr/bin/env python3
"""Check that a translated chapter keeps the structure and facts of its Chinese source.

检查译文（英文 / 乌克兰文）是否与中文原文结构一致、事实不丢失。网站构建依赖这些不变量：
标题数量与编号、显式锚点、公式、链接、表格形状、可信度标记、数字。

Usage:
    python3 scripts/check_i18n.py docs/02-halide-perovskites.md docs/02-halide-perovskites.en.md
    python3 scripts/check_i18n.py --all          # every chapter that has translations

Exit code 1 if any ERROR is found. WARNINGs need a human (or translator) look but may be fine.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTER_SOURCES = [
    "docs/00-biography.md", "docs/01-colloidal-quantum-dots.md", "docs/02-halide-perovskites.md",
    "docs/03-electrocatalysis.md", "docs/04-machine-learning-materials.md", "docs/05-batteries-energy-storage.md",
    "docs/06-early-work.md", "docs/07-dft-and-methods.md", "math/derivations.md", "papers/key-papers.md",
    "papers/statistics.md", "docs/08-glossary.md", "docs/09-sources-and-methodology.md",
]
LANGS = ("en", "uk")

DISPLAY = re.compile(r"\$\$(.+?)\$\$", re.S)
INLINE = re.compile(r"(?<![\\$])\$(?!\$)([^$\n]+?)(?<!\\)\$")
CJK = re.compile(r"[\u3000-\u303f\u3400-\u9fff\uff00-\uffef]")
CYR = re.compile(r"[\u0400-\u04ff]")
RUSSIAN_ONLY = re.compile(r"[ыЫэЭъЪёЁ]")
NUM = re.compile(r"(?<![A-Za-z0-9.])\d+(?:[.,]\d+)*(?=(?:st|nd|rd|th)\b|(?![A-Za-z0-9]))")  # CJK/Cyrillic neighbours and English ordinals are fine


def translated_path(src: str, lang: str) -> str:
    return re.sub(r"\.md$", f".{lang}.md", src)


def strip_code_blocks(t: str) -> str:
    return re.sub(r"```.*?```", "", t, flags=re.S)


def split_math(t: str):
    disp = DISPLAY.findall(t)
    t2 = DISPLAY.sub(" ", t)
    inl = INLINE.findall(t2)
    rest = INLINE.sub(" ", t2)
    return disp, inl, rest


def math_pattern(m: str) -> re.Pattern:
    """A source formula as a regex: \\text{…} groups that contain Chinese may be translated."""
    parts = re.split(r"(\\text\{[^{}]*\})", m)
    out = []
    for p in parts:
        if p.startswith("\\text{") and CJK.search(p):
            out.append(r"\\text\{[^{}]*\}")
        else:
            out.append(re.escape(p))
    return re.compile("^" + "".join(out) + "$", re.S)


def headings(t: str):
    hs = []
    for line in t.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            hs.append((len(m.group(1)), m.group(2).strip()))
    return hs


def heading_prefix(text: str) -> str:
    m = re.match(r"^((?:\d+(?:\.\d+)*\.?)|(?:[A-Z]\.))(?=\s)", text)
    return m.group(1).rstrip(".") if m else ""


def links(t: str):
    md = re.findall(r"\]\(([^)\s]+)\)", t)
    html = re.findall(r'href="([^"]+)"', t)
    return md + html


def doi_link_texts(t: str):
    return re.findall(r"\[([^\]]+)\]\((https://doi\.org/[^)\s]+)\)", t)


def tables(t: str):
    """Shape of each table: (columns, body rows)."""
    shapes, cur = [], None
    for line in t.splitlines():
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c for c in re.split(r"(?<!\\)\|", s[1:-1])]
            if cur is None:
                cur = [len(cells), -1]  # header row; separator row brings it to 0
            else:
                cur[1] += 1
        else:
            if cur is not None:
                shapes.append(tuple(cur))
                cur = None
    if cur is not None:
        shapes.append(tuple(cur))
    return shapes


def numbers(t: str) -> set[str]:
    t = re.sub(r"\]\([^)]*\)", "]", t)          # link targets
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r'<a id="[^"]*">', " ", t)
    return set(NUM.findall(t))


def check(src_path: Path, tr_path: Path, lang: str):
    errors: list[str] = []
    warns: list[str] = []
    src = strip_code_blocks(src_path.read_text(encoding="utf-8"))
    tr = strip_code_blocks(tr_path.read_text(encoding="utf-8"))

    # 1. H1
    sh, th = headings(src), headings(tr)
    s_h1 = [h for lvl, h in sh if lvl == 1]
    t_h1 = [h for lvl, h in th if lvl == 1]
    if len(t_h1) != 1:
        errors.append(f"H1: expected exactly 1 title line ('# …'), found {len(t_h1)}")
    else:
        m = re.match(r"^(\d\d) · ", s_h1[0]) if s_h1 else None
        if m and not t_h1[0].startswith(m.group(0)):
            errors.append(f"H1: must keep the chapter prefix '{m.group(0)}' (found '{t_h1[0][:30]}')")
    if not tr.lstrip().startswith("# "):
        errors.append("H1: the file must start with the '# ' title line")

    # 2. H2-H6: same count, order, levels and numbering
    s_sub = [(lvl, heading_prefix(h)) for lvl, h in sh if lvl > 1]
    t_sub = [(lvl, heading_prefix(h)) for lvl, h in th if lvl > 1]
    if len(s_sub) != len(t_sub):
        errors.append(f"Headings: source has {len(s_sub)} sub-headings (##…), translation has {len(t_sub)}")
    for i, (a, b) in enumerate(zip(s_sub, t_sub)):
        if a != b:
            st = [h for lvl, h in sh if lvl > 1][i]
            tt = [h for lvl, h in th if lvl > 1][i]
            errors.append(f"Heading #{i + 1}: level/number differ — source '{'#' * a[0]} {st[:50]}' vs translation '{'#' * b[0]} {tt[:50]}'")
            break

    # 3. explicit anchors
    sa, ta = re.findall(r'<a id="([^"]+)"', src), re.findall(r'<a id="([^"]+)"', tr)
    if sa != ta:
        errors.append(f"Anchors <a id>: source {sa} vs translation {ta}")

    # 4. math, character for character (Chinese inside \text{} may be translated)
    sd, si, s_rest = split_math(src)
    td, ti, t_rest = split_math(tr)
    for kind, a, b in (("display $$…$$", sd, td), ("inline $…$", si, ti)):
        if len(a) != len(b):
            errors.append(f"Math {kind}: source has {len(a)}, translation has {len(b)}")
            # find first divergence to help
            for j, (x, y) in enumerate(zip(a, b)):
                if not math_pattern(x).match(y):
                    errors.append(f"  first difference at {kind} #{j + 1}: source ${x[:70]}$ vs translation ${y[:70]}$")
                    break
            continue
        for j, (x, y) in enumerate(zip(a, b)):
            if not math_pattern(x).match(y):
                errors.append(f"Math {kind} #{j + 1} changed: source ${x[:80]}$ vs translation ${y[:80]}$")

    # 5. links
    sl, tl = Counter(links(src)), Counter(links(tr))
    if sl != tl:
        missing = sl - tl
        extra = tl - sl
        if missing:
            errors.append(f"Links missing in translation: {dict(missing)}")
        if extra:
            errors.append(f"Links not in source: {dict(extra)}")
    sdoi, tdoi = Counter(doi_link_texts(src)), Counter(doi_link_texts(tr))
    if sdoi != tdoi:
        for (text, url) in (sdoi - tdoi):
            if CJK.search(text):
                continue  # a Chinese description, not a paper title: it is translated
            errors.append(f"DOI link text must stay as in source (paper titles are not translated): [{text}]({url})")

    # 6. tables
    if tables(src) != tables(tr):
        errors.append(f"Tables (columns, body rows): source {tables(src)} vs translation {tables(tr)}")

    # 7. evidence marks
    for mark in ("✅", "📘", "⚠"):
        a, b = src.count(mark), tr.count(mark)
        if a != b:
            errors.append(f"Evidence mark {mark}: source {a}, translation {b}")

    # 8. numbers (outside math and URLs): every number in the source must survive
    sn, tn = numbers(s_rest), numbers(t_rest)
    for n in set(re.findall(r"(?<![\d.])(\d+(?:\.\d+)?)\s*万", s_rest)):  # Chinese 万 = 10⁴
        v = float(n) * 1e4
        alts = {f"{v / 1e6:g}", f"{int(v):,}", str(int(v))}
        if alts & tn:
            sn.discard(n)
            tn -= alts
    lost = sorted(sn - tn, key=lambda x: (len(x), x))
    if lost:
        errors.append(f"Numbers in source but not in translation: {lost}")
    new = sorted(tn - sn, key=lambda x: (len(x), x))
    if new:
        warns.append(f"Numbers in translation but not in source (check they are not invented): {new}")

    # 9. script / language hygiene
    for n, line in enumerate(tr.splitlines(), 1):
        if CJK.search(line):
            warns.append(f"line {n}: contains Chinese characters: {line.strip()[:80]}")
    if lang == "en":
        for n, line in enumerate(tr.splitlines(), 1):
            if CYR.search(line):
                errors.append(f"line {n}: Cyrillic in the English translation: {line.strip()[:80]}")
    if lang == "uk":
        for n, line in enumerate(tr.splitlines(), 1):
            if RUSSIAN_ONLY.search(line):
                errors.append(f"line {n}: Russian-only letter (ы э ъ ё) in Ukrainian text: {line.strip()[:80]}")
        if len(CYR.findall(t_rest)) < 0.3 * len(re.findall(r"[A-Za-z\u0400-\u04ff]", t_rest)):
            warns.append("Less than 30% of the letters are Cyrillic: is the text really translated?")

    # 10. inline code spans should stay the same (paths, identifiers)
    sc, tc = Counter(re.findall(r"`([^`\n]+)`", s_rest)), Counter(re.findall(r"`([^`\n]+)`", t_rest))
    if sc != tc:
        if sc - tc:
            warns.append(f"Code spans missing or changed: {dict(sc - tc)}")
        if tc - sc:
            warns.append(f"Code spans not in source: {dict(tc - sc)}")
    return errors, warns


def main(argv: list[str]) -> int:
    pairs = []
    if argv[:1] == ["--all"]:
        for s in CHAPTER_SOURCES:
            for lang in LANGS:
                t = translated_path(s, lang)
                if (ROOT / t).exists():
                    pairs.append((s, t, lang))
    elif len(argv) == 2:
        s, t = argv
        m = re.search(r"\.(en|uk)\.md$", t)
        if not m:
            print("translation file name must end in .en.md or .uk.md")
            return 2
        pairs.append((s, t, m.group(1)))
    else:
        print(__doc__)
        return 2
    bad = 0
    for s, t, lang in pairs:
        sp, tp = (ROOT / s if not Path(s).is_absolute() else Path(s)), (ROOT / t if not Path(t).is_absolute() else Path(t))
        if not tp.exists():
            print(f"✗ {t}: missing")
            bad += 1
            continue
        errors, warns = check(sp, tp, lang)
        status = "✗" if errors else "✓"
        print(f"{status} {t}: {len(errors)} error(s), {len(warns)} warning(s)")
        for e in errors:
            print(f"   ERROR   {e}")
        for w in warns:
            print(f"   WARNING {w}")
        bad += bool(errors)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
