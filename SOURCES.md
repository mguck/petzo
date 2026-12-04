# Petzo source index

The site's rule: **every number on a page must be traceable to a named source.** AI-generated filler has no sources; this site does. This file is the master list. Before writing any article, take its anchor from here — never from memory.

Verified 4 December 2026. "OK" = returned HTTP 200 on that date. A source may move; re-check the URL when you use it, and update this file if it breaks.

## Tier 1 — breed standards (primary, static)

| Source | URL | Status | Use for | Refresh |
|---|---|---|---|---|
| AKC dog breeds | https://www.akc.org/dog-breeds/ | OK | 200+ breeds: weight, height, temperament, group, lifespan | Annual |
| AKC individual breed | https://www.akc.org/dog-breeds/{slug}/ | OK | Slug = lowercase name, hyphens (e.g. /golden-retriever/) | On demand |
| AKC expert advice | https://www.akc.org/expert-advice/ | OK | Behaviour and care articles, written by AKC staff | Annual |
| CFA breeds | https://cfa.org/breeds/ | OK | 40+ cat breeds: standard, body type, temperament | Annual |
| TICA breeds | https://tica.org/breeds/ | 403 to curl (browser OK) | Cat standards; cross-check CFA | Annual |

AKC page loads breed data lazily — the HTML list is partial. Do not assume a breed is missing just because it isn't in the first fetch.

## Tier 2 — peer-reviewed research (primary, the real moat)

Every paper below is open access or has an open abstract. Cite the DOI, not a blog summary.

| Paper | DOI / link | Status | What it supports | Used on |
|---|---|---|---|---|
| Raffan et al. 2016, POMC deletion in dogs | https://doi.org/10.1016/j.cmet.2016.04.012 | OK | 12% of Labradors, 0.33 SD per allele, only Lab + flat-coated retriever | /labrador-appetite/ |
| Packer et al. 2013, "How long and low can you go?" | https://doi.org/10.1371/journal.pone.0069650 | OK | BL:HW 1.1→0.30, 1.5→0.68 IVDE probability; 700 dogs | /dachshund-jumping/ |
| Hall, Carter & O'Neill 2020, heatstroke in UK dogs | https://doi.org/10.1038/s41598-020-66015-8 | OK | 900,000 dogs; bulldog 14×, chow 17× vs Labrador; 1 in 7 fatal | /french-bulldog-heat/ |
| Hall et al. 2020, exertional heat illness | https://doi.org/10.3390/ani10081324 | OK | 74.2% of heat illness from exercise, not cars | /french-bulldog-heat/ |
| Coren 1994, *The Intelligence of Dogs* | Book, no DOI | — | Border Collie ranked #1 of 110 by 200 obedience judges | /border-collie-exercise/ |

Finding more papers: PubMed (`https://pubmed.ncbi.nlm.nih.gov/?term={query}`), PMC (`https://pmc.ncbi.nlm.nih.gov/`). Search by species + condition + breed. Always open the paper before citing — abstract numbers only.

## Tier 3 — regulatory and official (primary, static)

| Source | URL | Status | Use for | Refresh |
|---|---|---|---|---|
| AAFCO | https://www.aafco.org/consumers/understanding-pet-food/ | OK | Feeding directions are "guidelines that may need revising"; adequacy statements | Annual |
| AVMA pet owner care | https://www.avma.org/resources-tools/pet-owners/petcare | OK | General care; vaccination schedules | Annual |
| APOP | https://www.petobesityprevention.org/ | OK | Obesity prevalence, body condition score | Annual |
| Merck Veterinary Manual | https://www.merckvetmanual.com/ | OK | Clinical reference for crossing-checking disease claims | Annual |
| VCA Know Your Pet | https://vcahospitals.com/know-your-pet | OK | Plain-language clinical reference | Annual |

AAFCO sub-pages are blocked to curl (404) but readable in a browser — fetch with WebFetch, not curl.

## Tier 4 — commercial price data (proprietary, manual refresh)

| Brand | Data | URL | Refresh |
|---|---|---|---|
| Ollie | $2.84/day for 3 lb; $8.70/day for 45 lb; $13.10/day for 100 lb; $1.66/meal full fresh | https://www.myollie.com/pricing | Quarterly |
| The Farmer's Dog | Two-week quote for 45 lb and 72 lb dogs | https://www.thefarmersdog.com/pricing | Quarterly |
| Butternut Box |估值器 12–15 kg dog £1.76–£2.34/day | https://butternutbox.com/pricing | Quarterly |
| Smalls (cat) | Fresh cat food weekly price | https://www.smalls.com/pricing | Quarterly |

Brand prices change. Re-check before updating any cost page. Never publish a price you did not see this quarter.

## How to use this file

1. Pick a topic from TOPICS.md.
2. Find its anchor source here (or add a new one — verify the URL first).
3. Read the source. Write down the exact figure and where on the page it appears.
4. Write the article with the figure, a `tab-note` naming the source, and a DOI/link when one exists.
5. Add the new source to this table if it isn't here.
