# 术语库 · Termbase · Термінологічна база (中文 → English / Українська)

Translators of the 13 chapters use this file so that English (`.en.md`) and Ukrainian (`.uk.md`) stay consistent across files. The Chinese source is authoritative. If this termbase disagrees with the source, follow the source's meaning and report the conflict.

Order of precedence: (1) never-translate items (§1.1), (2) this termbase, (3) English that the Chinese source already gives next to a term (paper titles, group names, and so on), (4) your own judgment.

---

## 0. Final decisions (these override anything below that disagrees)

1. **Eponyms in Ukrainian use the established Ukrainian forms**, inflected as usual, wherever such a form is standard in Ukrainian physics and chemistry: стоксів зсув (Stokes shift), рівняння Нернста, рівняння Батлера — Фольмера, рівняння / нахил Тафеля, теорія Маркуса, ферстерівське резонансне перенесення енергії (FRET), межа Шоклі — Квайссера, рівняння Кона — Шема, фактор толерантності Гольдшмідта, іонні радіуси Шеннона, аналіз зарядів за Бейдером, дебаївська довжина екранування, кислота / основа Льюїса, співвідношення Нернста — Ейнштейна, стрибки Міллера — Абрахамса, рівняння Арреніуса, енергія Гіббса, рівняння Шредінгера, метод Гартрі — Фока, поправка Габбарда (DFT+U), правило Вегарда, ізотерма Ленгмюра, побудова Вульфа, оже-рекомбінація, рівень Фермі, борівський радіус, кулонівський, ван-дер-ваальсів, гауссів, баєсів, гамільтоніан. Names without an established Ukrainian form in this field stay in Latin script and are not inflected: «рівняння Brus», «модель LaMer», «механізм Mars–van Krevelen». People (authors, collaborators, the professor) always stay in Latin script in citations and running text, e.g. Sargent, Nørskov, Voznyy.
2. **English ordinals are fine** ("4th author", "1st"): the checker now reads them. Ukrainian «4-й автор» as before.
3. **Chinese 万:** write the natural form — EN "about 9.85 million single-point calculations", UK «близько 9.85 млн одноточкових розрахунків». The checker accepts it.
4. **Chinese DOI link texts** (the three descriptions in `papers/key-papers.md` item 36) are descriptions, not titles: translate the link text itself (keep the URL). Real paper titles in DOI links stay byte-identical, as before.
5. **`papers/key-papers.md` entry format:** each entry keeps its bold citation line. Below it, write **one paragraph in the target language** that contains every fact from both the Chinese summary line and the italic *English key result* line, and **drop the separate italic English line**. EN may build on the existing English line; UK translates the Chinese line and adds any fact found only in the English line. The format note becomes EN "Each entry: citation, then the key results in one paragraph." and UK «Формат запису: посилання, далі основні результати одним абзацом.»
6. **Navigation label for the papers library:** EN "Papers" (UK «Публікації» as below).
7. **The professor's name:** in the Ukrainian biography, first mention «Олександр Возний (Oleksandr Voznyy)»; everywhere else "Voznyy" in Latin script.
8. **Glossary** (`docs/08-glossary.md`): follow §2.1's note — column 1 stays the Chinese term; EN column 2 English term; UK column 2 «Український термін (English term)»; columns 3–4 translated; the "见" column keeps its chapter numbers and links unchanged.

## 1. Style rules

### 1.1 Both languages

- **Never translate:** paper titles, journal names, author names, DOIs and URLs, chemical formulas (PbS, CsPbI₃, Li₂CO₃@LLO), code spans and file paths, LaTeX math, `<a id="…">` anchors, software, model, dataset and award names (ProDosNet, GemNet-OC, SchNet, CGCNN, GFN1-xTB, Psi4, OC20/OC22, QM9, Materials Project, Strem Chemicals Award…), and named groups and programs (Clean Energy Lab, Nanomaterials for Energy Group, Quantum Theory Group, Climate Positive Energy Initiative, Acceleration Consortium, Lawson Climate Institute, U of T News).
- **DOI link texts stay byte-identical.** The checker compares every `[text](https://doi.org/…)` pair, so a changed link text is an error. Write your translation outside the brackets. Exception (§0.4): three DOI link texts in `papers/key-papers.md` item 36 are Chinese descriptions, not titles (`III–V QD 单分散与去氧化 (MATSUS 2025)`, `CsPbBr₃ QD 激子精细结构 (nanoGe 2021)`, `纳米晶表面化学与激子精细结构 (nanoGe 2019)`). Translate the link text itself and keep the URL: EN "III–V QD monodispersity and oxide removal (MATSUS 2025)", "Exciton fine structure of CsPbBr₃ QDs (nanoGe 2021)", "Nanocrystal surface chemistry and exciton fine structure (nanoGe 2019)"; UK «Монодисперсність і видалення оксиду в III–V QD (MATSUS 2025)», «Тонка структура екситона в QD CsPbBr₃ (nanoGe 2021)», «Хімія поверхні нанокристалів і тонка структура екситона (nanoGe 2019)».
- **Math:** copy every `$…$` and `$$…$$` character for character. The only Chinese inside math is `\text{原子单位}` (docs/07): EN `\text{atomic units}`, UK `\text{атомні одиниці}`.
- **Evidence marks ✅ 📘 ⚠️:** keep exactly as many as the source has, in the same places. Do not add marks, not even in legend lines.
- **Numbers:** keep every number as digits, formatted exactly as in the source: `0.37`, `62,331`, `52561`, `600 ± 40`, `10¹⁶`, `1/670`, ISO dates `2026-12-04`, `2025-04`. The checker matches numbers as tokens, so:
  - Never write a number out in words ("five times" ✗, "5×" or "5 times" ✓; UK «п’ять разів» ✗, «5 разів» ✓).
  - Ordinals are fine (§0.2): EN "4th author", "(Voznyy: 12th of 22 authors)"; UK «4-й автор».
  - Leave a space between a number and its unit ("1500 h", "2 V", not "1500h").
  - Chinese 万 (§0.3): `约 985 万次单点计算` → EN "about 9.85 million single-point calculations", UK «близько 9.85 млн одноточкових розрахунків».
- **Headings:** keep the level and number of every heading. A two-language heading (`## 2. 化学原理 · Chemistry principles`) becomes one heading in the target language (`## 2. Chemistry principles`, `## 2. Хімічні засади`). The file has exactly one H1 line, starting with the source's `NN · ` prefix where there is one (see §2.1). Drop the second, English-only H1 line that chapters 01–07 have.
- **Paired Chinese/English sentences** (statistics, sources, glossary headers): write the sentence once in the target language and check that every number from both versions is still there. Exception (§0.5): in `papers/key-papers.md` each entry's Chinese summary line and italic *English key result* line merge into one paragraph in the target language, and the separate italic English line is dropped.
- **Tables:** same number of columns and rows as the source. Translate the cells, not the structure.
- **The roadmap code block in docs/04:** translate the Chinese descriptions inside it and keep the journal and preprint names (ACS Nano, Nature, Matter, AFM, Patterns, npj, Digital Discovery, Nat Commun, PRX Intelligence, ChemRxiv, Zenodo).
- **Eponyms:** people stay in Latin script (Sargent, Nørskov, Xie & Grossman, Rau). In Ukrainian, eponymous terms use the established Ukrainian form listed in §0.1 (стоксів зсув, межа Шоклі — Квайссера, рівняння Кона — Шема, рівняння Нернста, ферстерівське перенесення енергії, дебаївська довжина екранування, …); names with no established Ukrainian form stay in Latin and are not inflected («рівняння Brus», «модель LaMer», «механізм Mars–van Krevelen», «час Sand»). Where a row in §3 still shows a Latin eponym that §0.1 lists in Ukrainian form, §0.1 wins.
- **Citations:** keep "et al." in both languages ("Nørskov 等人" → "Nørskov et al."). Keep the italic journal abbreviations exactly as written.
- **本库** (this repository or collection) → EN "this collection", UK «ця збірка». **深度解析** → EN "deep dive", UK «докладний розбір».

### 1.2 English

- US spelling: color, behavior, center, modeling, labeling, optimize, analyze, catalyze, favorable, neighbor, aluminum, sulfur, cesium, gray. Paper titles keep their own spelling ("high-colour-purity").
- Clear academic register, third person ("Voznyy showed…"). Avoid hype ("groundbreaking"). Keep the hedges the source has (⚠️ passages say "inferred from the title", "see the original paper").
- Sentence-case headings and titles: "Why it matters", "Colloidal quantum dots: surface chemistry, traps, and optoelectronic devices". Proper nouns and acronyms keep their capitals.
- Use the serial (Oxford) comma. Use "and" in prose; use "&" only in short UI labels and thread names.
- Use an en dash for ranges ("2–10 nm") and in two-name eponyms (Kohn–Sham, Miller–Abrahams). Use spaced em dashes for parenthetical breaks — like this.
- Hyphenate compound modifiers: "metal-halide perovskites", "first-principles calculations", "solution-processed films". Write "density functional theory" without a hyphen.
- Keep source forms such as CO₂RR, C₂₊ and $\mathrm{I_{Pb}}$ with their subscripts.
- Quotation marks: straight double quotes "…". Commas and periods go inside the closing quotation mark (US style), also after verbatim quotations; colons and semicolons go outside.
- Comparison signs: no space when the sign belongs to one number ("≥4.2 V", "<225 mV", ">500 h", "~2400 citations", "≈2.4 eV"); spaces when it links two quantities ("Pb:S > 1", "FF > 80%", "FE ≈ 70%").
- Write "vs" without a period ("0.09 V vs RHE", "zinc blende vs rock salt"). Paper titles keep their own form.
- Bulleted list items end with a period, also where the Chinese source ends them with "；". Reference-only fragments (a description plus a DOI link) may stay unpunctuated as in the source.

### 1.3 Ukrainian

- **Register and orthography:** standard literary Ukrainian, scientific register, current orthography (Український правопис 2019). Points that matter here:
  - «проєкт», «проєкція», «проєкційний» (with є)
  - «ґ» where established: «ґратка», «підґратка», «надґратка»
  - «пів» joined to the next word: «півширина», «піввисота»
  - active participles in -увальний/-ний, not -учий/-ючий: «лімітувальна стадія», «сканувальна мікроскопія», «пасивувальний шар», «визначальний»
  - synthetic comparatives: «вищий», «найвищий» (not «більш високий», «самий високий»)
- **Quotation marks:** «…», with „…“ for quotes inside quotes. **Apostrophe:** the typographic ’ (U+2019) everywhere (зв’язок, об’єм, бар’єр). Do not mix it with ASCII `'`.
- **Units in running prose are Cyrillic:** нм, мкм, Å, еВ, меВ, В, мВ, К, °C, мА/см², мВт/см², кд/м², мА·год/г, мВ/дек, г/моль, кДж/моль, М (mol/L), см⁻³, с, пс, хв, год, діб (days). Keep `ppm`, `C` (C-rate, «0.2 C») and `1 sun`. **Never** change units inside LaTeX math (`$\mathrm{cm^{-3}}$` stays). Symbols of quantities stay Latin or Greek in prose (Voc, Jsc, FF, η, μ, E_g). Only the unit becomes Cyrillic: «Voc 1.13 В».
- **Number format is machine-checked:** keep the decimal point and the source's grouping exactly («0.37 В», «47,500», «52561»). Do not switch to decimal commas or spaced thousands. "40–60% RH" → «за відносної вологості 40–60%». "V vs RHE" → «В відносно RHE».
- **Acronyms:** keep the Latin acronym (DFT, CQD, QD, OER, HER, CO₂RR, NRR, GNN, MLIP, MLFF, PDOS, DOS, SAM, LED, EQE, PLQY, NMR, XPS, STM, MD, AIMD, NEB, SOC, CEI, SEI, MOF, AI, ML…). Give the Ukrainian expansion at the first use in each file, as in «теорія функціонала густини (DFT)». Do not use the Cyrillic acronyms ТФГ, КТ, ЯМР, ШІ, СД. Acronyms are not inflected: «плівки CQD», «моделі GNN».
- **No Russian letters (ы, э, ъ, ё), no Russian words, no surzhyk.** Common traps and their fixes:

| ✗ (Russianism or calque) | ✓ Use instead |
|---|---|
| плотність | густина (густина станів, густина струму, густина енергії) |
| решітка, ячейка | ґратка, комірка |
| кривизна | кривина |
| окислення, окислювач | окиснення, окисник |
| перенос (заряду, енергії) | перенесення |
| мобільність (носіїв) | рухливість |
| надпотенціал | перенапруга |
| розмірність (of a system, 2D/3D) | вимірність |
| кінцевий (finite) | скінченний |
| безперервний (in math) | неперервний |
| часткова похідна | частинна похідна |
| рішення (of an equation) | розв’язок (рішення = decision; розчин = chemical solution) |
| вірогідність (probability) | ймовірність |
| напруга (mechanical stress) | напруження (напруга = voltage) |
| еластичний (elastic constant) | пружний (тензор пружності) |
| помилка (of a model or measurement) | похибка |
| представлення (representation) | подання |
| являється | є |
| при умові, по формулі, по даним | за умови, за формулою, за даними |
| у залежності від | залежно від |
| співпадати | збігатися |
| в якості | як |
| приводити до (lead to) | призводити до |
| складати (amount to) | становити |
| даний (this) | цей |
| скануюча, лімітуюча, визначаючий | сканувальна, лімітувальна, визначальний |
| циклювання (= floor sanding) for battery cycling | цикли заряду–розряду, циклічна стабільність |

- **Latin-script names in Ukrainian sentences** are not inflected. Choose constructions that do not need a case ending: «група Sargent», «у роботах Voznyy», «Voznyy — 4-й автор».
- **Numeral agreement:** 1 стаття, 2–4 статті, 5+ статей (21 стаття, 22 статті, 25 статей); 1 цитування, 5 цитувань. In tables and labels, prefer «Цитування: 52561».
- **Abbreviations:** e.g. → «наприклад», i.e. → «тобто», see → «див.», cf. → «пор.».

### 1.4 The professor's name in Ukrainian

Use «Олександр Возний» once, at the first mention in `docs/00-biography.uk.md`, as «Олександр Возний (Oleksandr Voznyy)». Everywhere else, including citations and other chapters, write "Voznyy" in Latin script.

How the spelling was checked:

