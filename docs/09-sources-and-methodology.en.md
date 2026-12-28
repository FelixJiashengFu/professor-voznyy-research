# Sources and methodology

## 1. Sources

| Source | Used for | Link |
|---|---|---|
| **OpenAlex** author A5051815230 (ORCID 0000-0002-8656-5074) | Metadata for all papers (title, year, journal, DOI, author position, citation count) and abstracts where available; first snapshot taken on 2026-12-04, updated on 2026-12-28 | `https://api.openalex.org/works?filter=author.id:A5051815230` |
| Voznyy's CV (public PDF on the Ukrainian Science Diaspora platform; 2025 in the file name, header date 2024-04) | Education, employment, research summary, awards, teaching, service | [PDF](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf) |
| U of T News (2023-02-07) | Clean Energy Lab, 1000-fold ML speedup, Niagara supercomputer, NSERC funding | [Link](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently) |
| Event page of the Brockhouse Institute for Materials Research, McMaster University (seminar of 2026-03-06) | Talk title, time and place, abstract, and speaker bio | [Link](https://brockhouse.mcmaster.ca/events/what-ai-can-and-cannot-do-for-materials-discovery/) |
| Semantic Scholar API | Fallback source when OpenAlex lacks an abstract (so far used for 2 papers: Kim et al., *Nano Energy* 2020; Zhao et al., *Nano Energy* 2019) | `https://api.semanticscholar.org/graph/v1/paper/DOI:…` |
| Crossref API | Checking record types (found 1 erratum); abstract for 1 conference paper (Voznyy & Dubowski, *MRS Proc.* 2006) | `https://api.crossref.org/works/DOI` |
| Lawson Climate Institute project page | PhD project (ML-predicted PDOS to accelerate the discovery of battery materials) | [Link](https://lci.utoronto.ca/project/accelerated-discovery-of-battery-materials-using-ml-predicted-projected-density-of-states/) |

Other public pages that were found but not used in depth: [UTSC profile page](https://utsc.utoronto.ca/physsci/node/700), [U of T Discover Research](https://discover.research.utoronto.ca/24655-oleksandr-voznyy), [Acceleration Consortium researcher page](https://acceleration.utoronto.ca/researcher/oleksandr-voznyy), [LCI member page](https://lci.utoronto.ca/member/alex-voznyy/), and [OVIN (Ontario Vehicle Innovation Network) researcher page](https://www.ovinhub.ca/researchers/oleksandr-voznyy/).

## 2. Pipeline

1. On 2026-12-04 all 293 works by this author were retrieved from OpenAlex; after errata and paratext were removed, 284 items remained. The 2026-12-28 update added 1 journal paper ([Dinic et al., *JACS* 2026](https://doi.org/10.1021/jacs.6c18284)) and refreshed all citation counts. An institutional-repository record from 2015 that appeared at the same time is a copy of an SPIE report already included, so it was not added; a 2024 *Cell Rep. Phys. Sci.* record that OpenAlex lists as an article is, according to Crossref, an erratum to the [2023 urea-detection paper](https://doi.org/10.1016/j.xcrp.2023.101521), so it was removed. The result is **284 items**, saved as [`data/openalex_works.psv`](../data/openalex_works.psv).
2. `scripts/build_index.py` removed duplicates (different versions with the same title, German-edition copies of Angewandte papers, multiple versions of a preprint), counted article/review/letter records as journal items (**235 papers**), and assigned the rest to preprints/conference items/datasets.
3. Papers were assigned one or more tags (QD, PVK, CAT, BAT, ML, SURF, THEORY, OTHER) by **title keyword rules**; the rules can be viewed and modified in the script.
4. For Voznyy's first- and last-author papers and for papers with ≥400 citations, their OpenAlex abstracts were read (55 papers in all had abstracts), and the deep dives and [`papers/key-papers.md`](../papers/key-papers.md) were written on that basis. On 2026-12-28 we also read the abstracts of 21 papers with ≥100 citations that the chapters had not yet discussed, plus 1 new paper, and wrote them into [01](01-colloidal-quantum-dots.md) and [02](02-halide-perovskites.md); 4 of these have no usable abstract and are marked ⚠️. A second pass the same day read the remaining 48 (mostly less-cited papers and cross-disciplinary collaborations) and wrote them into [01](01-colloidal-quantum-dots.md), [02](02-halide-perovskites.md), [06](06-early-work.md) and [07](07-dft-and-methods.md); 3 of them have no abstract and are marked ⚠️. With that, every one of the 235 journal papers in the list appears at least once in the chapters.
5. The sections on principles and mathematics are textbook-level background (📘), independent of any specific paper.

## 3. Limitations (please read)

- **Author disambiguation**: OpenAlex's automatic disambiguation may occasionally miss a paper or include one by mistake. The Google Scholar figures (CV: h-index 102, about 47,500 citations, 2025-04) differ from this collection's OpenAlex snapshot in both counting scope and point in time, so the two cannot be compared directly. A missing paper can be added directly by appending a row to `data/openalex_works.psv` and rerunning the script. During the 2026-12-28 update, 3 preprints were still attributed to this author when looked up by DOI but no longer appeared in the author's list of works; these 3 keep their 2026-12-04 data.
- **Missing abstracts**: some papers in Nature-family journals have no abstract in OpenAlex (e.g., Zhong 2020 *Nature*, Dong 2020 *Nat. Nanotechnol.*). These entries are marked ⚠️: their details could not be checked against the abstract (some come from general knowledge), so please see the original paper; **no data are invented**.
- **"Last author" ≠ "corresponding author"**: author position is only a statistical fact; corresponding authorship was not checked paper by paper.
- **Topic classification is heuristic**: it is based on title keywords and may mislabel papers; papers that span several research areas appear under multiple topics.
- **Citation counts change**: citations are from the 2026-12-28 snapshot.
- **Not included**: grants, student lists, and invited talks ([00 Biography](00-biography.md) includes only the 1 talk that can be verified on public pages; for these items the CV only notes "up-to-date list is provided on the PTR form," and that form is not public); the CV lists no patents.

## 4. How to update

```bash
# 1) Re-export with the OpenAlex API (either a browser or curl works)
#    https://api.openalex.org/works?filter=author.id:A5051815230&per_page=200&page=1
# 2) Update the data following the column format of data/openalex_works.psv
# 3) Regenerate the index
python3 scripts/build_index.py
```
