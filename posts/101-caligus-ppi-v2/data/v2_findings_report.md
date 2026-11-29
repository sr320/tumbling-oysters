# Caligus rogercresseyi x Salmo salar structural interaction screen: round 2

**Status:** complete. 12,451 co-folding runs plus an 856-run seed-replication pass, fully calibrated,
triaged to three named candidates.

---

## 1. What round 2 was for

Round 1 folded 505 sequence-selected pairs and produced 8 STRONG structural calls. It could not
show that the selection had worked: the shortlist passed at 1.58% against 1.25% for random
pairs (one-sided Fisher p = 0.65). The sequence channels had served as a cost filter, not as a
predictor, so the 8 hits rested on their own structural evidence with no demonstrated enrichment
behind them.

Round 2 was designed to fix the denominator rather than to fold more of the same. Three changes:

1. **Fold where the prior is high.** Restrict to the protease / protease-inhibitor axis, where
   round 1's defensible hits had clustered, and enumerate it exhaustively with class matching
   rather than sampling it.
2. **Measure the background properly.** Add a random arm large enough to estimate the base rate,
   drawn as a grid so its alignment cost stays affordable.
3. **Remove round 1's known defects before folding**: the two host-accessibility rules, the
   degraded-catalytic proteases, redundancy within families, and the seed-depth confound.

## 2. Campaign as executed

| arm | definition | pairs | runs | A40-h |
|---|---|---:|---:|---:|
| F1 | louse inhibitor x salmon protease, class-matched | 3,539 | 3,475 | 61.8 |
| F2 | louse protease x salmon inhibitor, class-matched | 5,726 | 5,637 | 120.4 |
| R1 | random grid, 64 louse x 32 salmon | 2,048 | 2,046 | 43.7 |
| R2 | random sample of the ranked 55,735 pairs | 1,000 | 993 | 24.6 |
| C | shuffled controls, louse chain scrambled | 300 | 300 | 5.6 |

Boltz-2 2.2.1 at round 1's production settings, every pair at seed 1, 98 pairs reused from round 1
rather than refolded. 256 A40-hours predicted; 1,217 chain alignments, 997 of them new.
Metric extraction was clean: zero `sasa_failed`, zero `pae_shape_mismatch`, and 17 runs with no
interface at all.

Two design choices were load-bearing and worth reusing. Drawing R1 as a **grid** rather than as
independent random pairs cut its new alignments from 2,771 to 83, because alignments are
per-chain; the cost is that its pairs are clustered, so every interval below bootstraps over
chains rather than over pairs. And preferring round 1's construct for any protein that already had
one kept 98 pairs reusable and the two campaigns directly comparable.

## 3. Calibration

Thresholds were re-derived on the seed-1 layer against **random pairs with alignment depth >= 1,000**
(n = 1,168) as the primary null, with round 1's random and shuffled controls reported alongside.

| metric | AUROC vs depth-matched random | AUROC vs round-1 shuffled | threshold at 5% FPR | sensitivity on 34 positives |
|---|---:|---:|---:|---:|
| pDockQ2 | 0.99 | 0.898 | 0.0275 | 0.912 |
| ipSAE | 0.977 | 0.898 | 0.45 | 0.971 |
| interface pLDDT | 0.969 | 0.987 | 78.85 | 0.706 |
| cross-group ipTM | 0.962 | 0.792 | 0.6629 | 0.824 |
| pDockQ | 0.873 | 0.92 | 0.742 | 0.912 |
| buried surface area | 0.351 | 0.562 | — | — |

Round 1's conclusions replicate on ten times the data. Buried surface area is **anti-predictive**
(AUROC 0.351) and must never be thresholded on. pDockQ saturates and is descriptive only.
Against the shuffled null the PAE-family metrics degrade sharply while interface pLDDT holds at
0.987, so a defensible call still needs one metric from each family. The round-1 rule is
therefore carried forward unchanged: **ipSAE >= 0.7007 AND interface pLDDT >= 78.39**.

A methodological finding worth recording: alignment depth is confounded with arm. Median
min-of-pair depth is 8,147 in F1 and 8,192 in F2 but 1,813 in R1, because F1 and F2 draw on
annotated families while R1 samples a secretome that is 3,806/4,566 unannotated. Comparing arms
without accounting for this would understate the background and inflate the enrichment, which is
why the depth-matched subset is the null rather than the raw random arm. The same logic retires
the shuffled controls as a primary null: scrambling a chain destroys its alignment as well as its
sequence, so a shuffled pair is rejected partly for having no evolutionary signal.

## 4. Result