- The public CV cited in 00 gives the name only in Latin script ("Oleksandr Voznyy").
- His 2004 paper in the Russian-language journal Физика и техника полупроводников (English edition *Semiconductors*, DOI 10.1134/1.1682332) names the authors as "А.В. Возный, В.Г. Дейбук", Chernivtsi National University. That is the Russian form of the name.
- The Ukrainian counterpart of Russian Александр Возный is Олександр Возний: Russian -ый corresponds to Ukrainian -ий.
- "Oleksandr" is the Ukrainian romanization; the Russian one would be "Aleksandr". "Voznyy" is the romanization of Возний with и → y and й → y (BGN/PCGN style). The 2010 official Ukrainian system would give "Voznyi".
- Возний is a genuine Ukrainian surname: «возний» was a court official, and Возний is a character in Kotliarevsky's «Наталка Полтавка».

This check found no source where he spells the name in Ukrainian Cyrillic himself. Confidence is high, but it is not documentary proof.

---

## 2. Site vocabulary

### 2.1 Chapter titles (the H1 line of each translated file)

| 中文 | English | Українська |
|---|---|---|
| 00 · 学术履历 · Academic Biography | 00 · Academic biography | 00 · Наукова біографія |
| 01 · 胶体量子点：表面化学、陷阱态与光电器件 | 01 · Colloidal quantum dots: surface chemistry, traps, and optoelectronic devices | 01 · Колоїдні квантові точки: хімія поверхні, пастки та оптоелектронні пристрої |
| 02 · 金属卤化物钙钛矿：缺陷、维度与稳定性 | 02 · Metal-halide perovskites: defects, dimensionality, and stability | 02 · Металогалогенідні перовскіти: дефекти, вимірність і стабільність |
| 03 · 电催化与碳捕集：从吸附能到选择性 | 03 · Electrocatalysis and carbon capture: from adsorption energies to selectivity | 03 · Електрокаталіз та уловлювання вуглецю: від енергій адсорбції до селективності |
| 04 · 机器学习与计算材料发现 | 04 · Machine learning and computational materials discovery | 04 · Машинне навчання та обчислювальний пошук нових матеріалів |
| 05 · 电池与储能：正极、电解质与界面 | 05 · Batteries and energy storage: cathodes, electrolytes, and interfaces | 05 · Акумулятори та накопичення енергії: катоди, електроліти та міжфазні межі |
| 06 · 早期工作（2003–2011）：合金、表面与纳米结构的电子理论 | 06 · Early work (2003–2011): electronic theory of alloys, surfaces, and nanostructures | 06 · Ранні роботи (2003–2011): електронна теорія твердих розчинів, поверхонь і наноструктур |
| 07 · 计算方法：密度泛函理论及其在 Voznyy 工作中的用法 | 07 · Computational methods: density functional theory and its use in Voznyy's work | 07 · Обчислювальні методи: теорія функціонала густини та її застосування в роботах Voznyy |
| 数学推导 · Mathematical Derivations | Mathematical derivations | Виведення формул |
| 关键论文逐篇解读 · Annotated Key Papers | Annotated key papers | Ключові статті з коментарями |
| 统计 · Statistics | Statistics | Статистика |
| 术语表 · Glossary（中 ↔ EN） | Glossary (Chinese ↔ English) | Глосарій (китайська ↔ українська ↔ англійська) |
| 来源与方法 · Sources & Methodology | Sources and methodology | Джерела та методологія |
| 光与晶格 · Lumen & Lattice (site name) | Lumen & Lattice | Lumen & Lattice (brand name, not translated) |

Notes:
- 04: the source's second H1 line ("Machine Learning for Materials & Molecular Discovery") differs from the Chinese title. The title above follows the Chinese.
- Glossary: keep column 1 as the Chinese term, since that is what the glossary maps from (CJK warnings are expected there). The EN file keeps column 2 in English. The UK file puts «Український термін (English term)» in column 2, for example «Колоїдна квантова точка (colloidal quantum dot, CQD)». Columns 3–4 are translated.

### 2.2 Navigation labels

| 中文 | English | Українська |
|---|---|---|
| 首页 (home) | Home | Головна |
| 履历 (bio) | Biography | Біографія |
| 量子点 (qd) | Quantum dots | Квантові точки |
| 钙钛矿 (perovskite) | Perovskites | Перовскіти |
| 电催化 (catalysis) | Catalysis | Електрокаталіз |
| 机器学习 (ml) | Machine learning | Машинне навчання |
| 电池 (batteries) | Batteries | Акумулятори |
| 早期工作 (early) | Early work | Ранні роботи |
| DFT 方法 (methods) | DFT methods | Методи DFT |
| 数学推导 (math) | Derivations | Математика |
| 论文库 (papers library) | Papers | Публікації |
| 关键论文 (key-papers) | Key papers | Ключові статті |
| 统计 (stats) | Statistics | Статистика |
| 术语表 (glossary) | Glossary | Глосарій |
| 来源与方法 (sources) | Sources | Джерела |

"Machine learning" and «Машинне навчання» have 16 characters. If the layout needs ≤ 14, use "ML" in both languages.

### 2.3 Research threads (tags QD, PVK, CAT, BAT, ML, SURF, THEORY, OTHER)

| 中文 | English | Українська |
|---|---|---|
| 胶体量子点与纳米晶 (long) | Colloidal quantum dots & nanocrystals | Колоїдні квантові точки та нанокристали |
| 胶体量子点 (short) | Quantum dots | Квантові точки |
| 金属卤化物钙钛矿 (long) | Metal-halide perovskites | Металогалогенідні перовскіти |
| 钙钛矿 (short) | Perovskites | Перовскіти |
| 电催化与碳捕集 (long) | Electrocatalysis & carbon capture | Електрокаталіз та уловлювання вуглецю |
| 电催化与碳捕集 (short) | Catalysis & CO₂ | Електрокаталіз і CO₂ |
| 电池与储能 (long) | Batteries & energy storage | Акумулятори та накопичення енергії |
| 电池与储能 (short) | Batteries & storage | Акумулятори |
| 机器学习与计算材料发现 (long) | Machine learning & computational discovery | Машинне навчання та обчислювальний пошук матеріалів |
| 机器学习 (short) | Machine learning | Машинне навчання |
| 表面科学与自组装单层 (long) | Surface science & SAMs | Наука про поверхню та самоорганізовані моношари |
| 表面科学与自组装 (short) | Surfaces & SAMs | Поверхні та SAM |
| 量子点/石墨烯/合金的电子结构理论 (long) | Electronic-structure theory: QDs, graphene, alloys | Теорія електронної структури: квантові точки, графен, тверді розчини |
| 电子结构理论 (short) | Electronic structure | Електронна структура |
| 其他合作 (long) | Other collaborations | Інші спільні роботи |
| 其他合作 (short) | Other collaborations | Інші спільні роботи |

The English long forms are the ones already used in `site/site.json` and the topic index.

EN: the subheadings of section A in `papers/key-papers.md` are thread names and use the long forms with "&": "Machine learning & computational discovery", "Electrocatalysis & carbon capture", "Batteries & energy storage"; 钙钛矿 there is "Perovskites", 胶体量子点 stays "Colloidal quantum dots" (the source does not shorten it), and 早期 is "Early work". In running prose, write "and".

### 2.4 Evidence labels

| 中文 | English | Українська |
|---|---|---|
| ✅ 已核实 (badge) | Verified | Перевірено |
| ✅ tooltip | Checked against the paper's abstract (via OpenAlex) or an official page. | Звірено з анотацією статті (отриманою через OpenAlex) або з офіційною сторінкою. |
| 📘 背景 (badge) | Background | Довідка |
| 📘 tooltip | Textbook knowledge that explains the principle; not a claim about any particular paper. | Знання рівня підручника, що пояснюють принцип; це не твердження про конкретну статтю. |
| ⚠️ 待核实 (badge) | Unverified | Не перевірено |
| ⚠️ tooltip | An inference, or a detail not checked against the original abstract (partly general knowledge); rely on the original paper. | Припущення або деталь, не звірена з анотацією оригіналу (частково із загальних знань); орієнтуйтеся на оригінальну статтю. |
| 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实 | Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified | Позначки: ✅ перевірено за анотацією · 📘 довідка з підручника · ⚠️ припущення / не перевірено |
| 所有论文链接均为 DOI | All paper links are DOIs. | Усі посилання на статті ведуть на DOI. |
| ✅ = 要点取自原文摘要（经 OpenAlex 获取） | ✅ = key points taken from the paper's abstract (via OpenAlex) | ✅ = основні результати взято з анотації статті (через OpenAlex) |
| ⚠️ = 本次未取得摘要，仅据标题/领域背景 | ⚠️ = abstract not available this time; based only on the title and background knowledge of the field | ⚠️ = анотацію цього разу отримати не вдалося; лише за назвою та загальними знаннями про галузь |

### 2.5 Authorship and publication terms

| 中文 | English | Українська |
|---|---|---|
| 第一作者 / 一作 | first author | перший автор |
| 末位作者 / 末位 | last author | останній автор |
| 通讯作者 | corresponding author | автор для листування |
| 独著 | sole author; sole-authored paper | одноосібна стаття; єдиний автор |
| 第 N 作者 (e.g. 第 4 作者) | Nth author with an ordinal (§0.2): "4th author", "(Voznyy: 12th of 22 authors)" | N-й автор (4-й автор; 4-й із 17) |
| 合作论文 | collaborative paper | спільна стаття |
| 合作 co (3/25) (Role column) | co-author (3/25) | співавтор (3/25) |
| 一作（1/N）· 末位（N/N）· 第 p/n 位 | first (1/N) · last (N/N) · position p/n | перший (1/N) · останній (N/N) · позиція p/n |
| 作者位次 / Voznyy 位次 | author position / Voznyy's position | позиція серед авторів / позиція Voznyy |
| 一作 / 末位（通讯）论文 | first- or last-author (corresponding) papers | статті, де Voznyy — перший або останній автор (автор для листування) |
| 预印本 | preprint | препринт |
| 勘误 | erratum | виправлення (erratum) |
| 附文 (paratext) | paratext | супровідний матеріал (paratext) |
| 去重 / 期刊论文（去重） | deduplication / journal items (deduplicated) | вилучення дублікатів / журнальні статті (без дублікатів) |
| 重复版本 | duplicate version | дублікат |
| 引用 (n.) / 引用数 | citations / citation count | цитування / кількість цитувань |
| 被引最高 / 高被引 | most cited / highly cited | найцитованіший / високоцитований |
| h 指数 | h-index | h-індекс (not «індекс Гірша»: person-name rule) |
| 快照 | snapshot | знімок даних |
| 期刊论文 | journal article | журнальна стаття |
| 会议 / 会议摘要 | conference item / conference abstract | конференційна публікація / тези доповіді |
| 数据集 | dataset | набір даних |
| 综述 | review | огляд |
| 评论 / 独著评论 | commentary / sole-authored commentary | коментар / одноосібний коментар |
| 亮点评述 | highlight | коротка оглядова замітка (highlight) |
| 会议报告 / 特邀报告 | conference talk / invited talk | доповідь на конференції / запрошена доповідь |
| Voznyy 个人会议报告 | Voznyy's own conference talk | власна доповідь Voznyy на конференції |
| 摘要 | abstract | анотація |
| 原文 | original paper | оригінальна стаття |
| 标题 | title | назва |

EN pattern for the parenthetical role notes after a citation: （Voznyy 第 4 作者，引用 ~2400）→ "(Voznyy: 4th author, ~2400 citations)"; （Voznyy 通讯）→ "(Voznyy: corresponding author)", in headings too; （一作）→ "(first author)"; （独著）→ "(sole author)"; （独著评论）→ "(sole-authored commentary)"; （末位/通讯）→ "(last/corresponding author)"; （Voznyy 合著）→ "(co-authored by Voznyy)".

### 2.6 Recurring headings and table headers

| 中文 | English | Українська |
|---|---|---|
| 问题背景 · Why it matters | Why it matters | Чому це важливо |
| 化学原理 · Chemistry principles | Chemistry principles | Хімічні засади |
| 技术原理 / 器件原理 · Device principles | Device principles | Принципи роботи пристроїв |
| 理论贡献 · Theory contributions | Theory contributions | Теоретичний внесок |
| 小结 · Takeaways | Takeaways | Підсумки |
| 小结与开放问题 · Takeaways & open questions | Takeaways and open questions | Підсумки та відкриті питання |
| 路线图 · Roadmap | Roadmap | Хронологія |
| 共同的理论框架 · Shared theory | Shared theory | Спільна теоретична основа |
| 晶体化学 · Crystal chemistry | Crystal chemistry | Кристалохімія |
| 缺陷物理 · Defect theory | Defect theory | Теорія дефектів |
| 热力学基础 · Thermodynamics | Thermodynamics | Термодинамічні основи |
| 学历 · Education | Education | Освіта |
| 任职 · Employment | Employment | Професійна діяльність |
| CV 中的研究概述 · Research summary (as listed) | Research summary (as listed in the CV) | Напрями досліджень (за CV) |
| 奖项 · Awards | Awards | Нагороди |
| 学术服务 · Service | Service | Організаційна діяльність |
| 教学 · Teaching | Teaching | Викладання |
| 指标 · Metrics | Metrics | Наукометричні показники |
| 数据来源 · Sources | Sources | Джерела даних |
| 处理流程 · Pipeline | Pipeline | Обробка даних |
| 局限 · Limitations（务必阅读） | Limitations (please read) | Обмеження (обов’язково прочитайте) |
| 更新方法 · How to update | How to update | Як оновити |
| 每年论文数 · Papers per year | Papers per year | Кількість статей за роками |
| 最常见期刊 · Top venues | Top venues | Найчастіші журнали |
| 引用最高的 25 篇 · Top-25 cited | The 25 most cited papers | Найцитованіші 25 статей (a heading may not start with a digit: the checker reads it as a section number) |
| 主要合作者（按末位作者统计） | Most frequent last authors | Найчастіші останні автори |
| 高被引合作论文 · Most-cited collaborative papers | Most-cited collaborative papers | Найцитованіші спільні статті |
| → 章节详解 | → chapter details | → докладніше в розділі |
| 目录 | Contents | Зміст |
| 用于： | Used in: | Застосовується в: |
| 见 / 详见 | see / see … for details | див. / докладніше див. |
| 年份 · 学位 · 机构 · 备注 | Year · Degree · Institution · Notes | Рік · Ступінь · Заклад · Примітки |
| 时间 · 职位 · 单位 | Period · Position · Institution | Період · Посада · Установа |
| 课程 · 人数 | Course · Enrollment | Курс · Кількість студентів |
| 来源 · 用途 · 链接 | Source · Used for · Link | Джерело · Призначення · Посилання |
| 类型 · 电子数 · 例子 · 与 QD 表面的作用 | Type · Electrons · Examples · Role at the QD surface | Тип · Електрони · Приклади · Роль на поверхні QD |
| 杠杆 · 物理量 · 代表论文 | Lever · Quantity · Representative papers | Важіль · Величина · Характерні статті |
| 策略 · 论文 · 要点 | Strategy · Paper · Key points | Стратегія · Стаття · Суть |
| 体系 | System | Система |
| 产物 · 半反应 · 电子数 z | Product · Half-reaction · Electrons z | Продукт · Напівреакція · Кількість електронів z |
| 指标 · 公式 | Metric · Formula | Показник · Формула |
| 阶 · 形式 · 例子 · 本库相关用途 | Rung · Form · Examples · Use in this collection | Щабель · Вигляд · Приклади · Застосування в цій збірці |
| 层级 · 代价标度 | Level · Cost scaling | Рівень · Масштабування вартості |
| 时期 · 单位 / 导师 · 主题 | Period · Institution / supervisor · Topic | Період · Установа / керівник · Тема |
| A 阳离子 · 室温倾向 | A cation · Room-temperature tendency | Катіон A · Схильність за кімнатної температури |
| 结论 ✅ / 结果 ✅ | Findings ✅ / Results ✅ | Висновки ✅ / Результати ✅ |
| 年 · 篇数 · 引用 | Year · Papers · Citations | Рік · Статей · Цитувань |
| 论文 · 一句话 · 证据 | Paper · In one line · Evidence | Стаття · Коротко · Перевірка |
| 期刊 · 篇数 | Journal · Papers | Журнал · Статей |
| 中文 · English · 简释 · 见 (glossary) | Chinese · English · Definition · See | Китайською · Українською (English) · Пояснення · Див. |

