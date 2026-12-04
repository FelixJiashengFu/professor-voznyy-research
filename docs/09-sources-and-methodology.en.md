# Sources and methodology

## 1. Sources

| Source | Used for | Link |
|---|---|---|
| **OpenAlex** author A5051815230 (ORCID 0000-0002-8656-5074) | Metadata for all papers (title, year, journal, DOI, author position, citation count) and abstracts where available; snapshot taken on 2026-12-04 | `https://api.openalex.org/works?filter=author.id:A5051815230` |
| Voznyy's CV (public PDF on the Ukrainian Science Diaspora platform; 2025 in the file name, header date 2024-04) | Education, employment, research summary, awards, teaching, service | [PDF](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf) |
| U of T News (2023-02-07) | Clean Energy Lab, 1000-fold ML speedup, Niagara supercomputer, NSERC funding | [Link](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently) |
| Lawson Climate Institute project page | PhD project (ML-predicted PDOS to accelerate the discovery of battery materials) | [Link](https://lci.utoronto.ca/project/accelerated-discovery-of-battery-materials-using-ml-predicted-projected-density-of-states/) |

Other public pages that were found but not used in depth: [UTSC profile page](https://utsc.utoronto.ca/physsci/node/700), [U of T Discover Research](https://discover.research.utoronto.ca/24655-oleksandr-voznyy), [Acceleration Consortium researcher page](https://acceleration.utoronto.ca/researcher/oleksandr-voznyy), and [LCI member page](https://lci.utoronto.ca/member/alex-voznyy/).

## 2. Pipeline

1. All 293 works by this author were retrieved from OpenAlex; after errata and paratext were removed, **284 items** remained and were saved as [`data/openalex_works.psv`](../data/openalex_works.psv).
2. `scripts/build_index.py` removed duplicates (different versions with the same title, German-edition copies of Angewandte papers, multiple versions of a preprint), counted article/review/letter records as journal items (**234 papers**), and assigned the rest to preprints/conference items/datasets.
3. Papers were assigned one or more tags (QD, PVK, CAT, BAT, ML, SURF, THEORY, OTHER) by **title keyword rules**; the rules can be viewed and modified in the script.
4. For Voznyy's first- and last-author papers and for papers with ≥400 citations, their OpenAlex abstracts were read (55 papers in all had abstracts), and the deep dives and [`papers/key-papers.md`](../papers/key-papers.md) were written on that basis.
5. The sections on principles and mathematics are textbook-level background (📘), independent of any specific paper.

## 3. Limitations (please read)

- **Author disambiguation**: OpenAlex's automatic disambiguation may occasionally miss a paper or include one by mistake. The Google Scholar figures (CV: h-index 102, about 47,500 citations, 2025-04) differ from this collection's OpenAlex snapshot in both counting scope and point in time, so the two cannot be compared directly. A missing paper can be added directly by appending a row to `data/openalex_works.psv` and rerunning the script.
- **Missing abstracts**: some papers in Nature-family journals have no abstract in OpenAlex (e.g., Zhong 2020 *Nature*, Dong 2020 *Nat. Nanotechnol.*). These entries are marked ⚠️: their details could not be checked against the abstract (some come from general knowledge), so please see the original paper; **no data are invented**.
- **"Last author" ≠ "corresponding author"**: author position is only a statistical fact; corresponding authorship was not checked paper by paper.
- **Topic classification is heuristic**: it is based on title keywords and may mislabel papers; papers that span several research areas appear under multiple topics.
- **Citation counts change**: citations are from the 2026-12-04 snapshot.
- **Not included**: grants, student lists, and invited talks (for these the CV only notes "up-to-date list is provided on the PTR form," and that form is not public); the CV lists no patents.

## 4. How to update

```bash
# 1) Re-export with the OpenAlex API (either a browser or curl works)
#    https://api.openalex.org/works?filter=author.id:A5051815230&per_page=200&page=1
# 2) Update the data following the column format of data/openalex_works.psv
# 3) Regenerate the index
python3 scripts/build_index.py
```
