# Caligus–salmon co-folding v2: candidate set and sizing

## Why v2
v1 folded 505 sequence-selected pairs. The shortlist was not enriched for structural support over random pairs (STRONG 1.6% vs 1.2%, one-sided Fisher p = 0.65). STRONG calls also occur in about 1.2% of random pairs and 2.9% of shuffled pairs. So in v2 the denominator is designed in from the start: (i) estimate the background rate properly; (ii) fold where the prior is high (the protease–inhibitor axis that holds the defensible v1 hits).

## Filters applied before selection (v1 remediation, no folding needed)
- Salmon targets: drop UniProt topology 'Cytoplasmic side' / 'Lipid-anchor' (194) and de novo SP rescues (326) -> 2,279 of 2,799 eligible.
- Louse proteases: drop catalytic_integrity == 'degraded' (keep intact and unannotated).
- Inhibitor side: canonical families only (Kunitz, Kazal, serpin, cystatin, TIL, WAP, antistasin, pacifastin, TIMP); A2M/C3 traps and VWD-TIL mucins excluded.
- One construct per protein: the v1 construct if one exists (keeps runs and MSAs comparable/reusable), otherwise the shortest construct containing the family domain.
- Redundancy: MMseqs2 clustering at 90% identity, 80% coverage, within each set; v1 constructs kept as representatives.

## Arms
| arm | definition | pairs |
|---|---|---|
| F1 | louse inhibitor (75) x salmon protease (103), class-matched | 3,539 |
| F2 | louse protease (185) x salmon inhibitor (76), class-matched | 5,726 |
| R1 | random grid: 64 louse x 32 salmon proteins, all combinations | 2,048 |
| R2 | uniform random sample of the ranked 55,735 pairs (eligible 54,010) | 1,000 |
| C | 150 F1 + 150 F2 pairs with louse chain residue-shuffled | 300 |

Class matching: serine protease <-> Kunitz/Kazal/serpin/TIL/WAP/antistasin/pacifastin; metalloprotease <-> TIMP; cysteine protease <-> cystatin/serpin.
Reuse existing v1 positive (34), shuffled (34) and random (80) controls; settings and Boltz version must be identical (Boltz-2 2.2.1, v1 BASE_ARGS).

## Sizing (seed 1 only; seeds 2-3 only for pairs passing the STRONG call)
Runtime model: power law fitted to v1 manifest estimates (exponent 1.22), scaled to the measured 22.8 A40-h for 1,059 runs (reproduces 22.1 h). Task overhead factor 27.2/22.8.
- 12,549 unique pairs; 98 already folded in v1 -> 12,451 new runs.
- 256 A40-h of prediction, about 306 GPU-h of task time; about 9.5 h wall clock on 32 concurrent A40 tasks.
- 997 new MSAs (on top of 604 from v1); about 24 h on the public ColabFold server at v1's 1.2-1.7 min/chain.
- Grid design for R1 cut its new MSAs from 2,771 to 83.

## Caveats
- R1 pairs are clustered (64 louse x 32 salmon chains): base-rate CIs must be cluster-robust (bootstrap over chains), not binomial on 2,048.
- F2 is dominated by serine protease x serine-inhibitor combinations (largest single block, ~120 A40-h); it is the natural part to defer or trim (e.g. tier A/B louse proteases only).
- Real protease inhibitors are often genuinely promiscuous within a protease class; in F1/F2 a louse inhibitor hitting many salmon proteases is biology-consistent, unlike in v1, and the matched shuffled controls are what distinguish that from fold-level artefact.
- Runtime model rests on v1 measurements; shorter median F1 pairs (domain constructs) may be cheaper than modelled.