### 2.7 Papers library and interface strings (for `site/index.html` I18N)

| 中文 | English | Українська |
|---|---|---|
| 搜索论文 | Search papers | Пошук статей |
| 搜索标题、期刊、作者，例如 InSb、Nature、Sargent | Search titles, journals, authors, e.g. InSb, Nature, Sargent | Шукайте за назвою, журналом, автором, напр. InSb, Nature, Sargent |
| 条目类型 | Item type | Тип запису |
| 全部条目 | All items | Усі записи |
| 预印本、会议、数据集 | Preprints, conference items, datasets | Препринти, конференційні матеріали, набори даних |
| 器件：光伏 PV / 发光 LED/发射 / 探测 Photodetector/Sensor | Device: Photovoltaics / LEDs & emission / Photodetectors & sensors | Пристрій: фотовольтаїка / світлодіоди та випромінювання / фотодетектори та сенсори |
| 排序 · 按年份 · 按引用 | Sort · By year · By citations | Сортування · За роком · За цитуваннями |
| 显示更多 | Show more | Показати ще |
| 没有匹配的条目 | No matching items | Немає відповідних записів |
| 本章目录 | In this chapter | Зміст розділу |
| 上一章 / 下一章 | Previous chapter / Next chapter | Попередній розділ / Наступний розділ |
| 进入章节 → | Open chapter → | До розділу → |
| 跳到正文 | Skip to content | Перейти до вмісту |
| 正在载入… | Loading… | Завантаження… |
| 职业经历时间轴 | Career timeline | Хронологія кар’єри |
| 2018 独立建组 | 2018: independent group | 2018: власна група |
| 独立整理的学习资料，与 Voznyy 教授及多伦多大学无隶属关系 | An independent study resource, not affiliated with Prof. Voznyy or the University of Toronto. | Незалежний навчальний ресурс, не пов’язаний із проф. Voznyy чи Торонтським університетом. |

---

## 3. Technical terms

### 3.1 Colloidal quantum dots and nanocrystals

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 胶体量子点 | colloidal quantum dot (CQD) | колоїдна квантова точка (CQD) | not «квантова крапка» |
| 量子点 | quantum dot (QD) | квантова точка (QD) | In prose prefer «квантові точки PbS» to bare acronyms |
| 纳米晶 / 半导体纳米晶 | nanocrystal / semiconductor nanocrystal | нанокристал / напівпровідниковий нанокристал | |
| 量子限域 | quantum confinement | квантове обмеження | alt. «квантово-розмірний ефект» |
| 强限域 | strong confinement | сильне квантове обмеження | |
| 激子玻尔半径 | exciton Bohr radius | борівський радіус екситона | assimilated eponym (Cyrillic) |
| 有效质量近似 | effective-mass approximation | наближення ефективної маси | |
| 能带非抛物性 | band nonparabolicity | непараболічність зон | |
| 介电失配 / 介电限域 | dielectric mismatch / dielectric confinement | діелектрична неузгодженість / діелектричне обмеження | |
| 经验尺寸曲线 (sizing curve) | empirical sizing curve | емпірична калібрувальна крива «розмір — положення піка» | |
| Brus 方程 | Brus equation | рівняння Brus | Latin eponym |
| 配体 | ligand | ліганд | |
| 配体交换 | ligand exchange | обмін лігандами | alt. «лігандний обмін» |
| 固态 / 溶液相配体交换 | solid-state / solution-phase ligand exchange | твердофазний обмін лігандами / обмін лігандами в розчині | |
| 长链配体 / 短配体 | long-chain / short ligands | довголанцюгові / короткі ліганди | |
| 共价键分类 | covalent bond classification (CBC) | класифікація ковалентних зв’язків (CBC) | |
| L/X/Z 型配体 | L-, X-, Z-type ligands | ліганди L-, X- і Z-типу | |
| 电子给体 / 受体 | electron donor / acceptor | донор / акцептор електронів | 2 电子给体 = «2-електронний донор» (keep the digit: the checker compares numbers) |
| Lewis 碱 / Lewis 酸 | Lewis base / Lewis acid | основа Льюїса / кислота Льюїса | §0.1 (established Ukrainian form) |
| 羧酸 / 羧酸根 | carboxylic acid / carboxylate | карбонова кислота / карбоксилат | |
| 硫醇 / 硫醇盐 | thiol / thiolate | тіол / тіолят | |
| 胺 / 膦 | amine / phosphine | амін / фосфін | |
| 油酸 / 油酸根 | oleic acid / oleate | олеїнова кислота / олеат | |
| 油胺 | oleylamine | олеїламін | |
| 卤素 / 卤化物 / 卤素离子 | halogen / halide / halide ion | галоген / галогенід / галогенід-іон | |
| 硫族阴离子 | chalcogenide anion | халькогенід-аніон | |
| 孤对 | lone pair | неподілена електронна пара | |
| 空轨道 | empty orbital | вакантна орбіталь | |
| 未配位原子 | undercoordinated atom | недокоординований атом | |
| 钝化 | passivation | пасивація | alt. «пасивування»; adj. «пасивувальний» |
| 卤化物钝化 / 混合钝化 | halide / hybrid passivation | галогенідна / гібридна пасивація | |
| 互相钝化 / 互补钝化 / 正交钝化 | mutual / complementary / orthogonal passivation | взаємна / комплементарна / ортогональна пасивація | |
| 封端 (Cl 封端, 油酸封端) | capping, termination (Cl-terminated, oleate-capped) | термінація, покриття (з хлоридною термінацією; вкритий олеатом) | |
| 悬挂键 | dangling bond | обірваний зв’язок | |
| 陷阱 / 陷阱态 | trap / trap state | пастка / пастковий стан | alt. «стан-пастка», «центр захоплення» |
| 深能级陷阱 / 浅能级 | deep trap / shallow level | глибока пастка / мілкий рівень | |
| 陷阱密度 | trap density | густина пасток | |
| 动态陷阱 | dynamic trap | динамічна пастка | |
| 无陷阱 / 无陷阱掺杂 | trap-free / trap-free doping | без пасток / легування без утворення пасток | |
| 移动表面陷阱 | mobile surface trap | рухлива поверхнева пастка | |
| 光谱扩散 | spectral diffusion | спектральна дифузія | |
| 辐射 / 非辐射复合 | radiative / nonradiative recombination | випромінювальна / безвипромінювальна рекомбінація | |
| 表面重构 | surface reconstruction | реконструкція поверхні | |
| 表面二聚体 | surface dimer | поверхневий димер | |
| DX 中心 / 自陷激子 | DX center / self-trapped exciton | DX-центр / автолокалізований екситон | |
| 化学计量比 / 非化学计量 | stoichiometry / nonstoichiometry | стехіометрія / нестехіометрія | |
| 富金属 / 富 Cd | metal-rich / Cd-rich | збагачений металом / збагачений Cd | |
| 电荷平衡 / 电中性 | charge balance / charge neutrality | баланс зарядів / електронейтральність | |
| 电荷-轨道平衡 | charge-orbital balance | зарядово-орбітальний баланс | |
| 氧化态 | oxidation state | ступінь окиснення | not «окислення» |
| 掺杂 / 掺杂物 | doping / dopant | легування / легувальна домішка | not «допування» |
| 梯度掺杂 | graded doping | градієнтне легування | |
| n 型 / p 型 / 本征 | n-type / p-type / intrinsic | n-типу / p-типу / власний | |
| 施主 / 受主 | donor / acceptor | донор / акцептор | |
| 载流子 / 载流子浓度 | charge carrier / carrier concentration | носій заряду / концентрація носіїв | |
| 场效应晶体管 | field-effect transistor (FET) | польовий транзистор (FET) | |
| Rutherford 背散射 | Rutherford backscattering (RBS) | резерфордівське зворотне розсіювання (RBS) | |
| X 射线光电子能谱 | X-ray photoelectron spectroscopy (XPS) | рентгенівська фотоелектронна спектроскопія (XPS) | |
| 荧光闪烁 | blinking, fluorescence intermittency | мерехтіння флуоресценції | |
| 荧光（量子）产率 | fluorescence (quantum) yield | квантовий вихід флуоресценції | |
| 空位 / 空位聚集 | vacancy / vacancy clustering | вакансія / кластеризація вакансій | |
| Stokes 位移 / 超额 Stokes 位移 | Stokes shift / excess Stokes shift | стоксів зсув / надлишковий стоксів зсув | §0.1 (established Ukrainian form) |
| 激子 / 双激子 / 多激子 | exciton / biexciton / multiexciton | екситон / біекситон / мультиекситон | |
| 激子精细结构 | exciton fine structure | тонка структура екситона | |
| 暗激子 / 亮激子 | dark / bright exciton | темний / світлий екситон | |
| 劈裂 / 自旋–轨道劈裂 | splitting / spin–orbit splitting | розщеплення / спін-орбітальне розщеплення | |
| 宇称禁戒跃迁 | parity-forbidden transition | заборонений за парністю перехід | |
| 第一激子峰 / 激子吸收峰 | first exciton peak / excitonic absorption peak | перший екситонний пік / пік екситонного поглинання | |
| 吸收峰 / 发射峰 | absorption / emission peak | пік поглинання / пік випромінювання | |
| 红移 / 蓝移 | redshift / blueshift | червоний / синій зсув | |
| 展宽 | broadening | розширення (лінії, піка) | |
| 单分散性 / 多分散性 | monodispersity / polydispersity | монодисперсність / полідисперсність | |
| 系综 | ensemble | ансамбль | |
| 尺寸分布 | size distribution | розподіл за розмірами | |
| 半高半宽 HWHM | half-width at half-maximum (HWHM) | півширина на піввисоті (HWHM) | |
| 团聚 | aggregation | агрегація | |
| 熔合 / 熔合的量子点 | fusion / fused QDs | злиття / злиті квантові точки | |
| 能量转移 | energy transfer | перенесення енергії | not «перенос» |
| Förster 共振能量转移 | Förster resonance energy transfer (FRET) | ферстерівське резонансне перенесення енергії (FRET) | «за ферстерівським механізмом» | |
| 稀释 / 黏度 / 溶剂 | dilution / viscosity / solvent | розведення / в’язкість / розчинник | |
| 魔数团簇 | magic-size cluster | кластер магічного розміру | |
| 核壳 / 壳层 | core–shell / shell | ядро–оболонка / оболонка | |
| 俄歇复合 | Auger recombination | оже-рекомбінація | assimilated eponym (Cyrillic) |
| 俄歇寿命 | Auger lifetime | час життя щодо оже-рекомбінації | |
| 小带阶 / 带阶 | small band offset / band offset | малий розрив зон / розрив зон | |
| 梯度合金化 | graded alloying | градієнтний склад | e.g. «InAs/CdSe/CdS із градієнтним складом» |
| 限域势 | confinement potential | обмежувальний потенціал | |
| 通用体积标度 | universal volume scaling | універсальне масштабування з об’ємом | |
| 隧穿 / 跳跃输运 | tunneling / hopping transport | тунелювання / стрибковий транспорт | |
| 电荷输运 | charge transport | транспорт заряду | use «перенесення» for *transfer*, «транспорт» for *transport* |
| 迁移率 | mobility | рухливість | not «мобільність» |
| 扩散长度 | diffusion length | дифузійна довжина | |
| 能量无序 | energetic disorder | енергетичний безлад | alt. «енергетична невпорядкованість» |
| CQD 固体 / QD 固体 | CQD solids / QD solids | твердотільні плівки CQD / QD | not «тверді тіла на основі CQD» |
| 能量景观 | energy landscape | енергетичний ландшафт | |
| 迁移率不变区 | mobility-invariant regime | режим незмінної рухливості | |
| 异质结构 / 异质结构化 | heterostructure / heterostructuring | гетероструктура / гетероструктурування | |
| 墨水 / 杂化墨水 | ink / hybrid ink | чорнило / гібридне чорнило | pl. «чорнила» |
| 基质 | matrix | матриця | |
| 太阳能电池 | solar cell | сонячний елемент | not «сонячна батарея» (= panel) |
| 光伏 | photovoltaics (PV) | фотовольтаїка | |
| 耗尽异质结 / 体同质结 | depleted heterojunction / bulk homojunction | збіднений гетероперехід / об’ємний гомоперехід | |
| 串联电池 / 底电池 | tandem cell / bottom cell | тандемний елемент / нижній елемент | |
| 热光伏 | thermophotovoltaics | термофотовольтаїка | |
| 开路电压 Voc (solar) | open-circuit voltage (Voc) | напруга холостого ходу (Voc) | for batteries see 3.5 |
| 短路电流密度 Jsc | short-circuit current density (Jsc) | густина струму короткого замикання (Jsc) | |
| 填充因子 FF | fill factor (FF) | коефіцієнт заповнення (FF) | |
| 功率转换效率 PCE | power conversion efficiency (PCE) | ефективність перетворення енергії (PCE) | alt. «ККД» |
| 开路电压亏损 | Voc deficit | дефіцит Voc | |
| 认证效率 / 稳定效率 | certified / stabilized efficiency | сертифікована / стабілізована ефективність | |
| 发光二极管 | light-emitting diode (LED) | світлодіод (LED) | |
| 外量子效率 | external quantum efficiency (EQE) | зовнішня квантова ефективність (EQE) | |
| 光致发光 / 光致发光量子产率 | photoluminescence (PL) / PL quantum yield (PLQY) | фотолюмінесценція (PL) / квантовий вихід фотолюмінесценції (PLQY) | |
| 亮度 (cd/m²) | luminance | яскравість | |
| 激光 / 连续波激光 | laser, lasing / continuous-wave lasing | лазер, лазерна генерація / неперервна генерація | |
| 受激发射 | stimulated emission | вимушене випромінювання | |
| 粒子数反转 | population inversion | інверсія заселеності | |
| 简并 (g 重简并) | degeneracy (g-fold degenerate) | виродження (g-кратно вироджений) | |
| 谷 (L 谷) | valley (L valley) | долина (L-долина) | |
| 光电探测器 | photodetector | фотодетектор | |
| 响应度 | responsivity | чутливість (responsivity) | |
| 比探测率 D* | specific detectivity (D*) | питома виявна здатність (D*) | |
| 噪声等效功率 | noise-equivalent power (NEP) | еквівалентна потужність шуму (NEP) | |
| 短波红外 | short-wave infrared (SWIR) | короткохвильовий інфрачервоний діапазон (SWIR) | |
| 近红外 | near-infrared (NIR) | ближній інфрачервоний діапазон | |
| 溶液加工 | solution processing; solution-processed | виготовлення з розчину; виготовлений з розчину | |
| 旋涂 / 喷涂 / 喷墨打印 | spin coating / spray coating / inkjet printing | центрифужне нанесення / нанесення розпиленням / струменевий друк | |
| 单片集成 / CMOS 读出电路 | monolithic integration / CMOS readout circuit | монолітна інтеграція / схема зчитування CMOS | |
| 比表面积 | surface-to-volume ratio | відношення площі поверхні до об’єму | |
| 经典成核理论 | classical nucleation theory | класична теорія зародкоутворення | alt. «нуклеація» |
| 成核 / 成核爆发 / 生长 | nucleation / nucleation burst / growth | зародкоутворення / спалах зародкоутворення / ріст | |
| 过饱和度 | supersaturation (S) | пересичення (S) | |
| 临界晶核半径 | critical nucleus radius | критичний радіус зародка | |
| 尺寸聚焦 | size focusing | фокусування розподілу за розмірами | |
| Ostwald 熟化 | Ostwald ripening | оствальдівське дозрівання | |
| LaMer 机制 | LaMer mechanism | механізм LaMer | |
| 前驱体 / 单体 | precursor / monomer | прекурсор / мономер | |
| 机器学习在环 | ML-in-the-loop | машинне навчання в циклі (ML-in-the-loop) | |
| 表面氧化物 / 去氧化 | surface oxide / oxide removal | поверхневий оксид / видалення оксиду | |
| 晶面 / 极性晶面 | facet / polar facet | грань / полярна грань | |
| 晶面选择外延 | facet-selective epitaxy | вибіркова за гранями епітаксія | |
| III–V 族 | III–V | III–V (напівпровідники групи III–V) | |
| 无重金属 / RoHS | heavy-metal-free / RoHS | без важких металів / RoHS | |
| 偶极-偶极作用 | dipole–dipole interaction | диполь-дипольна взаємодія | |
| 自组装 | self-assembly | самоорганізація | alt. «самоскладання» |