| arm | pairs | hits | rate | 95% CI (clustered on louse chains) |
|---|---:|---:|---:|---|
| F1 louse inhibitor x salmon protease | 3,491 | 177 | **5.07%** | 2.3 – 8.424 |
| F2 louse protease x salmon inhibitor | 5,683 | 33 | 0.581% | 0.33 – 0.877 |
| R2 random from the ranked 55,735 | 937 | 2 | 0.213% | 0.0 – 0.542 |
| R1 random grid (background) | 2,040 | 1 | **0.049%** | 0.0 – 0.147 |
| C shuffled controls | 300 | 1 | 0.33% | — |

**F1 runs 103-fold over background with non-overlapping intervals.** This is the enrichment round 1
could not demonstrate, and it validates the design rather than any particular pair.

F2 is genuinely elevated too — 12-fold, intervals also clear of R1 — but an order of magnitude
below F1. Host protease inhibitors do dock louse proteases above chance, consistent with host
defence against louse digestive enzymes, and the asymmetry between the two directions is itself
informative.

### The hits are not a promiscuity artefact

Round 1's top ranks were distorted by a single 59-aa chain taking 10 of the top 96 slots. Here the
177 F1 hits come from **17 distinct louse chains against 52 salmon partners**, and the pairings
respect inhibitor class:

| inhibitor family | hits | folded | pass rate |
|---|---:|---:|---:|
| Kunitz | 96 | 1,265 | 7.6% |
| Cystatin | 42 | 62 | 67.7% |
| Kazal | 24 | 381 | 6.3% |
| TIMP | 11 | 44 | 25.0% |
| Serpin | 3 | 1,355 | 0.2% |
| WAP | 1 | 336 | 0.3% |
| TIL | 0 | 48 | 0.0% |

Cystatins hit cathepsins, TIMP hits metalloproteases, Kunitz and Kazal hit serine proteases. That
the method recovers textbook inhibitor-protease specificity unprompted is the strongest internal
check available without experiments.

**Serpins score at background, and this is a method limitation, not biology.** Serpins inhibit by a
suicide-substrate mechanism requiring reactive-centre-loop insertion and a large conformational
change that co-folding cannot represent. Their 0.2% rate across 1,355 folded pairs says nothing
about whether louse serpins are effectors. The screen is blind to an entire mechanistic class.

### Seed replication

856 further runs gave seeds 2 and 3 to all 214 hits and to 214 arm-matched non-hits.

- **172 of 214 hits (80.4%) pass at all three seeds**, 22 at two, 20 at one.
- **212 of 214 non-hits pass at none**; max-over-seeds promotes only 2 (0.93%).

So the hits are reproducible and the seed-aggregation inflation that compromised round 1 is real
but small — about one percentage point, material against round 1's 1.58% but not against 5.07%.
The primary call remains seed-1 only; seeds 2-3 serve as a stability filter.

## 5. From 177 hits to three candidates

Structural score, seed stability and expression turn out to be close to orthogonal, and applying
all three in sequence is what reduces the list.

| band | protein | family | hits | stable at 3 seeds | best ipSAE | tier | secretion | feeding-stage TPM |
|---|---|---|---:|---:|---:|---|---:|---:|
| **lead** | Crog2_031639 | Kunitz | 32 | 94% | 0.92 | B | 0.63 | 11 |
| **lead** | Crog2_022439 | Kunitz | 21 | 90% | 0.94 | B | 0.63 | 16 |
| expressed, weak secretion | Crog2_033262 | Kunitz | 15 | 73% | 0.87 | C | 0.23 | **1,045** |
| stable, not expressed | Crog2_030737 (Kazal), Crog2_013921 (TIMP), 2 cystatin lineages | | 46 | 90–100% | 0.91–0.94 | A | 0.70–0.83 | ~0 |
| supported, unstable | Crog2_017961 (Kunitz), Crog2_015327 (WAP) | | 4 | **0%** | 0.74–0.76 | A | 0.70–0.83 | 775 / 12 |

Three findings fall out of this table, and the negative ones matter as much as the positive.

**Round 1's flagship does not survive.** Crog2_030737, the Kazal inhibitor that ranked first on
sequence evidence and third on structure in round 1, has zero TPM at every life stage except 6.06
in the mixed sample. Its interfaces are excellent and 90% seed-stable. The louse may simply not
make it in any quantity at the stages that matter.

**The cystatins are fewer findings than they look and none is expressed.** Six chains produced 42
hits at the highest ipSAE values in the whole campaign (0.94–0.95 against salmon cathepsins), but
pairwise identity resolves them into three lineages, not six, and all have ~0 TPM. They are also
the most conserved pairing in the set: a cystatin docking a papain-fold cathepsin is predictable
from fold alone and is weak evidence of a host-parasite relationship specifically.

