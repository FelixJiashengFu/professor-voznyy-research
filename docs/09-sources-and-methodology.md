# 来源与方法 · Sources & Methodology

## 1. 数据来源 · Sources

| 来源 | 用途 | 链接 |
|---|---|---|
| **OpenAlex** 作者 A5051815230（ORCID 0000-0002-8656-5074） | 全部论文元数据（标题、年份、期刊、DOI、作者位次、引用数）及可获取的摘要；快照 2026-12-04 | `https://api.openalex.org/works?filter=author.id:A5051815230` |
| Voznyy CV（乌克兰科学侨民平台公开 PDF，文件名标注 2025，页眉日期 2024-04） | 学历、任职、研究概述、奖项、教学、服务 | [PDF](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf) |
| U of T News（2023-02-07） | Clean Energy Lab、ML 加速 1000 倍、Niagara 超算、NSERC 资助 | [链接](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently) |
| Lawson Climate Institute 项目页 | 博士生项目（ML 预测 PDOS 加速电池材料发现） | [链接](https://lci.utoronto.ca/project/accelerated-discovery-of-battery-materials-using-ml-predicted-projected-density-of-states/) |

其他检索到但未深入使用的公开页面：[UTSC 个人页](https://utsc.utoronto.ca/physsci/node/700)、[U of T Discover Research](https://discover.research.utoronto.ca/24655-oleksandr-voznyy)、[Acceleration Consortium 研究者页](https://acceleration.utoronto.ca/researcher/oleksandr-voznyy)、[LCI 成员页](https://lci.utoronto.ca/member/alex-voznyy/)。

## 2. 处理流程 · Pipeline

1. 从 OpenAlex 拉取该作者全部 293 条作品，去掉 erratum 与 paratext，得到 **284 条**，保存为 [`data/openalex_works.psv`](../data/openalex_works.psv)；
2. `scripts/build_index.py` 去重（同题不同版本、Angewandte 德文版、预印本多版本），把 article/review/letter 作为期刊条目（**234 篇**），其余归入预印本/会议/数据集；
3. 按**标题关键词规则**多标签分类（QD、PVK、CAT、BAT、ML、SURF、THEORY、OTHER），规则可在脚本中查看和修改；
4. 对 Voznyy 一作/末位论文及引用 ≥400 的论文，读取 OpenAlex 的摘要（共 55 篇有摘要），据此撰写深度解析与 [`papers/key-papers.md`](../papers/key-papers.md)；
5. 原理与数学部分为教科书级背景（📘），独立于具体论文。

## 3. 局限 · Limitations（务必阅读）

- **作者消歧**：OpenAlex 的自动消歧可能漏收或误收个别论文。Google Scholar 的数字（CV：h-index 102、约 47,500 引用，2025-04）与本库 OpenAlex 快照的口径和时间点都不同，两者不能直接比较。发现遗漏可直接在 `data/openalex_works.psv` 追加一行后重跑脚本。
- **摘要缺失**：部分 Nature 系期刊论文在 OpenAlex 中没有摘要（如 Zhong 2020 *Nature*、Dong 2020 *Nat. Nanotechnol.*），这些条目标为 ⚠️：其中的细节未能对照摘要核对（部分出自一般认知），请以原文为准；**不编造数据**。
- **"末位作者"≠"通讯作者"**：位次只是统计事实，未逐篇核对通讯作者。
- **主题分类为启发式**：基于标题关键词，可能有误标；跨方向论文会出现在多个主题下。
- **引用数会变**：引用为 2026-12-04 快照。
- **未包含**：基金、学生名单、邀请报告（CV 对这几项只注明 "up-to-date list is provided on the PTR form"，该表未公开）；CV 未列出专利。

## 4. 更新方法 · How to update

```bash
# 1) 用 OpenAlex API 重新导出（浏览器或 curl 均可）
#    https://api.openalex.org/works?filter=author.id:A5051815230&per_page=200&page=1
# 2) 按 data/openalex_works.psv 的列格式更新
# 3) 重新生成索引
python3 scripts/build_index.py
```