### 3.2 Metal-halide perovskites

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 钙钛矿 (ABX₃) | perovskite (ABX₃) | перовскіт (ABX₃) | adj. «перовскітний» |
| 金属卤化物钙钛矿 | metal-halide perovskite | металогалогенідний перовскіт | |
| 全无机钙钛矿 | all-inorganic perovskite | повністю неорганічний перовскіт | |
| 有机-无机杂化 | hybrid organic–inorganic | гібридний органо-неорганічний | |
| A 位 / B 位 / X 位 | A-site / B-site / X-site | позиція A / позиція B / позиція X | «катіон A», «легування в позиції B» |
| 阳离子 / 阴离子 | cation / anion | катіон / аніон | |
| 甲铵 MA⁺ / 甲脒 FA⁺ | methylammonium (MA⁺) / formamidinium (FA⁺) | метиламоній (MA⁺) / формамідиній (FA⁺) | |
| 苯乙铵 PEA⁺ / 丁铵 BA⁺ | phenethylammonium (PEA⁺) / butylammonium (BA⁺) | фенілетиламоній (PEA⁺) / бутиламоній (BA⁺) | |
| 共顶点 [BX₆] 八面体网络 | corner-sharing [BX₆] octahedral network | каркас октаедрів [BX₆] зі спільними вершинами | |
| 容忍因子 | Goldschmidt tolerance factor (t) | фактор толерантності Гольдшмідта (t) | alt. «чинник толерантності» |
| 八面体因子 | octahedral factor (μ) | октаедричний фактор (μ) | |
| Shannon 半径 | Shannon (ionic) radius | іонний радіус Шеннона | |
| 黑相 / 黄相 | black (α) phase / yellow (δ) phase | чорна (α) фаза / жовта (δ) фаза | |
| 立方 / 四方 / 正交 / 六方 / 赝立方 | cubic / tetragonal / orthorhombic / hexagonal / pseudocubic | кубічний / тетрагональний / ромбічний / гексагональний / псевдокубічний | alt. «орторомбічний» |
| 八面体倾转 / 八面体畸变 | octahedral tilting / octahedral distortion | нахил октаедрів / спотворення октаедрів | |
| 价带 / 导带 | valence band / conduction band | валентна зона / зона провідності | |
| 价带顶 VBM | valence band maximum (VBM) | стеля валентної зони (VBM) | alt. «верх валентної зони» |
| 导带底 CBM | conduction band minimum (CBM) | дно зони провідності (CBM) | |
| 带边 | band edge | край зони | |
| 成键态 / 反键态 | bonding / antibonding state | зв’язувальний / антизв’язувальний стан | textbook alt. «розпушувальний» |
| 带隙 | bandgap (E_g) | ширина забороненої зони (E_g) | short «заборонена зона» |
| 直接 / 间接带隙 | direct / indirect bandgap | пряма / непряма заборонена зона | adj. «прямозонний / непрямозонний» |
| 宽带隙 | wide-bandgap | широкозонний | |
| 缺陷 / 缺陷容忍 | defect / defect tolerance | дефект / толерантність до дефектів | |
| 反位缺陷 | antisite defect | антиструктурний дефект | |
| 间隙 (I 间隙) | interstitial (I interstitial) | міжвузловий атом (міжвузловий I) | |
| 格点 / 晶格 | lattice site / crystal lattice | вузол ґратки / кристалічна ґратка | not «решітка» |
| 深能级 / 复合中心 | deep level / recombination center | глибокий рівень / центр рекомбінації | |
| 富碘 / 贫碘 | I-rich / I-poor | збагачений йодом (I-rich) / збіднений йодом (I-poor) | |
| 化学势 | chemical potential (μ) | хімічний потенціал (μ) | |
| 生成焓 / 形成能 | formation enthalpy / formation energy | ентальпія утворення / енергія утворення | |
| 生长条件 | growth conditions | умови росту | |
| 氯化物前驱体 / 醋酸铅 | chloride precursor / lead acetate | хлоридний прекурсор / ацетат свинцю | |
| 多晶薄膜 / 薄膜 | polycrystalline film / thin film | полікристалічна плівка / тонка плівка | |
| 晶界 / 晶粒 | grain boundary / grain | межа зерен / зерно | |
| 富勒烯 / PCBM | fullerene / PCBM | фулерен / PCBM | |
| 迟滞 (J–V) | (J–V) hysteresis | гістерезис (J–V) | |
| 离子迁移 / 迁移势垒 | ion migration / migration barrier | міграція іонів / бар’єр міграції | |
| 内建电场 | built-in electric field | вбудоване електричне поле | |
| 正扫 / 反扫 | forward / reverse scan | пряме / зворотне сканування | |
| 忆阻 | memristive | мемристивний | |
| 导电 AFM | conductive AFM | провідна атомно-силова мікроскопія (AFM) | |
| 接触钝化 | contact passivation | пасивація контакту | |
| 电子选择层 / 空穴传输层 | electron-selective layer / hole-transport layer | електрон-селективний шар / дірково-транспортний шар | hole = «дірка» |
| 界面复合 | interfacial recombination | рекомбінація на межі поділу | |
| 最大功率点 | maximum power point (MPP) | точка максимальної потужності (MPP) | |
| 暗恢复 | recovery in the dark | відновлення в темряві | |
| 异价 / 等价掺杂 | heterovalent / isovalent doping | гетеровалентне / ізовалентне легування | |
| 逆溶解度 | retrograde (inverse) solubility | ретроградна розчинність | |
| 晶格应变 | lattice strain | деформація ґратки | strain = «деформація», stress = «напруження» |
| 籽晶生长 | seeded growth | ріст на зародкових кристалах | |
| 成核中心 | nucleation center | центр зародкоутворення | |
| 相选择结晶 | phase-selective crystallization | фазово-селективна кристалізація | |
| 封装 | encapsulation | інкапсуляція | |
| 空气稳定 | air-stable | стабільний на повітрі | |
| 准二维钙钛矿 | quasi-2D perovskite | квазідвовимірний (квазі-2D) перовскіт | |
| 降维钙钛矿 | reduced-dimensional perovskite | перовскіт зниженої вимірності | not «розмірності» |
| 层状钙钛矿 / Ruddlesden–Popper | layered perovskite / Ruddlesden–Popper phase | шаруватий перовскіт / фаза Ruddlesden–Popper | |
| 维度 | dimensionality | вимірність | |
| 有机间隔阳离子 | organic spacer cation | органічний катіон-спейсер | alt. «катіон-розділювач» |
| 量子阱 / 阱宽 | quantum well / well width | квантова яма / ширина ями | |
| 介电常数 | dielectric constant | діелектрична проникність | |
| 激子结合能 | exciton binding energy | енергія зв’язку екситона | |
| 插层 | intercalation | інтеркаляція | |
| 范德华相互作用 | van der Waals interaction | ван-дер-ваальсова взаємодія | assimilated eponym (Cyrillic) |
| 能量漏斗 | energy funnel | енергетична лійка | |
| 能量梯度 | energy gradient | енергетичний градієнт | |
| 域 / 相 | domain / phase | домен / фаза | |
| 相纯度 / 相单分散性 | phase purity / phase monodispersity | фазова чистота / фазова монодисперсність | |
| ABC 复合模型 | ABC recombination model | модель рекомбінації ABC | |
| 单分子 / 双分子 / 三分子复合 | monomolecular / bimolecular / trimolecular recombination | мономолекулярна / бімолекулярна / тримолекулярна рекомбінація | |
| 激发功率 / 激发 | excitation power / excitation | потужність збудження / збудження | |
| 卤素分相 | halide segregation (Hoke effect) | сегрегація галогенідів (ефект Hoke) | |
| 混合卤素 | mixed-halide | змішаногалогенідний | |
| 蓝光 / 天蓝 / 深蓝 | blue / sky-blue / deep-blue emission | синє / блакитне / насичене синє випромінювання | «синій світлодіод», «блакитний світлодіод» |
| 色纯 | color purity | колірна чистота | |
| 电子–声子相互作用 | electron–phonon interaction | електрон-фононна взаємодія | |
| 激子-声子耦合 | exciton–phonon coupling | екситон-фононна взаємодія | |
| 螯合剂 | chelating agent | хелатувальний агент | |
| 双极壳 | bipolar shell | біполярна оболонка | |
| 碳点 / 边缘胺化 | carbon dot / edge amination | вуглецева точка / амінування країв | |
| 手性 / 自旋控制 | chirality / spin control | хіральність / керування спіном | |
| 量子限域 Stark 效应 | quantum-confined Stark effect | ефект Штарка в умовах квантового обмеження | |
| 电光调制 | electro-optic modulation | електрооптична модуляція | |
| 钙钛矿量子点 | perovskite quantum dot (PQD) | перовскітна квантова точка (PQD) | |
| 提纯 | purification | очищення | |
| 质子转移 | proton transfer | перенесення протона | |
| 季铵卤化物 | quaternary ammonium halide | галогенід четвертинного амонію | |
| 胶体稳定性 | colloidal stability | колоїдна стабільність | |
| 倒置结构 | inverted architecture | інвертована структура | |
| 离子对配体 | ion-pair ligand | ліганд — іонна пара | |
| 离心浇铸 | centrifugal casting | відцентрове осадження | |
| 外延 / 异质外延 | epitaxy / heteroepitaxy | епітаксія / гетероепітаксія | |
| 晶格匹配 / 晶格失配 | lattice matching / lattice mismatch | узгодження ґраток / неузгодженість ґраток | |
| 晶格常数 | lattice constant | стала ґратки | |
| 场发射 | field emission | автоелектронна (польова) емісія | |
| 晶格锚定 | lattice anchoring | закріплення ґратки (lattice anchoring) | |
| 亚稳相 | metastable phase | метастабільна фаза | |
| 立体电子效应 | stereoelectronic effect | стереоелектронний ефект | |
| 双掺杂 / 共掺 | dual doping / co-doping | подвійне легування / співлегування | |
| 相对湿度 RH | relative humidity (RH) | відносна вологість | |
| 相变 / 固-固相变 | phase transition / solid–solid phase transition | фазовий перехід / твердофазний перехід | |
| 相稳定性 | phase stability | фазова стабільність | |
| 熵 / 焓 | entropy / enthalpy | ентропія / ентальпія | |
| 混合离子-电子导电 | mixed ionic–electronic conduction | змішана іонно-електронна провідність | |
| X 射线探测器 / 微米线 | X-ray detector / microwire | рентгенівський детектор / мікродріт | |
| 无铅 | lead-free | безсвинцевий | |
| 类钙钛矿 | perovskite-inspired, perovskite-like | перовскітоподібний | |
| 双钙钛矿 | double perovskite | подвійний перовскіт | |
| 碘铋酸盐 | iodobismuthate | йодобісмутат | Bi = «бісмут» (alt. «вісмут») |
| 锡 / 锗 / 铅 / 锑 | tin / germanium / lead / antimony | олово / германій / свинець / стибій | alt. «сурма» |
| 自掺杂 | self-doping | самолегування | |
| 强局域化 | strong localization | сильна локалізація | |
| 高通量筛选 / 高通量实验 | high-throughput screening / experimentation | високопродуктивний скринінг / високопродуктивні експерименти | |
| 组分梯度薄膜 | composition-gradient film | плівка з градієнтом складу | |
| 降解 / 降解机理 | degradation / degradation mechanism | деградація / механізм деградації | |
| 窄线宽发射 | narrow-linewidth emission | вузькосмугове випромінювання | |

