# MAHI CMS-003 | Distributed collective memory

December 26, 2026 · Option E selected for research · Synthetic pilot 1.0

## Generation Zero | Collective memory

> **The network learns how to deliver.**
>
> **The agent inherits the means to discover.**
>
> **The collective inherits the responsibility to remember.**
>
> **Every generation inherits the freedom to question.**

**Deduplicate the information without deduplicating the history.**

### The Efficiency of Collective Memory

> The collective shall minimize unnecessary duplication of knowledge while preserving sufficient independent redundancy to ensure its integrity, accessibility, continuity and recovery.

### The Preservation of Historical Context

> The identification of identical information shall never independently justify the destruction of its distinct historical context, origin, significance or evidentiary value.

### The Independence of Discovery

> No individual participant, repository, routing authority or administrative institution shall possess exclusive operational control over the discovery of legitimately accessible collective knowledge.

### The Integrity of Knowledge Routing

> The frequency with which information is requested shall influence the efficiency of its retrieval without independently establishing its truth, importance or constitutional significance.

## What the pilot found

**A high rate of successful requests can hide how much of the historical record is out of reach.** With only one site accessible, E served 91.57% of requests but could retrieve the content for just 53.88% of historical events. The index still listed all events. Hot content dominated the requests.

Each of ten trials gave 10,000 separate events a total of 2,000 distinct bodies. Each body appeared five times. All historical references survived the normal-operation checks. E stored three durable replicas of each unique body, preserved the full index at each site and cached recent reads. Its modeled footprint was 76.96% smaller than A’s. The assumed duplicate rate determines much of the saving.

| Design | Total MB | Modeled mean ms | Regional requests served | Cross-pair requests served | Events accessible at one site |
|---|---:|---:|---:|---:|---:|
| A · Conventional replication | 127.86 | 5.63 | 80.41% | 79.45% | 49.89% |
| B · Central deduplication | 8.74 | 8.68 | 33.17% | 33.43% | 0% |
| C · Distributed deduplication | 27.88 | 5.54 | 79.90% | 79.06% | 50.10% |
| D · Distributed with caching | 29.46 | 1.44 | 98.37% | 98.40% | 53.30% |
| E · Seeded with regional replicas and caching | 29.46 | 0.78 | 100% | 97.94% | 53.88% |

E placed a copy in every modeled region. Its regional success follows from that design. D slightly outperformed E when the partition crossed regional boundaries. In the separate single-copy fault drill, E repaired all 200 affected copies across ten trials. B had no second copy to recover from. No design was tested against loss of the trusted index.

**Research decision.** Keep D as a comparator. Test rare historical records and designated constitutional records separately from routine demand. Compare real storage, transfer and verification costs before changing any Gas allocation. The resource scores in summary.csv are sensitivity examples only. The experiment models a shift in where survivors request data. A full population contraction study remains open.

See README.md in the experiment package for assumptions, limitations and replay instructions.