**The best-secreted protein has the least stable interfaces.** Crog2_017961 is tier A at 0.83
secretion confidence with 775 TPM at the feeding stages — on paper the ideal effector — and not one
of its three hits survives all three seeds. Seed replication earned its cost on this one protein.

What remains is three Kunitz domains, each strong on a different axis:

- **Crog2_031639** and **Crog2_022439** — the leads. Tier B secretion at 0.63 confidence, modest but
  real feeding-stage expression, 32 and 21 hits at 94% and 90% seed stability, ipSAE up to 0.94.
  Both bind salmon trypsin-like proteases and complement components.
- **Crog2_033262** — the most striking expression profile in the dataset: 1,045 TPM at the feeding
  stages, 1,184 at peak, detectable at every life stage including copepodid. 15 hits at 73%
  stability against salmon proteases, factor IXa and complement. Its weakness is secretion evidence
  alone, at tier C and 0.23. For this protein the open question is whether it reaches the host, not
  whether it would bind once there.

A fourth observation spans all of them: **none of the 17 hit chains has a Hamilton 2018
L. salmonis E/S ortholog**, and only two have any reciprocal best hit at all. The structural screen
reached candidates that orthology transfer could never have proposed, which is an argument for the
structure-first design and a caution about secretome inventories built on transfer from
L. salmonis.

## 6. What this does and does not establish

**Established.** Co-folding over a class-matched inhibitor-protease space recovers a signal ~103x
above a properly measured background, the signal is distributed across many chains and respects
known biochemical specificity, and the individual calls are seed-stable. The calibration is
defensible: thresholds derived against a depth-matched null, reported against three further nulls,
with the metric pathologies of round 1 confirmed at scale.

**Not established.** That any specific pair forms in vivo. Every candidate rests on a predicted
structure plus transcript abundance plus a signal-peptide prediction; none has been observed in
louse secretions or tested for binding. The screen is blind to serpins by mechanism, and the
secretome it searched is signal-peptide-gated, so non-classically secreted effectors were excluded
by construction before any folding began.

## 7. Suggested way forward

**1. Recombinant expression and a protease-inhibition assay on the two leads.** The cheapest
decisive experiment. Express Crog2_031639 and Crog2_022439 — both small Kunitz domains, 77 and 122
residues, straightforward to synthesise — and assay against salmon trypsin. A measured Ki either
confirms the prediction or ends it. This is the step the computation exists to justify, and it does
not depend on resolving anything else.

**2. An E/S mass-spec proteome.** Previously recommended on general grounds; now it has a specific
job. It would resolve the secretion question for Crog2_033262, the single candidate whose only
weakness is whether it leaves the louse, and would simultaneously replace 4,566 predicted secreted
proteins with a few hundred observed ones. It also tests the broader concern this round raised:
that structural score and expression are nearly orthogonal, so a structure-ranked list may be
promoting proteins the louse does not secrete.

**3. Stage-resolved confirmation of Crog2_033262.** Cheaper than mass spec and nearly as
informative for this one protein: qPCR or RNA-seq on attached feeding stages, plus antibody
detection if the recombinant protein from step 1 is in hand.

**4. Do not run a round 3 of the same kind.** The protease axis has now been enumerated
exhaustively; folding more pairs of this type will not add information. If another computational
round is wanted, the two openings are a different mechanism class — the chitin-binding and
labial-gland-like families, which have the strongest functional precedent and the weakest coverage
here — or a rescan of the full 39,721-protein working proteome for non-classically secreted
effectors, which would address a gap that no amount of folding within the current secretome can
reach.

---

### Artifacts

| file | contents |
|---|---|
| [v2_structural_result.png](v2_structural_result.png) | per-arm pass rates with clustered intervals; per-family breakdown |
| [v2_candidate_shortlist.tsv](v2_candidate_shortlist.tsv) | the 17 hit chains banded across all four evidence axes |
| [v2_structural_hits.tsv](v2_structural_hits.tsv) | all 214 passing pairs, annotated, ranked by ipSAE |
| [v2_arm_rates.tsv](v2_arm_rates.tsv) | per-arm rates and bootstrap intervals |
| [v2_structural_calibration.tsv](v2_structural_calibration.tsv) | thresholds, AUROCs and FPRs against five nulls |
| [v2_msa_depth.tsv](v2_msa_depth.tsv) | per-chain alignment depth |
| [v2_replication_set.tsv](v2_replication_set.tsv) | the 428 pairs given seeds 2-3 |
| [v2_candidate_pairs.tsv](v2_candidate_pairs.tsv) | the full designed pair set with arm membership |

Models and metrics: `/Volumes/ugreen-2TB/scratch/caligus_cofold_v2_results` (39 GB) and on klone at
`/gscratch/srlab/sr320/caligus-ppi/caligus_salmon_cofold_v2`.