### 3.3 Electrocatalysis and carbon capture

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 电催化 / 电催化剂 | electrocatalysis / electrocatalyst | електрокаталіз / електрокаталізатор | |
| 过电位 | overpotential (η) | перенапруга (η) | not «надпотенціал» |
| 平衡电位 / 极限电位 | equilibrium potential / limiting potential (U_L) | рівноважний потенціал / граничний потенціал (U_L) | |
| 理论过电位 | theoretical overpotential | теоретична перенапруга | |
| 计算氢电极 | computational hydrogen electrode (CHE) | обчислювальний водневий електрод (CHE) | |
| 可逆氢电极 / 标准氢电极 | reversible hydrogen electrode (RHE) / standard hydrogen electrode (SHE) | оборотний водневий електрод (RHE) / стандартний водневий електрод (SHE) | |
| 质子-电子对 | proton–electron pair | пара протон–електрон | |
| 吸附能 | adsorption energy | енергія адсорбції | |
| 吸附 / 脱附 / 吸附质 | adsorption / desorption / adsorbate | адсорбція / десорбція / адсорбат | |
| 中间体 / 含氧中间体 | intermediate / oxygenated intermediates | інтермедіат / оксигеновмісні інтермедіати | alt. «кисневмісні» |
| 原位 Raman | in situ Raman (spectra) | раманівські спектри in situ | assimilated eponym (Cyrillic adjective «раманівський») |
| 零点能 | zero-point energy (ZPE) | енергія нульових коливань (ZPE) | |
| 自由能 / 吉布斯自由能 | free energy / Gibbs free energy | вільна енергія / енергія Гіббса | |
| 标度关系 / 打破标度关系 | scaling relation / breaking scaling relations | співвідношення масштабування / подолання співвідношень масштабування | alt. «скейлінгові співвідношення» |
| 火山图 | volcano plot | вулканоподібна залежність (volcano plot) | |
| 描述符 | descriptor | дескриптор | |
| d 带中心 / d 带模型 | d-band center / d-band model | центр d-зони / модель d-зони | |
| 合金化 / 应变 / 配体效应 | alloying / strain / ligand effect | утворення сплавів / деформація / лігандний ефект | |
| 法拉第效率 | Faradaic efficiency (FE) | вихід за струмом (FE) | modern alt. «фарадеївська ефективність» |
| 电流密度 / 分电流密度 | current density / partial current density | густина струму / парціальна густина струму | |
| 半电池能量效率 | half-cell energy efficiency | енергетична ефективність напівелемента | |
| 阴极 / 阳极 | cathode / anode | катод / анод | |
| Tafel 关系 / Tafel 斜率 | Tafel equation / Tafel slope | рівняння Тафеля / нахил Тафеля | |
| 交换电流密度 / 传递系数 | exchange current density / transfer coefficient | густина струму обміну / коефіцієнт перенесення | |
| 速控步 | rate-determining step | лімітувальна стадія | |
| 析氧反应 | oxygen evolution reaction (OER) | реакція виділення кисню (OER) | |
| 析氢反应 | hydrogen evolution reaction (HER) | реакція виділення водню (HER) | |
| 吸附质演化机理 | adsorbate evolution mechanism (AEM) | механізм еволюції адсорбату (AEM) | |
| 晶格氧机理 / 晶格氧参与 | lattice oxygen mechanism (LOM) / lattice oxygen participation | механізм за участі ґраткового кисню (LOM) / участь ґраткового кисню | |
| 晶格坍塌 / 金属溶出 | lattice collapse / metal dissolution (leaching) | руйнування ґратки / розчинення (вилуговування) металу | |
| 高价金属 | high-valence metal | високовалентний метал | |
| 3d 金属氧化物 | 3d transition-metal oxide | оксид 3d-металу | |
| 羟基氧化物 | oxyhydroxide | оксигідроксид | |
| 溶胶-凝胶合成 / 凝胶态 | sol–gel synthesis / gelled | золь-гель синтез / гелеподібний | |
| 退火 | annealing | відпал | |
| 相分离 | phase separation | розділення фаз | |
| 原子级均匀 | atomically homogeneous | однорідний на атомному рівні | |
| 协同效应 | synergistic effect | синергетичний ефект | |
| 局域配位 | local coordination | локальна координація | |
| X 射线吸收谱 / 软 X 射线吸收 | X-ray absorption spectroscopy (XAS) / soft X-ray absorption | рентгенівська абсорбційна спектроскопія (XAS) / поглинання м’якого рентгенівського випромінювання | |
| 原位 / 非原位 | in situ / ex situ | in situ / ex situ | Latin, italic as in source |
| 质子交换膜 / 电解槽 | proton-exchange membrane (PEM) / electrolyzer | протонообмінна мембрана (PEM) / електролізер | |
| ¹⁸O 同位素标记 / 在线质谱 | ¹⁸O isotope labeling / online mass spectrometry | ізотопне мічення ¹⁸O / мас-спектрометрія в реальному часі | |
| 金属有机框架 | metal–organic framework (MOF) | метал-органічний каркас (MOF) | |
| 炭黑 | carbon black | сажа | |
| Pourbaix 图 | Pourbaix diagram | діаграма Пурбе | |
| 钝化合金 / 氧化膜 | passivating alloy / oxide film | пасивувальний сплав / оксидна плівка | |
| 中性介质 / 水解离 | neutral media / water dissociation | нейтральне середовище / дисоціація води | |
| Volmer 步 | Volmer step | стадія Фольмера | |
| 活性位 / 多位点催化剂 | active site / multi-site catalyst | активний центр / багатоцентровий каталізатор | site in catalysis = «центр» |
| 结合位点 / 结合位点多样性 | binding site / binding-site diversity | центр зв’язування / різноманіття центрів зв’язування | |
| 光电化学分解水 | photoelectrochemical water splitting | фотоелектрохімічне розщеплення води | |
| CO₂ 电还原 | CO₂ electroreduction, CO₂ reduction reaction (CO₂RR) | електровідновлення CO₂ (CO₂RR) | |
| 还原 / 氧化 / 氧化还原 | reduction / oxidation / redox | відновлення / окиснення / окисно-відновний | |
| 半反应 | half-reaction | напівреакція | |
| 甲酸 / 甲酸盐 | formic acid / formate | мурашина кислота / форміат | |
| 甲烷 / 乙烯 / 乙醇 / 乙酸 | methane / ethylene / ethanol / acetic acid | метан / етилен / етанол / оцтова кислота | |
| 合成气 | syngas | синтез-газ | |
| C–C 偶联 / C–N 偶联 | C–C coupling / C–N coupling | C–C-сполучення / C–N-сполучення | |
| 选择性 | selectivity | селективність | |
| 场致试剂浓缩 | field-induced reagent concentration | індуковане полем концентрування реагентів | |
| 纳米尖端 | nanotip | нановістря | |
| 曲率 / 曲率半径 | curvature / radius of curvature | кривина / радіус кривини | not «кривизна» |
| 水合阳离子 | hydrated cation | гідратований катіон | |
| 双电层 / 扩散层 | electric double layer / diffuse layer | подвійний електричний шар / дифузний шар | |
| Debye 长度 / Debye 屏蔽长度 | Debye length / Debye screening length (λ_D) | дебаївська довжина / дебаївська довжина екранування (λ_D) | |
| 离子强度 / 屏蔽 | ionic strength (I) / screening | іонна сила (I) / екранування | |
| 电解液 / 电解质 | electrolyte (solution) / electrolyte | розчин електроліту / електроліт | |
| 气凝胶 | aerogel | аерогель | |
| 卟啉 / 吡啶 | porphyrin / pyridine | порфірин / піридин | |
| 碳纳米管 / 石墨烯 | carbon nanotube / graphene | вуглецева нанотрубка / графен | |
| 异相化 | heterogenization | гетерогенізація | |
| 离子液体 | ionic liquid | іонна рідина | |
| 镧系 | lanthanide | лантаноїд | |
| 超黑体超表面 | superblackbody metasurface | метаповерхня типу «суперчорне тіло» (superblackbody) | the paper title says "Superblackbody Metasurface" |
| 振动模式 / 振动频率 | vibrational mode / vibrational frequency | коливальна мода / частота коливань | |
| 光热 | photothermal | фототермічний | |
| 碳酸盐 / 碳酸氢根 | carbonate / bicarbonate | карбонат / гідрогенкарбонат | not «бікарбонат» |
| 碳酸盐电解 | carbonate electrolysis | електроліз карбонатних розчинів | |
| 单程碳利用率 | single-pass carbon utilization | ступінь використання вуглецю за один прохід | |
| 气体扩散电极 | gas diffusion electrode (GDE) | газодифузійний електрод (GDE) | |
| 膜电极组件 | membrane electrode assembly (MEA) | мембранно-електродний блок (MEA) | alt. «мембранно-електродна збірка» |
| 传质 | mass transport | масоперенесення | |
| 金属间化合物 | intermetallic compound | інтерметалічна сполука | |
| 动力学势垒 | kinetic barrier | кінетичний бар’єр | |
| 覆盖度 | coverage | ступінь покриття | |
| 工况 | operating conditions (operando) | робочі умови (operando) | |
| 重构 (表面在工况下) | (surface) restructuring | перебудова поверхні | |
| 开放数据集 | open dataset | відкритий набір даних | |
| DFT 弛豫 / 单点计算 | DFT relaxation / single-point calculation | DFT-релаксація / одноточковий розрахунок | |
| 总能 | total energy | повна енергія | |
| 氮还原反应 / 氮电还原 | nitrogen reduction reaction (NRR) / nitrogen electroreduction | реакція відновлення азоту (NRR) / електровідновлення азоту | |
| 氨 | ammonia | аміак | |
| 键能 | bond energy | енергія зв’язку | |
| 高指数晶面 / 低能晶面 / 光滑晶面 | high-index facet / low-energy facet / smooth facet | грань із високими індексами / низькоенергетична грань / гладка грань | |
| 边缘位 / 晶界 | edge site / grain boundary | крайовий центр / межа зерен | |
| 误差棒 | error bar | планка похибки | |
| 同位素实验 (¹⁵N₂) | isotope-labeling experiment (¹⁵N₂) | ізотопний експеримент (¹⁵N₂) | |
| 硝酸盐 / 亚硝酸盐 / 硝酸盐还原 | nitrate / nitrite / nitrate reduction | нітрат / нітрит / відновлення нітрату | |
| 串联电催化 | sequential (cascade) electrocatalysis | послідовний (каскадний) електрокаталіз | |
| 尿素 | urea | сечовина | |
| 比色法 / 二乙酰一肟 / 脲酶 | colorimetric method / diacetyl monoxime / urease | колориметричний метод / діацетилмонооксим / уреаза | |
| 假阳性 / 假阴性 | false positive / false negative | хибнопозитивний / хибнонегативний результат | |
| 核磁共振 | nuclear magnetic resonance (NMR) | ядерний магнітний резонанс (NMR) | Cyrillic «ЯМР» not used (acronym rule) |
| 化学位移 / ppm | chemical shift / ppm | хімічний зсув / ppm | |
| 液相色谱-质谱 | liquid chromatography–mass spectrometry (LC-MS) | рідинна хроматографія — мас-спектрометрія (LC-MS) | |
| 内标 / 对照 | internal standard / control (experiment) | внутрішній стандарт / контрольний експеримент | |
| 检出限 | limit of detection | межа виявлення | |
| 羰基 | carbonyl | карбонільна група | |
| 电化学碳捕集 | electrochemical carbon capture (ECC) | електрохімічне уловлювання вуглецю (ECC) | |
| 碳捕集 / CO₂ 捕集 | carbon capture / CO₂ capture | уловлювання вуглецю / уловлювання CO₂ | |
| 热法捕集 | thermal capture | термічне уловлювання | |
| 醌 / 还原态醌 | quinone / reduced quinone | хінон / відновлений хінон | |
| CO₂ 亲和力 / 结合常数 | CO₂ affinity / binding constant (K_CO2) | спорідненість до CO₂ / константа зв’язування | |
| 电子亲和能 | electron affinity | спорідненість до електрона | |
| 还原电位 | reduction potential (E_red) | потенціал відновлення | |
| 权衡 | trade-off | компроміс | |
| 耐氧 / 对氧敏感 | oxygen-tolerant / oxygen-sensitive | стійкий до кисню / чутливий до кисню | |
| 杂环 / 扩展芳香体系 / 分子内氢键 | heterocycle / extended aromatic system / intramolecular hydrogen bond | гетероцикл / розширена ароматична система / внутрішньомолекулярний водневий зв’язок | |
| 结构基元 / 官能团 / 碎裂 | structural motif / functional group / fragmentation | структурний мотив / функціональна група / фрагментація | |
| 合成可行性 | synthetic accessibility | синтетична доступність | |
| 亲核试剂 / 加合物 | nucleophile / adduct | нуклеофіл / адукт | |
| 线性自由能关系 | linear free-energy relationship | лінійне співвідношення вільних енергій | |
| 超氧 | superoxide | супероксид | |
| 理论最小功 | theoretical minimum work (of separation) | теоретична мінімальна робота розділення | |
| 稀土 / NdFeB 永磁体 | rare earth / NdFeB permanent magnet | рідкісноземельний елемент / постійний магніт NdFeB | |
| 超临界流体萃取 | supercritical fluid extraction | надкритична флюїдна екстракція | |
| 磷酸三丁酯 | tributyl phosphate (TBP) | трибутилфосфат (TBP) | |
| 配合物 | (coordination) complex | комплекс (комплексна сполука) | |
| 关键金属回收 | critical-metal recycling | рециклінг критичних металів | |

