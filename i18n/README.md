# 翻译说明 · Translations · Переклади

网站「光与晶格 · Lumen & Lattice」有中文、English、Українська 三个版本。**中文是原文**，英文和乌克兰文是 AI 翻译，两者不一致时以中文为准。

The site has Chinese, English and Ukrainian editions. **Chinese is the original**; the English and Ukrainian texts are AI translations, and where they differ the Chinese version prevails.

## 文件放在哪 · Where the files are

每个章节的译文和原文放在同一目录，文件名加语言后缀，因此仓库内的相对链接在译文里同样有效：

| 原文 Original | English | Українська |
|---|---|---|
| `docs/02-halide-perovskites.md` | `docs/02-halide-perovskites.en.md` | `docs/02-halide-perovskites.uk.md` |
| `math/derivations.md` | `math/derivations.en.md` | `math/derivations.uk.md` |
| `papers/key-papers.md` | `papers/key-papers.en.md` | `papers/key-papers.uk.md` |

术语统一见 [`termbase.md`](termbase.md)。网站界面文字（按钮、首页、论文库）在 `site/index.html` 的 `I18N` 对象里。

Terminology: [`termbase.md`](termbase.md). Interface strings (buttons, home page, papers library) live in the `I18N` object in `site/index.html`.

## 怎样检查译文 · How translations are checked

```bash
python3 scripts/check_i18n.py --all
```

脚本逐章比对原文与译文：标题数量与编号、显式锚点、每一个公式（逐字符）、全部链接、论文标题、表格形状、可信度标记 ✅ 📘 ⚠️、正文中的每一个数字；乌克兰文里出现俄语专用字母（ы э ъ ё）也会报错。网站构建依赖其中的标题与锚点一致性：三种语言的章节锚点相同，切换语言时页面停在同一节。

The checker compares each translation with its source: heading count and numbering, explicit anchors, every formula character for character, all links, paper titles, table shapes, evidence marks, and every number in the text; Russian-only letters in the Ukrainian text are errors. The site relies on identical anchors across languages, so switching language keeps the reader in the same section.

## 修改内容时 · When the content changes

1. 改中文原文；
2. 同步修改 `.en.md` 与 `.uk.md` 中对应段落；
3. `python3 scripts/check_i18n.py --all` 无错误；
4. `python3 scripts/build_site.py` 重新生成网站。缺少译文的章节会自动回退为中文并在构建时提示。

Edit the Chinese original, update the matching passages in the `.en.md` and `.uk.md` files, run the checker until it reports no errors, then rebuild the site. A chapter without a translation falls back to Chinese, and the build says so.
