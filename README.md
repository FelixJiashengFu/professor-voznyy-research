# 光与晶格 · Lumen & Lattice

**Oleksandr (Alex) Voznyy 教授研究全景 · The research of Prof. Oleksandr (Alex) Voznyy**

<a href="https://github.com/FelixJiashengFu/professor-voznyy-research#start-of-content" title="打开仓库后，点击右上角的 Star"><img src=".github/star-zh.svg" width="182" height="36" alt="在 GitHub 点星 · professor-voznyy-research"></a>

> 一个系统整理多伦多大学士嘉堡校区（UTSC）**Oleksandr (Alex) Voznyy** 教授全部可查研究的知识库：论文全集索引、按方向的深度解析、背后的化学原理、器件/技术原理，以及底层数学推导。
>
> *Lumen & Lattice* is a structured knowledge base of Prof. Oleksandr (Alex) Voznyy's research (University of Toronto Scarborough): a complete publication index, per-topic deep dives, and the chemistry, device physics and mathematics underneath. **Chinese first, English alongside.**

---

## 网站 · Website

本库自带一个可浏览的网站，放在 [`site/`](site/)，内容与下面的 Markdown 同源（由 `scripts/build_site.py` 生成）。
The repo ships a browsable website in [`site/`](site/), generated from the same Markdown by `scripts/build_site.py`.