### 3.4 Machine learning and computational discovery

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 机器学习 | machine learning (ML) | машинне навчання (ML) | |
| 人工智能 | artificial intelligence (AI) | штучний інтелект (AI) | Cyrillic «ШІ» not used (acronym rule) |
| 图神经网络 | graph neural network (GNN) | графова нейронна мережа (GNN) | |
| 图卷积网络 | graph convolutional network (GCN) | графова згорткова мережа (GCN) | |
| 消息传递 | message passing | передавання повідомлень | |
| 节点 / 边 | node / edge | вузол / ребро | alt. «вершина» |
| 截断半径 | cutoff radius | радіус відсікання | |
| 高斯展开 | Gaussian expansion | розклад за гауссовими функціями | |
| 读出 / 池化 / 求和池化 | readout / pooling / sum pooling | зчитування (readout) / агрегування (pooling) / сумарне агрегування | |
| 广延性 | extensivity | екстенсивність | |
| 特征 / 嵌入 | feature / embedding | ознака / векторне подання (embedding) | not «представлення» |
| 晶体位点特征嵌入 | crystal site feature embedding | векторне подання ознак кристалічних позицій | |
| 电子指纹 / 结构指纹 | electronic / structural fingerprint | електронний / структурний відбиток | |
| 相似度 / 余弦相似度 | similarity / cosine similarity | подібність / косинусна подібність | |
| 推土机 (Wasserstein) 距离 | earth mover's (Wasserstein) distance | відстань Wasserstein | |
| 聚类 | clustering | кластеризація | |
| 态密度 / 投影态密度 | density of states (DOS) / projected density of states (PDOS) | густина станів (DOS) / проєкційна густина станів (PDOS) | «проєкційна» (2019) |
| 原子分辨 / 轨道分辨 | atom-resolved / orbital-resolved | з розділенням за атомами / за орбіталями | |
| 本征矢 / 本征值 | eigenvector / eigenvalue | власний вектор / власне значення | |
| 平衡结构 / 几何优化 | equilibrium structure / geometry optimization | рівноважна структура / оптимізація геометрії | |
| 数据增强 / 应变数据增强 | data augmentation / strain data augmentation | аугментація даних / аугментація даних деформаціями | alt. «доповнення даних» |
| 全局 / 局部应变 | global / local strain | глобальна / локальна деформація | |
| 弹性张量 / 弹性数据 / 线弹性 | elastic tensor / elastic data / linear elasticity | тензор пружності / дані про пружні властивості / лінійна пружність | not «еластичний» |
| Voigt 记号 | Voigt notation | нотація Фойгта | |
| 晶格矩阵 | lattice matrix | матриця ґратки | |
| 梯度下降 / 梯度上升 | gradient descent / gradient ascent | градієнтний спуск / градієнтний підйом | |
| 应力 | stress | напруження | not «напруга» |
| 弛豫 | relaxation | релаксація | |
| 畸变结构 / 扰动 | distorted structure / perturbation | спотворена структура / збурення | |
| 锂化 / 未锂化 | lithiated / nonlithiated | літійований / нелітійований | noun «літіювання»; Dinic & Voznyy 2023 say "nonlithiated" ("without explicitly requiring the lithiated structure"). Where the source writes 未锂化（脱锂）, render both: EN "nonlithiated (delithiated)", UK «нелітійований (делітійований)» |
| 嵌锂电压 / 锂化电压 | lithiation (intercalation) voltage | напруга літіювання | |
| 类别平衡 / 类别不平衡 | class balancing / class imbalance | балансування класів / незбалансованість класів | |
| 少数类 / 过采样 | minority class / oversampling | міноритарний клас / надвибірка (oversampling) | |
| 损失函数 / 加权损失 | loss function / weighted loss | функція втрат / зважена функція втрат | |
| 训练集 / 测试集 | training set / test set | навчальна вибірка / тестова вибірка | |
| 机器学习力场 | machine-learning force field (MLFF) | силове поле на основі машинного навчання (MLFF) | |
| 机器学习原子间势 | machine-learning interatomic potential (MLIP) | міжатомний потенціал на основі машинного навчання (MLIP) | |
| 势函数 | potential (model) | потенціал | |
| 力 / 能量误差 | force / energy error | похибка сил / похибка енергії | «похибка», not «помилка» |
| 平均绝对误差 | mean absolute error (MAE) | середня абсолютна похибка (MAE) | |
| 等变性 / 等变网络 / 不变性 | equivariance / equivariant network / invariance | еквіваріантність / еквіваріантна мережа / інваріантність | |
| 稳定性 / 可迁移性 | stability / transferability | стабільність / переносимість | |
| 分子动力学 / 轨迹 | molecular dynamics (MD) / trajectory | молекулярна динаміка (MD) / траєкторія | |
| 径向分布函数 | radial distribution function (RDF) | радіальна функція розподілу (RDF) | |
| 均方位移 | mean squared displacement (MSD) | середній квадрат зміщення (MSD) | |
| 离子电导 / 离子导体 | ionic conductivity / ion conductor | іонна провідність / іонний провідник | |
| Haven 比 | Haven ratio (H_R) | відношення Haven (H_R) | |
| 多任务学习 / 辅助任务 | multitask learning / auxiliary task | багатозадачне навчання / допоміжна задача | |
| 哈密顿量 | Hamiltonian | гамільтоніан | common noun |
| 半经验 / 轨道电荷 | semiempirical / orbital charges | напівемпіричний / орбітальні заряди | |
| 线性 / 平方增长 | linear / quadratic scaling | лінійне / квадратичне зростання | |
| 样本效率 | sample efficiency | ефективність за даними | "sample-efficient" = «що потребують менше даних» |
| 潜空间 | latent space | латентний простір | |
| 推理 | inference | інференс | avoid «виведення» (= derivation here) |
| 原子电荷 / 电荷划分方案 | atomic charge / charge partitioning scheme | атомний заряд / схема розподілу заряду між атомами | |
| 广义力 / 外势 | generalized force / external potential | узагальнена сила / зовнішній потенціал | |
| 电荷转移 | charge transfer | перенесення заряду | |
| 电负性 / 电负性均衡 | electronegativity / electronegativity equalization | електронегативність / вирівнювання електронегативностей | |
| 电荷平衡模型 QEq | charge equilibration (QEq) | модель зрівноваження зарядів (QEq) | |
| 化学硬度 | chemical hardness (η) | хімічна жорсткість (η) | |
| 概念 DFT | conceptual DFT | концептуальна DFT | |
| 晶胞 / 两原子晶胞 | unit cell / two-atom unit cell | елементарна комірка / двоатомна елементарна комірка | |
| 线性回归 | linear regression | лінійна регресія | |
| 材料信息学 | materials informatics | інформатика матеріалів | |
| 标度假说 | scaling hypothesis | гіпотеза масштабування | |
| 化学空间 / 连续流形 | chemical space / continuous manifold | хімічний простір / неперервний многовид | |
| 构效关系 | structure–property relationship | зв’язок «структура — властивість» | |
| 误差地板 | error floor | нижня межа похибки | |
| 收敛 | convergence | збіжність | |
| 基础模型 / 化学基础模型 | foundation model / chemical foundation model | фундаментальна модель / хімічна фундаментальна модель | |
| 拓扑不连通 | topologically disconnected (disjoint) | топологічно незв’язний | |
| 负学习 | negative learning | негативне навчання | |
| 能带交叉 | band crossing | перетин зон | |
| 不可微 / 尖点 | non-differentiable / cusp | недиференційовний / вістря (злам) | |
| 直接→间接带隙转变 | direct-to-indirect gap transition | перехід від прямої до непрямої забороненої зони | |
| 双计数项 | double-counting term | доданок подвійного врахування | |
| Δ-学习 | Δ-learning (delta learning) | Δ-навчання | |
| 基线 | baseline | базова модель (baseline) | |
| 残差 | residual | залишок | |
| 元素计数 | element counts | кількість атомів кожного елемента | |
| 域内 / 域外 / 分布外 | in-domain / out-of-domain / out-of-distribution | у межах домену / поза доменом / поза розподілом | |
| 图 Dirichlet 能量 / 粗糙度 | graph Dirichlet energy / roughness | енергія Діріхле графа / шорсткість | |
| 图拉普拉斯 | graph Laplacian | лапласіан графа | |
| 低通滤波器 | low-pass filter | фільтр низьких частот | |
| 基线互补性 | baseline complementarity | комплементарність базової моделі | |
| 材料图网络 | materials graph networks | графові мережі для матеріалів | |
| 生成 / 生成模型 | generation / generative model | генерування / генеративна модель | |
| 可逆性 / 反演 | invertibility / inversion | оборотність / обернення | |
| 化合价规则 | valence rules | правила валентності | |
| 邻接矩阵 | adjacency matrix | матриця суміжності | |
| 连续松弛 / 投影 | continuous relaxation / projection | неперервна релаксація / проєкція | |
| 命中率 / 多样性 | hit rate / diversity | частка влучань / різноманітність | |
| HOMO–LUMO 能隙 | HOMO–LUMO gap | енергетична щілина HOMO–LUMO | |
| 辛醇-水分配系数 | octanol–water partition coefficient (logP) | коефіцієнт розподілу октанол–вода (logP) | |
| 对抗样本 | adversarial example | змагальний приклад | |
| 幻觉分子 | hallucinated molecule | молекула-галюцинація | |
| 激活函数 / 链式法则 | activation function / chain rule | функція активації / ланцюгове правило | |
| 磷光 / 发射体 | phosphorescence / emitter | фосфоресценція / емітер | |
| 有机发光二极管 | organic light-emitting diode (OLED) | органічний світлодіод (OLED) | |
| 发射波长 / 发射能 | emission wavelength / emission energy | довжина хвилі випромінювання / енергія випромінювання | |
| 三重态 / 单重态 | triplet / singlet | триплет / синглет | |
| 虚拟筛选 / 筛选 | virtual screening / screening | віртуальний скринінг / скринінг | |
| 代理 / 代理模型 | surrogate / surrogate model | сурогат / сурогатна модель | |
| 经验 ML | empirical ML | емпіричні моделі машинного навчання | |
| 主动学习 | active learning | активне навчання | |
| 贝叶斯优化 | Bayesian optimization | баєсова оптимізація | assimilated eponym (Cyrillic) |
| 高斯过程 | Gaussian process | гауссів процес | assimilated eponym (Cyrillic) |
| 后验均值 / 标准差 | posterior mean / standard deviation | апостеріорне середнє / стандартне відхилення | |
| 采集函数 | acquisition function | функція вибору (acquisition function) | |
| 利用 vs 探索 | exploitation vs exploration | використання та дослідження | |
| 上置信界 / 期望改进 | upper confidence bound (UCB) / expected improvement (EI) | верхня довірча межа (UCB) / очікуване покращення (EI) | |
| 自动驾驶实验室 | self-driving lab (SDL) | автономна лабораторія (SDL) | alt. «самокерована лабораторія» |
| 闭环 | closed loop | замкнений цикл | |
| 可解释 | interpretable | інтерпретовний | |
| 微调 | fine-tuning | донавчання | alt. «тонке налаштування» |
| 蛮力计算 | computing by brute force | обчислення «грубою силою» | |
| 超算 | supercomputer | суперкомп’ютер | |
| 数据集 / 数据工程 | dataset / data engineering | набір даних / інженерія даних | |
| 物理先验 | physics priors | фізичні апріорні знання | |
| 量子化学 | quantum chemistry | квантова хімія | |

### 3.5 Batteries and energy storage

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 电池 | battery | акумулятор | for rechargeable cells; «батарея» only for a pack or primary cells |
| 锂离子 / 钠离子电池 | lithium-ion / sodium-ion battery | літій-іонний / натрій-іонний акумулятор | |
| 储能 | energy storage | накопичення енергії | |
| 正极 / 负极 | cathode (positive electrode) / anode (negative electrode) | катод (позитивний електрод) / анод (негативний електрод) | |
| 正极材料 | cathode material | катодний матеріал | |
| 平均（嵌锂）电压 | average (intercalation) voltage | середня напруга (інтеркаляції літію) | |
| 开路电压 (battery) | open-circuit voltage | напруга розімкненого кола | for solar cells see 3.1 |
| 嵌锂 / 脱嵌 | intercalation / deintercalation | інтеркаляція / деінтеркаляція | |
| 锂含量 / 锂占位 | lithium content / Li site occupancy | вміст літію / заселеність позицій літію | |
| 比容量 / 理论容量 | specific capacity / theoretical capacity | питома ємність / теоретична ємність | |
| 能量密度 | energy density | густина енергії | |
| 电化学窗口 / 稳定窗口 | electrochemical window / stability window | електрохімічне вікно / вікно стабільності | |
| 电化学势 | electrochemical potential | електрохімічний потенціал | |
| 溶剂化结构 | solvation structure | сольватна структура | |
| 富锂层状氧化物 | Li-rich layered oxide (LLO) | збагачений літієм шаруватий оксид (LLO) | |
| 高镍正极 | Ni-rich cathode | високонікелевий катод | |
| 无钴 | cobalt-free (Co-free) | безкобальтовий | |
| 阴离子（氧）氧化还原 | anionic (oxygen) redox | аніонний (кисневий) окисно-відновний процес | |
| 氧释放 | oxygen release | вивільнення кисню | OER = «виділення кисню» |
| 过渡金属迁移 / 溶出 | transition-metal migration / dissolution | міграція / розчинення перехідних металів | |
| 层状 → 尖晶石相变 | layered-to-spinel transformation | перехід шарувата структура → шпінель | |
| 电压衰减 | voltage fade | спад напруги | |
| 正极电解质界面 | cathode–electrolyte interphase (CEI) | міжфазний шар катод–електроліт (CEI) | |
| 固体电解质界面 | solid–electrolyte interphase (SEI) | твердоелектролітний міжфазний шар (SEI) | |
| 界面 / 界面化学 | interface / interfacial chemistry | міжфазна межа / хімія міжфазних меж | alt. «межа поділу» |
| 包覆 / 碳酸盐包覆 | coating / carbonate coating | покриття / карбонатне покриття | |
| 多元醇辅助一锅法 | polyol-assisted one-pot synthesis | поліольний однореакторний синтез | |
| 循环 / 循环稳定性 | cycling / cycling stability | цикли заряду–розряду / циклічна стабільність | avoid «циклювання» |
| 圈 (20 圈) | cycle (20 cycles) | цикл (20 циклів) | |
| 容量保持率 | capacity retention | збереження ємності | |
| 倍率 (0.2 C) | C-rate (0.2 C) | струм 0.2 C | keep Latin "C" |
| 聚吡咯 | polypyrrole | поліпірол | |
| 浓度梯度 | concentration gradient | градієнт концентрації | |
| 氧空位 / 氧空位工程 | oxygen vacancy / oxygen-vacancy engineering | киснева вакансія / інженерія кисневих вакансій | |
| 三电极电池 | three-electrode cell | триелектродна комірка | electrochemical cell = «комірка» |
| 循环伏安 | cyclic voltammetry (CV) | циклічна вольтамперометрія (CV) | CV (curriculum vitae) see 3.9 |
| 扫速 | scan rate | швидкість розгортки | |
| 玻碳 / 惰性工作电极 | glassy carbon / inert working electrode | скловуглець / інертний робочий електрод | |
| X 射线衍射 | X-ray diffraction (XRD) | рентгенівська дифрактометрія (XRD) | |
| 扫描电镜 | scanning electron microscopy (SEM) | сканувальна електронна мікроскопія (SEM) | alt. «растрова» |
| X 射线荧光 | X-ray fluorescence (XRF) | рентгенофлуоресцентний аналіз (XRF) | |
| 氧化分解 / 溶剂氧化 | oxidative decomposition / solvent oxidation | окисне розкладання / окиснення розчинника | |
| 岩盐相 | rock-salt phase | фаза зі структурою кам’яної солі | |
| 中间超晶格相 | intermediate superlattice phase | проміжна надґраткова фаза | |
| 氧化峰电流 / 峰电流 | oxidation peak current / peak current | струм піка окиснення / струм піка | |
| 解耦 | decoupling | розмежування внесків | |
| 本征降解 | intrinsic degradation | власна деградація | |
| 水解 | hydrolysis | гідроліз | |
| H2→H3 相变 / c 轴骤缩 | H2→H3 phase transition / abrupt c-axis contraction | фазовий перехід H2→H3 / різке скорочення параметра c | |
| 颗粒内应力 / 微裂纹 | intraparticle stress / microcracks | внутрішні напруження в частинках / мікротріщини | |
| 活性材料 | active material | активний матеріал | |
| 棱柱位 / 八面体位 | prismatic / octahedral site | призматична / октаедрична позиція | |
| Delmas 记号 / 双相 | Delmas notation / biphasic | позначення Delmas / двофазний | |
| 固态电解质 / 固态电池 | solid-state electrolyte / solid-state battery | твердий електроліт / твердотільний акумулятор | |
| 锂金属负极 | lithium-metal anode | літій-металевий анод | |
| 枝晶 | dendrite | дендрит | |
| 侧向锂通量 | lateral lithium flux | латеральний потік літію | |
| 沉积 / 可逆沉积 | deposition, plating / reversible plating | осадження / оборотне осадження | |
| 阴离子迁移数 | anion transference number | число перенесення аніонів | |
| Sand 时间 | Sand's time | час Sand | |
| 晶界电子电导 | grain-boundary electronic conductivity | електронна провідність меж зерен | |
| 界面接触 / 机械应力 | interfacial contact / mechanical stress | міжфазний контакт / механічні напруження | |
| 水系电解质 / 混合电解质 | aqueous electrolyte / co-solvent (hybrid) electrolyte | водний електроліт / змішаний електроліт | |
| 共溶剂 / 乙腈 | co-solvent / acetonitrile | співрозчинник / ацетонітрил | |
| 水活度 / 自由水 | water activity / free water | активність води / вільна вода | |
| 去质子化 | deprotonation | депротонування | |
| 锌离子混合电容器 | zinc-ion hybrid capacitor | цинк-іонний гібридний конденсатор | |
| 混合电容器 / 超级电容器 | hybrid capacitor / supercapacitor | гібридний конденсатор / суперконденсатор | |
| 双电层电容 | electric double-layer capacitance | ємність подвійного електричного шару | |
| 去溶剂化 | desolvation | десольватація | |
| 亚纳米孔 / 多孔碳 | sub-nanometer pores / porous carbon | субнанометрові пори / пористий вуглець | |
| 水系铝金属电池 | aqueous aluminum-metal battery | водний акумулятор з алюмінієвим анодом | |
| 钝化膜 | passivation film | пасивувальна плівка | |
| 离子交换膜 | ion-exchange membrane | іонообмінна мембрана | |
| 硅烷 (in 05: Deng et al. 2021, "Silicanes") | silicane (2D hydrogenated silicene; not silane SiH₄) | силікан (not «силан») | the paper title says "Silicanes" |

### 3.6 Surface science and early work

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 表面科学 | surface science | наука про поверхню | alt. «фізикохімія поверхні» |
| 自组装单层 | self-assembled monolayer (SAM) | самоорганізований моношар (SAM) | alt. «самозібраний моношар» |
| 烷基硫醇 / 烷基硫醇盐 | alkanethiol / alkanethiolate | алкантіол / алкантіолят | |
| 甲硫醇盐 / 乙硫醇盐 / 苯硫醇盐 | methylthiolate / ethylthiolate / benzenethiolate | метилтіолят / етилтіолят / бензентіолят | |
| 吸附原子 | adatom | адатом | |
| 硫醇盐–吸附原子–硫醇盐 (RS–Au–SR) | thiolate–adatom–thiolate | тіолят–адатом–тіолят | |
| 化学吸附 / 物理吸附 | chemisorption / physisorption | хемосорбція / фізична адсорбція | |
| 物理吸附前驱态 | physisorbed precursor state | фізично адсорбований стан-прекурсор | |
| 非解离化学吸附 | non-dissociative chemisorption | недисоціативна хемосорбція | |
| 结合能 | binding energy | енергія зв’язку | |
| 倾角 / 扭转角 | tilt angle / twist angle | кут нахилу / кут закручування | |
| 吸附位 | adsorption site | місце адсорбції | |
| 密堆积 | close-packed (structure) | щільноупакована (структура) | |
| 沟槽 | trench, groove | канавка | |
| 超胞 | supercell | суперкомірка | |
| 表面重构 / 理想终止表面 | surface reconstruction / ideally terminated surface | реконструкція поверхні / ідеальна (нереконструйована) поверхня | |
| 掠入射 X 射线衍射 | grazing-incidence X-ray diffraction | рентгенівська дифракція за ковзного падіння | |
| 扫描隧道显微镜 | scanning tunneling microscopy (STM) | сканувальна тунельна мікроскопія (STM) | |
| STM 模拟 | STM simulation | моделювання STM-зображень | |
| 立体化学 | stereochemistry | стереохімія | |
| 局部有序 / 条纹相 | local order / striped phase | локальне впорядкування / смугаста фаза | |
| 偶极诱导能带对齐 | dipole-induced band alignment | вирівнювання зон, спричинене диполями | |
| 生物功能化 | biofunctionalization | біофункціоналізація | |
| 富 As | As-rich | збагачений As | |
| 空间排斥 | steric repulsion | стеричне відштовхування | |
| 烷基链横截面 | alkyl-chain cross-section | площа поперечного перерізу алкільного ланцюга | |
| III 族氮化物 | group III nitrides (III-nitrides) | нітриди елементів III групи | |
| 合金 (半导体) / 固溶体 | alloy (semiconductor) / solid solution | твердий розчин | |
| 合金 (金属) | alloy (metal) | сплав | Ag/Cu, CuSn, Cu–Al, FeAlCr |
| 带隙弯曲 / 弯曲参数 | bandgap bowing / bowing parameter (b) | прогин ширини забороненої зони / параметр прогину (b) | |
| 光学弯曲 | optical bowing | оптичний прогин | |
| 纤锌矿 / 闪锌矿 / 岩盐 | wurtzite / zinc blende / rock salt | вюрцит / сфалерит (цинкова обманка) / кам’яна сіль | «структура вюрциту» |
| 虚晶近似 | virtual crystal approximation (VCA) | наближення віртуального кристала (VCA) | |
| 经验赝势法 | empirical pseudopotential method (EPM) | метод емпіричного псевдопотенціалу (EPM) | |
| 形状因子 / 结构因子 | form factor / structure factor | форм-фактор / структурний фактор | |
| 位置无序 / 组分无序 | positional disorder / compositional disorder | позиційний безлад / композиційний безлад | |
| 体积形变 | volume deformation | об’ємна деформація | |
| 价电荷再分布 | valence-charge redistribution | перерозподіл валентного заряду | |
| 键长弛豫 | bond-length relaxation | релаксація довжин зв’язків | |
| 离子性 / 化学键 | ionicity / chemical bond | іонність / хімічний зв’язок | |
| 线性插值 | linear interpolation | лінійна інтерполяція | |
| 石墨烯量子点 | graphene quantum dot (GQD) | графенова квантова точка (GQD) | |
| 锯齿边 | zigzag edge | зигзагоподібний край | |
| 边缘重构 / 5-7 重构 | edge reconstruction / 5-7 reconstruction | реконструкція краю / реконструкція 5-7 | |
| 零能态 / 零能带 | zero-energy states / zero-energy band | стани з нульовою енергією / зона нульової енергії | |
| 准简并 | quasi-degenerate | квазівироджений | |
| 自旋极化 / 净磁化 / 磁性 | spin polarization / net magnetization / magnetism | спінова поляризація / сумарна намагніченість / магнетизм | |
| 紧束缚模型 | tight-binding model | модель сильного зв’язку | |
| Hubbard 模型 / Lieb 定理 | Hubbard model / Lieb's theorem | модель Габбарда / теорема Lieb | Lieb stays Latin | |
| 二部晶格 / 子格 | bipartite lattice / sublattice | дводольна ґратка / підґратка | alt. «біпартитна ґратка» |
| 半填充 | half filling | половинне заповнення | |
| 基态 / 激发态 | ground state / excited state | основний стан / збуджений стан | |
| 纳米带 / 量子环 | nanoribbon / quantum ring | нанострічка / квантове кільце | |
| 分数填充简并壳 | fractionally filled degenerate shell | частково заповнена вироджена оболонка | |
| 关联 | correlation | кореляція | |
| 组态相互作用 | configuration interaction (CI) | метод конфігураційної взаємодії (CI) | |
| 交换项 / 俄歇耦合 | exchange term / Auger coupling | обмінний доданок / оже-взаємодія | |
| 激子–双激子混合 | exciton–biexciton mixing | змішування екситонних і біекситонних станів | |
| 多激子产生 | multiple exciton generation | множинна генерація екситонів | |
| 带隙发光 | bandgap emission | крайова люмінесценція | |
| 纳米颗粒 | nanoparticle | наночастинка | |

### 3.7 DFT and computational methods

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 密度泛函理论 | density functional theory (DFT) | теорія функціонала густини (DFT) | alt. genitive «функціоналу» |
| 第一性原理 / 从头算 | first principles / ab initio | перші принципи (розрахунки з перших принципів) / ab initio | adj. «першопринципний» |
| 计算方法 | computational methods | обчислювальні методи | |
| 多体问题 | many-body problem | задача багатьох тіл | |
| Born–Oppenheimer 近似 | Born–Oppenheimer approximation | наближення Борна — Оппенгеймера | |
| 电子哈密顿量 | electronic Hamiltonian | електронний гамільтоніан | |
| 原子单位 | atomic units | атомні одиниці | inside `\text{}` (docs/07) |
| 电子密度 / 基态密度 | electron density / ground-state density | електронна густина / густина основного стану | |
| Hohenberg–Kohn 定理 | Hohenberg–Kohn theorems | теореми Гоенберга — Кона | |
| 能量泛函 | energy functional | функціонал енергії | |
| Kohn–Sham 方程 | Kohn–Sham equations | рівняння Кона — Шема (KS) | |
| 无相互作用参考体系 | non-interacting reference system | допоміжна система частинок, що не взаємодіють | |
| 交换关联能 / 交换关联泛函 | exchange–correlation energy / functional | обмінно-кореляційна енергія / обмінно-кореляційний функціонал | |
| 自洽 / 变分 | self-consistent / variational | самоузгоджений / варіаційний | |
| 雅各布天梯 | Jacob's ladder | драбина Якова | biblical; rung = «щабель» |
| LDA / GGA / meta-GGA | local density approximation / generalized gradient approximation / meta-GGA | наближення локальної густини (LDA) / узагальнене градієнтне наближення (GGA) / мета-GGA | |
| 杂化泛函 / 精确交换 | hybrid functional / exact exchange | гібридний функціонал / точний обмін | |
| 范围分离杂化 / 非局域关联 | range-separated hybrid / nonlocal correlation | гібридний функціонал із розділенням за відстанню / нелокальна кореляція | |
| 动能密度 | kinetic energy density | густина кінетичної енергії | |
| 带隙问题 / 导数不连续 | bandgap problem / derivative discontinuity | проблема ширини забороненої зони / розрив похідної | |
| 基本带隙 | fundamental gap | фундаментальна щілина | |
| 低估 / 高估 | underestimate / overestimate | занижувати / завищувати | |
| 误差抵消 | error cancellation | взаємна компенсація похибок | |
| 自旋–轨道耦合 | spin–orbit coupling (SOC) | спін-орбітальна взаємодія (SOC) | |
| 相对论效应 | relativistic effect | релятивістський ефект | |
| DFT+U / 自相互作用误差 | DFT+U / self-interaction error | DFT+U / похибка самовзаємодії | |
| 色散修正 | dispersion correction (DFT-D3) | дисперсійна поправка (DFT-D3) | |
| 平面波基组 / 截断能 | plane-wave basis set / cutoff energy | базис плоских хвиль / енергія відсікання | |
| 赝势 / PAW | pseudopotential / projector augmented wave (PAW) | псевдопотенціал / метод проєкційних приєднаних хвиль (PAW) | |
| 布里渊区 / k 点网格 / Γ 点 | Brillouin zone / k-point mesh / Γ point | зона Бріллюена / сітка k-точок / Γ-точка | assimilated eponym (Cyrillic); Monkhorst–Pack stays Latin |
| 真空层 | vacuum layer | шар вакууму | |
| 高斯基组 / 混合高斯-平面波 | Gaussian basis set / mixed Gaussian and plane-wave method | гауссів базисний набір / змішаний метод гауссових і плоских хвиль | |
| 缺陷形成能 | defect formation energy | енергія утворення дефекту | |
| 带电缺陷 / 电荷态 | charged defect / charge state | заряджений дефект / зарядовий стан | |
| 费米能级 | Fermi level (E_F) | рівень Фермі (E_F) | assimilated eponym (Cyrillic) |
| 势对齐 | potential alignment | вирівнювання потенціалу | |
| 有限尺寸修正 / 静电修正 | finite-size correction / electrostatic correction | поправка на скінченний розмір / електростатична поправка | «скінченний», not «кінцевий» |
| Makov–Payne / Freysoldt–Neugebauer–Van de Walle 修正 | Makov–Payne / FNV correction | поправка Makov–Payne / Freysoldt–Neugebauer–Van de Walle | |
| （热力学）跃迁能级 | (thermodynamic) charge transition level | (термодинамічний) рівень зарядового переходу | |
| Shockley–Read–Hall 复合 | Shockley–Read–Hall (SRH) recombination | рекомбінація Шоклі — Ріда — Голла (SRH) | |
| 本征载流子浓度 | intrinsic carrier concentration | власна концентрація носіїв | |
| 微动弹性带 | nudged elastic band (NEB) | метод пружної стрічки з підштовхуванням (NEB) | |
| 最小能量路径 / 势垒 | minimum-energy path / energy barrier | шлях мінімальної енергії / енергетичний бар’єр | |
| 反应坐标 / 图像 (NEB) | reaction coordinate / image | координата реакції / образ (проміжна конфігурація) | |
| 过渡态理论 / 谐波 | transition-state theory (TST) / harmonic | теорія перехідного стану (TST) / гармонічний | |
| 从头算分子动力学 | ab initio molecular dynamics (AIMD) | молекулярна динаміка ab initio (AIMD) | |
| Bader 电荷 / 零通量面 | Bader charge / zero-flux surface | заряди за Бейдером / поверхня нульового потоку | |
| Mulliken / Löwdin / Hirshfeld / DDEC 电荷 | Mulliken / Löwdin / Hirshfeld / DDEC charges | заряди за Маллікеном / Левдіном / Гіршфельдом / DDEC | |
| 电荷分析 | charge analysis | аналіз зарядів | |
| 光吸收 / 独立粒子近似 | optical absorption / independent-particle approximation | оптичне поглинання / наближення незалежних частинок | |
| Fermi 黄金规则 | Fermi's golden rule | золоте правило Фермі | assimilated eponym (Cyrillic) |
| 激子效应 / BSE / TDDFT | excitonic effects / Bethe–Salpeter equation (BSE) / time-dependent DFT (TDDFT) | екситонні ефекти / рівняння Бете — Солпітера (BSE) / залежна від часу DFT (TDDFT) | |
| ΔSCF | ΔSCF | ΔSCF (різниця самоузгоджених повних енергій) | |
| 代价标度 / 前因子 | cost scaling / prefactor | масштабування обчислювальної вартості / префактор | |
| 半经验 DFTB / xTB | semiempirical DFTB / xTB | напівемпіричні методи DFTB / xTB | |
| 经验赝势 / 紧束缚 | empirical pseudopotential / tight binding | емпіричний псевдопотенціал / сильний зв’язок | |
| 主力 | workhorse | основний інструмент | |
| 方法部分 | methods section | розділ «Методи» | |