网站右上角可切换 **中文 / English / Українська**（乌克兰语是 Voznyy 教授母国的语言）。中文为原文，英文与乌克兰文为 AI 翻译，逐章经脚本核对公式、数字与链接，说明见 [`i18n/`](i18n/README.md)。
The site switches between **Chinese, English and Ukrainian** (the language of Prof. Voznyy's home country) from the top-right corner. Chinese is the original; the English and Ukrainian editions are AI translations checked chapter by chapter for formulas, numbers and links — see [`i18n/`](i18n/README.md).

| 打开方式 How to open | 做法 Steps |
|---|---|
| 在线 Online | <https://felixjiashengfu.github.io/professor-voznyy-research/>（开启 GitHub Pages 后生效，见下 · live once Pages is switched on, see below） |
| 直接双击 From disk | 下载（Code → Download ZIP）或克隆本库，双击 `site/index.html`。正文离线可读，公式和字体需要联网。 Download or clone, then double-click `site/index.html`; text works offline, formulas and fonts need internet. |
| 本地服务器 Local server | `python3 -m http.server -d site 8000`，然后打开 <http://localhost:8000> |

**开启 GitHub Pages（仓库所有者，只需一次）· Switch on Pages (repo owner, once)**

1. 仓库 **Settings → Pages → Build and deployment → Source** 选 **GitHub Actions**。
2. **Actions → 发布网站 · Deploy site → Run workflow**。之后每次 `site/` 有改动推到 `main`，网站会自动重新发布（见 [`.github/workflows/pages.yml`](.github/workflows/pages.yml)）。

> GitHub Free 账户只能从**公开**仓库发布 Pages；私有仓库需要 GitHub Pro 等付费方案。无论哪种，Pages 网站本身对所有人可见。
> On GitHub Free, Pages publishes only from public repositories; a private repository needs GitHub Pro or another paid plan. Either way the Pages site itself is public. ([GitHub's plans](https://docs.github.com/en/get-started/learning-about-github/githubs-plans))

**更新网站 · Rebuild:** 改 Markdown → `python3 scripts/build_site.py` → 提交 `site/` 并推到 `main`。

## 一页速览 · At a glance

| 项目 Item | 内容 Detail | 来源 Source |
|---|---|---|
| 现职 Position | 副教授（清洁能源），UTSC 物理与环境科学系（2024–）；2018–2024 助理教授 | [CV](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf) |
| 实验室 Lab | Clean Energy Lab, UTSC | [U of T News 2023](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently) |
| 学历 Education | 博士 半导体物理，切尔诺夫策国立大学（乌克兰），2004 | CV |
| 博后/研究员 | 舍布鲁克大学（2005–08）→ 加拿大国家研究委员会 NRC（2008–11）→ 多伦多大学 ECE Sargent 组高级研究员（2011–18） | CV |
| ORCID | [0000-0002-8656-5074](https://orcid.org/0000-0002-8656-5074) | OpenAlex |
| 论文 Publications | 本库 284 条（OpenAlex 作品去除勘误、附文与重复记录，快照 2026-12-28）；去重期刊论文 **235 篇**，OpenAlex 引用 **≈53,200**，按此列表计算 h ≈ 106 | [`papers/statistics.md`](papers/statistics.md) |
| 获奖 Awards | 2023 Strem Chemicals Award（CSC，无机化学）；2023 UTSC Pre-Tenure Research Award 等 | CV |

## 五大研究方向 · Five research threads

| 时期 Period | 单位 Where | 主要课题 Main topics |
|---|---|---|
| 2000–2004 | 切尔诺夫策国立大学（博士） | III 族氮化物合金的带隙弯曲（bowing） |
| 2005–2008 | 舍布鲁克大学（博士后） | 硫醇自组装单层（SAM）在 GaAs/Au 上的结构与吸附 |
| 2008–2011 | 加拿大国家研究委员会 NRC（博士后） | 石墨烯量子点、CdSe 纳米晶激子/双激子精细结构 |
| 2011–2018 | 多伦多大学 Sargent 组（高级研究员） | 胶体量子点表面与陷阱理论 → 钙钛矿、电催化 |
| 2018– | UTSC 独立课题组 | ML 材料发现、电池、碳捕集，以及钙钛矿与电催化 |

| # | 方向 Thread | 深度解析 Deep dive | 关键词 |
|---|---|---|---|
| 1 | 胶体量子点 Colloidal QDs | [`docs/01-colloidal-quantum-dots.md`](docs/01-colloidal-quantum-dots.md) | 量子限域、配体化学、陷阱态、掺杂、Stokes 位移、光伏/LED/探测器 |
| 2 | 金属卤化物钙钛矿 Perovskites | [`docs/02-halide-perovskites.md`](docs/02-halide-perovskites.md) | 容忍因子、缺陷容忍、准二维、能量漏斗、相稳定性、无铅 |
| 3 | 电催化与碳捕集 Electrocatalysis | [`docs/03-electrocatalysis.md`](docs/03-electrocatalysis.md) | 计算氢电极、标度关系、OER、CO2RR、NRR、醌类电化学碳捕集 |
| 4 | 机器学习与计算发现 ML discovery | [`docs/04-machine-learning-materials.md`](docs/04-machine-learning-materials.md) | GNN、PDOS 指纹、MLIP、Δ-学习、主动学习、GNN 反演生成分子 |
| 5 | 电池与储能 Batteries | [`docs/05-batteries-energy-storage.md`](docs/05-batteries-energy-storage.md) | 正极电压、富锂层状氧化物、CEI、固态电解质、锌离子电容 |
| — | 学术履历 Biography | [`docs/00-biography.md`](docs/00-biography.md) | 学历、任职、奖项、教学、服务 |
| 0 | 早期工作 Early work | [`docs/06-early-work.md`](docs/06-early-work.md) | III 族氮化物带隙弯曲（bowing）、硫醇 SAM、石墨烯量子点、激子精细结构 |

## 底层方法与数学 · Methods & math

| 文件 | 内容 |
|---|---|
| [`docs/07-dft-and-methods.md`](docs/07-dft-and-methods.md) | 密度泛函理论（据 CV，他 2019–2024 年在 UofT 讲授研究生课 CHM 1453 DFT）、缺陷形成能、NEB、AIMD、Bader 电荷 |
| [`math/derivations.md`](math/derivations.md) | 逐步推导：Brus 方程、Shockley–Queisser 极限、Marcus/Miller–Abrahams 跃迁、Förster 能量转移、Nernst/Butler–Volmer、计算氢电极、Debye 屏蔽、Nernst–Einstein、正极电压、GNN 消息传递与输入梯度 |
| [`docs/08-glossary.md`](docs/08-glossary.md) | 中英术语表 Glossary |

## 论文索引 · Paper indexes

- [`papers/key-papers.md`](papers/key-papers.md) — **70 篇关键论文逐篇解读**（基于原文摘要，中文解读 + 英文要点）
- [`papers/index-by-year.md`](papers/index-by-year.md) — 全部条目按年份（含 DOI 链接、作者位次、引用数）
- [`papers/index-by-topic.md`](papers/index-by-topic.md) — 全部条目按主题
- [`papers/statistics.md`](papers/statistics.md) — 统计：年度产出、期刊分布、Top-25 高被引、合作者
- [`data/openalex_works.psv`](data/openalex_works.psv) — 原始数据（管道符分隔），`python3 scripts/build_index.py` 重新生成索引

## 可信度约定 · Evidence legend

本库**只引用真实文献**，每条都带 DOI。正文使用三种标记：

| 标记 | 含义 |
|---|---|
| ✅ | 已对照原文摘要或官方页面核实 Verified against the paper's abstract or an official page |
| 📘 | 教科书级背景知识，用于解释原理，**不是**对该论文内容的断言 Textbook background, not a claim about the paper |
| ⚠️ | 推断，或未能对照原文核实的细节，请阅读原文确认 Inference / not verified — check the paper |

方法、数据来源与局限见 [`docs/09-sources-and-methodology.md`](docs/09-sources-and-methodology.md)。

## 如何阅读 · Suggested reading path

1. 先看 [`papers/statistics.md`](papers/statistics.md) 了解全貌；
2. 按兴趣进入某个方向的深度解析，每篇文档都是「问题 → 化学/物理原理 → 数学 → 代表论文 → 开放问题」结构；
3. 遇到公式看 [`math/derivations.md`](math/derivations.md)，遇到术语查 [`docs/08-glossary.md`](docs/08-glossary.md)。

---

*本库为独立整理的学习资料，与 Voznyy 教授及多伦多大学无隶属关系。This is an independent study resource, not affiliated with Prof. Voznyy or the University of Toronto.*