### 3.8 Mathematics and physics

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 推导 | derivation | виведення | |
| 球形无限深势阱 | spherical infinite potential well | сферична нескінченно глибока потенціальна яма | |
| 径向方程 / 波函数 | radial equation / wavefunction | радіальне рівняння / хвильова функція | |
| 期望值 | expectation value | середнє значення | |
| 一阶微扰 | first-order perturbation | збурення першого порядку | |
| 库仑作用 | Coulomb interaction | кулонівська взаємодія | assimilated eponym (Cyrillic) |
| 关联修正 / 有效 Rydberg 能量 | correlation correction / effective Rydberg energy | кореляційна поправка / ефективна енергія Rydberg | |
| 约化质量 / 有效质量 | reduced mass (μ) / effective mass | зведена маса (μ) / ефективна маса | |
| 高斯分布 / 高斯积分 | Gaussian distribution / Gaussian integral | гауссів розподіл / гауссів інтеграл | assimilated eponym (Cyrillic) |
| 标准差 | standard deviation | стандартне відхилення | |
| 细致平衡 | detailed balance | детальна рівновага | |
| 黑体 / 光子通量 | blackbody / photon flux | абсолютно чорне тіло / потік фотонів | |
| 辐射极限 | radiative limit | випромінювальна межа (radiative limit) | |
| Shockley–Queisser 极限 | Shockley–Queisser limit | межа Шоклі — Квайссера | |
| AM1.5G | AM1.5G | AM1.5G | |
| 隧穿概率 / 隧穿衰减常数 | tunneling probability / tunneling decay constant (β) | ймовірність тунелювання / стала згасання під час тунелювання (β) | |
| 势垒高度 | barrier height | висота бар’єра | |
| 声子 | phonon | фонон | |
| Miller–Abrahams 速率 | Miller–Abrahams rate | швидкість переходу за моделлю Міллера — Абрахамса; стрибки Міллера — Абрахамса | |
| Marcus 理论 / 重组能 | Marcus theory / reorganization energy (λ) | теорія (модель) Маркуса / енергія реорганізації (λ) | |
| 自由能面 / 活化能 | free-energy surface / activation energy | поверхня вільної енергії / енергія активації | |
| 非绝热极限 / 经典核 | nonadiabatic limit / classical nuclei | неадіабатична межа / класичне наближення для ядер | |
| 电子耦合 | electronic coupling (H_ab) | електронний матричний елемент зв’язку (H_ab) | |
| 随机行走 | random walk | випадкове блукання | |
| 简单立方格子 / 近邻 | simple cubic lattice / nearest neighbor | проста кубічна ґратка / найближчий сусід | |
| 跳跃速率 | hopping rate | частота стрибків | |
| Einstein 关系 | Einstein relation | співвідношення Ейнштейна | |
| 跃迁偶极 / 取向因子 | transition dipole / orientation factor (κ²) | дипольний момент переходу / орієнтаційний фактор (κ²) | |
| 消光系数 / 折射率 | extinction coefficient / refractive index | коефіцієнт екстинкції / показник заломлення | |
| 发射谱 / 吸收谱 / 重叠积分 | emission spectrum / absorption spectrum / overlap integral | спектр випромінювання / спектр поглинання / інтеграл перекриття | |
| 转移效率 | transfer efficiency | ефективність перенесення | |
| 体积项 / 表面项 / 表面能 | volume term / surface term / surface energy | об’ємний доданок / поверхневий доданок / поверхнева енергія | |
| 摩尔体积 | molar volume | молярний об’єм | |
| 成核速率 | nucleation rate | швидкість зародкоутворення | |
| Gibbs–Thomson 溶解度 | Gibbs–Thomson solubility | розчинність Гіббса — Томсона | |
| 扩散控制生长 | diffusion-controlled growth | ріст, контрольований дифузією | |
| 单体耗尽 | monomer depletion | виснаження мономерів | |
| Nernst 方程 | Nernst equation | рівняння Нернста | |
| Butler–Volmer 方程 | Butler–Volmer equation | рівняння Батлера — Фольмера | |
| Poisson 方程 / Boltzmann 分布 | Poisson equation / Boltzmann distribution | рівняння Пуассона / розподіл Больцмана | |
| 线性化 / Debye–Hückel | linearization / Debye–Hückel approximation | лінеаризація / наближення Дебая — Гюккеля | |
| Nernst–Einstein 关系 | Nernst–Einstein relation | співвідношення Нернста — Ейнштейна | |
| 涨落-耗散 | fluctuation–dissipation (theorem) | флуктуаційно-дисипаційна теорема | |
| 漂移速度 | drift velocity | дрейфова швидкість | |
| 电导率 / 离子电导 | conductivity / ionic conductivity | питома провідність / іонна провідність | |
| Arrhenius 关系 | Arrhenius relation | рівняння Арреніуса | |
| Randles–Ševčík 方程 | Randles–Ševčík equation | рівняння Рендлса — Шевчика | |
| Helmholtz 近似 | Helmholtz approximation | наближення Гельмгольца | |
| Lagrange 乘子 | Lagrange multiplier | множник Лагранжа | |
| 线性方程组 | system of linear equations | система лінійних рівнянь | |
| 二阶展开 | second-order expansion | розклад до другого порядку | |
| 偏导 / 方向导数 / 梯度 | partial derivative / directional derivative / gradient | частинна похідна / похідна за напрямком / градієнт | not «часткова» |
| 光滑 / 可微 | smooth / differentiable | гладкий / диференційовний | |
| 变号 | change sign | змінювати знак | |
| 数量级 | order of magnitude | порядок величини | |
| 涨落 | fluctuation | флуктуація | |
| 电位 / 电压 | potential / voltage | потенціал / напруга | |
| 态 / 能级 / 离散化 | state / energy level / discretization | стан / енергетичний рівень / дискретизація | |
| 自旋 / 轨道 | spin / orbital | спін / орбіталь | |
| 体相 | bulk | об’ємний матеріал | «об’ємний PbS» |
| 熵 / 零点 | entropy / zero point | ентропія / нульова точка | |

### 3.9 Publication and meta

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 本库 | this collection | ця збірка | |
| 深度解析 | deep dive | докладний розбір | |
| 章节 / 节 (§) | chapter / section (§) | розділ / підрозділ (§) | |
| 代表论文 / 代表工作 | representative papers / representative work | характерні статті / характерна робота | |
| 一句话 | in one line | коротко | |
| 要点 | key points | основні результати | |
| 开放问题 | open questions | відкриті питання | |
| 据标题推断 | inferred from the title (EN also: 基于摘要的推断 → "inferred from the abstract"; ⚠️ 推断 → "⚠️ inferred") | висновок за назвою | |
| 请以原文为准 / 详见原文 | see the original paper (EN word order for "X 见原文 / X 请查原文": "see the original paper for X", not "for X, see the original paper") | орієнтуйтеся на оригінальну статтю / див. в оригінальній статті | «X 见原文» → «X див. в оригінальній статті»; 请以原文为准 → «орієнтуйтеся на оригінальну статтю» |
| 一般认知 | general knowledge | загальні знання | |
| 示意 / 非论文数据 | illustrative / not data from the paper | ілюстративний / не дані зі статті | |
| 不编造数据 | no data are invented | жодних вигаданих даних | |
| 来源 / 局限 | source / limitations | джерело / обмеження | |
| 处理流程 / 元数据 | pipeline / metadata | послідовність обробки / метадані | |
| 关键词规则 / 多标签分类 / 启发式 | keyword rules / multi-label classification / heuristic | правила за ключовими словами / багатоміткова класифікація / евристичний | |
| 主题 / 标签 / 主方向 | topic / tag / main thread | тема / мітка / основний напрям | |
| 研究主线 / 方向 | research thread / research area | напрям досліджень | |
| 作者消歧 | author disambiguation | розрізнення авторів | |
| 口径 | scope (counting method) | методика підрахунку | |
| 专利 / 基金 / 学生名单 / 邀请报告 | patents / grants / student lists / invited talks | патенти / гранти / списки студентів / запрошені доповіді | |
| 期刊 | journal | журнал | |
| 年度产出 | annual output | кількість публікацій за рік | |
| 合作者 | collaborator | співавтор | |
| 课题组 / 组 (Sargent 组) | research group (the Sargent group) | дослідницька група (група Sargent) | |
| 独立建组 / 独立课题组 | started his independent group / independent group | заснував власну групу / власна дослідницька група | |
| 博士生 | PhD student | аспірант | |
| 导师 / 博士导师 | supervisor / PhD supervisor | науковий керівник | |
| 简历 CV | CV | CV (резюме) | |
| 新闻稿 | press release | прес-реліз | |
| 个人页 / 研究者页 | profile page / researcher page | персональна сторінка / сторінка дослідника | |
| 公开 PDF / 页眉日期 | public PDF / header date | загальнодоступний PDF / дата в колонтитулі | |
| 研究概述 | research summary | огляд досліджень | |
| 资助 | funding | фінансування | |
| NSERC 资助 | NSERC funding | фінансування Ради з природничих та інженерних досліджень Канади (NSERC) | expand at first use in each file |
| 乌克兰科学侨民平台 | Ukrainian Science Diaspora platform | платформа «Українська наукова діаспора» | |
| 摘要（经 OpenAlex 获取） | abstract (retrieved via OpenAlex) | анотація (отримана через OpenAlex) | |
| 作品 (OpenAlex works) | works | роботи (works) | |
| 条目 / 记录 | item / record | запис | |

### 3.10 Biography and institutions

| 中文 | English | Українська | 备注 |
|---|---|---|---|
| 多伦多大学 | University of Toronto (U of T) | Торонтський університет (U of T) | |
| 多伦多大学士嘉堡校区 | University of Toronto Scarborough (UTSC) | Торонтський університет у Скарборо (UTSC) | |
| 物理与环境科学系 | Department of Physical and Environmental Sciences | кафедра фізичних наук і наук про довкілля | |
| 化学系 | Department of Chemistry | кафедра хімії | |
| 电气与计算机工程系 | Department of Electrical and Computer Engineering (ECE) | кафедра електротехніки та комп’ютерної інженерії (ECE) | |
| 切尔诺夫策国立大学 | Chernivtsi National University | Чернівецький національний університет | full official name: «… імені Юрія Федьковича» (optional) |
| 舍布鲁克大学 | Université de Sherbrooke | Університет Шербрука (Université de Sherbrooke) | |
| 加拿大国家研究委员会 | National Research Council Canada (NRC) | Національна дослідницька рада Канади (NRC) | |
| 微结构科学研究所 | Institute for Microstructural Sciences | Інститут мікроструктурних наук | |
| 加拿大化学会 | Canadian Society for Chemistry | Канадське хімічне товариство | |
| 加拿大化学大会 | Canadian Chemistry Conference | Канадська хімічна конференція | |
| 乌克兰 / 加拿大 / 巴塞罗那 / 卡尔加里 | Ukraine / Canada / Barcelona / Calgary | Україна / Канада / Барселона / Калгарі | place names in Cyrillic |
| 清洁能源 | clean energy | чиста енергетика | |
| 副教授 | associate professor | доцент | functional equivalent; alt. «асоційований професор» |
| 助理教授 | assistant professor | асистент-професор | |
| 高级研究员 Senior Research Associate | Senior Research Associate | старший науковий співробітник | |
| 博士后 | postdoctoral fellow | постдокторант | |
| 研究生导师 | graduate faculty (graduate supervisor) | науковий керівник аспірантів | |
| 副主编 | associate editor | асоційований редактор | |
| 学术副研究主任 | Academic Associate Director, Research | заступник наукового директора з досліджень | |
| 分会联合组织 | session co-organizer | співорганізатор секції | the CV says "Conference section co-organizer" |
| 博士 Ph.D. / 硕士 M.Sc. / 学士 B.Sc. | Ph.D. / M.Sc. / B.Sc. | PhD / магістр (M.Sc.) / бакалавр (B.Sc.) | in 2004 Ukraine the degree was formally «кандидат наук»; do not add this unless the source says so |
| 半导体物理 / 半导体微电子学 | semiconductor physics / semiconductor microelectronics | фізика напівпровідників / напівпровідникова мікроелектроніка | |
| 论文 (学位) | thesis | дисертація | thesis title: keep the CV's English "Optical properties of group III nitride alloys"; UK may add a gloss: «(оптичні властивості твердих розчинів нітридів III групи)» |
| 研究生课程 | graduate course | курс для аспірантів | |
| 密度泛函理论 (CHM 1453) | Density Functional Theory | теорія функціонала густини | course codes stay |
| 化学热力学与动力学 | Chemical Thermodynamics and Kinetics | хімічна термодинаміка та кінетика | |
| 原子结构与光谱 | Atomic Structure and Spectroscopy | будова атома та спектроскопія | |
| Introductory Chemistry II（入门化学 II） | Introductory Chemistry II | Introductory Chemistry II (вступний курс хімії II) | course name as in the CV ("Introductory chemistry II"); keep the English name, UK adds the gloss in brackets |
| 高级化学实验 | Advanced Chemistry Laboratory | поглиблений хімічний практикум | |
| 实验室 (Clean Energy Lab) | lab (Clean Energy Lab) | лабораторія (Clean Energy Lab) | the name stays Latin |
