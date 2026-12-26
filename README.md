# Family 159 · Comparing the paper summary with the Lean statements

**Alexander Stephen Donahue** · [ORCID](https://orcid.org/0009-0006-8168-9648) · [Citation](CITATION.cff) · [License](LICENSE)

This repository preserves a December 2026 static audit of [OpenAI's mathematical results](https://github.com/openai/math) and two companion checks. The [frozen receipt](audit_results.json) records excerpts from a local mirror. It provides no Git revision for that mirror. The conclusions below concern those excerpts.

## Reconstruction companion (26 December 2026 UTC)

The [versioned reconstruction companion](reconstruction/2026-12-26-v1/README.md) adds an original manuscript map, exact pinned source/dependency locators, outer-rate reconstruction, portable source replays, and a minimal Lean replay plan. It preserves the frozen historical receipt and does not claim a completed upstream Lean build or official comparator replay.

The [v2 recurrence companion](reconstruction/2026-12-26-v2/README.md) adds a scoped sharp independent-linear reset obstruction, matching power-scale construction, conditional iteration-potential analysis, a three-page proof appendix, and an independently replayed finite audit with tightened maximum assertions. It does not refute the manuscript or establish a stronger unconditional density theorem.

The [v3 source-complete upstream projection](reconstruction/2026-12-26-v3-source-complete/README.md) supplies all 4,775 exact public Lean closure modules and all 30 manuscript objects in a reproducible 16.4 MB ZIP, with original OpenAI attribution and Apache-2.0 licenses. It includes a portable manual-dispatch Conclusions replay workflow, not an assertion of a completed replay or a stronger theorem.

The [v0.4.0 metadata and evidence-status errata](ERRATA.md) distinguish the archived Zenodo v0.3.0 DOI, its now-corrected historical metadata, and the next-release citation, and record the current source-complete versus incomplete kernel-replay evidence. MSC2020: 11B25, 11B30, 03B35.

## What Family 159 selects

For fixed $k\ge3$, write $r_k(N)$ for the largest size of a subset of $\{1,\dots,N\}$ containing no $k$-term arithmetic progression of positive common difference. The receipt distinguishes three statements.

| Source in the receipt | Statement |
|---|---|
| `CONTENTS.md` lines 3793–3806 and `overview.tex` line 405 | The paper summary gives $r_k(N)\le C_k N\exp(-c_k(\log N)^{\varepsilon_k})$. |
| `Model.lean` lines 31–38 and `Conclusions.lean` lines 26–39 | The named quantitative declaration uses $r_k(N)\le C N\exp(-c(\log\log N)^{1+\eta})$ with positive constants for each $k$. |
| `lean/docs/159.md` line 11 and the comparator configuration | The selected statement concerns sets with divergent reciprocal sum. It explicitly excludes the paper's quantitative estimate. |

The quantitative rates differ. For positive fixed exponents, $(\log\log N)^{1+\eta}/(\log N)^{\varepsilon_k}\to0$. The second bound still implies the reciprocal-sum consequence. For any $B>1$, eventually $c(\log\log N)^\eta\ge B$, so $r_k(2^m)/2^m=O(m^{-B})$. An infinite progression-free set contributes at most twice this ratio on each block $(2^{m-1},2^m]$. Summation gives a finite reciprocal sum.

This comparison leaves the paper's proof and the asymptotic formula in Erdős #142 unevaluated. The comparator's explicit scope explains why its selected theorem alone cannot certify either quantitative rate. See the [claims](CLAIMS.md) and [limitations](LIMITATIONS.md).

## Verify the frozen package

From a Git checkout with Python 3.11 or newer, run these commands offline.

```sh
python -B -O verify_frozen.py
python -B -m unittest -v test_verify_frozen
```

The verifier checks all tracked files except the manifest against [CHECKSUMS.sha256](CHECKSUMS.sha256), pins the historical JSON bytes, checks nine snippet ranges, recomputes four cycle values and checks the recorded DOI hit list. It compares the two PDF copies and the archived TeX with the source after normalizing CRLF line endings. It does not compile TeX or Lean.

## Replay the external source comparison

A follow-up checked [openai/math at 3344da5](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Combinatorics/Progressions) and the [witness file at 4b45e52](https://github.com/0thernes/zero-error-torus-frontier/blob/4b45e52d9c60cf30a43bb4f3d1a542acb256e8cc/data/witnesses.json). These revisions reproduce the selected observations. They do not identify the exact historical checkout of every input.

Use local source checkouts of those two revisions. Run the [read-only comparison](replay_sources.py) from this repository with Python 3.12 or newer.

~~~sh
python -I -B replay_sources.py --family ../math --torus ../zero-error-torus-frontier
~~~

The comparison checks the nine excerpts and the complete files they came from, the Lean toolchain string, comparator settings, four cycle inputs and pattern counts for 4,774 progression files. It checks the SHA-256 of the complete list of relative Lean paths and their normalized content digests. CRLF and LF checkouts are both supported. The archived scanner's line patterns are retained for comparability. The [limitations](LIMITATIONS.md) explain why they cannot certify a Lean proof. The command runs no external source code, writes no report and leaves the original JSON untouched.

## Historical material

The [report](OPENAI_FAMILY159_AUDIT.md), [paper](paper/main.pdf), [TeX](paper/main.tex), [submission bundle](dist/arxiv_submission.tar.gz), [original scanner](audit_family159.py) and [receipt](audit_results.json) preserve the [original release tree](https://github.com/0thernes/openai-family159-forensic-audit/tree/999d7cacdd06f273f1a35ceeb26d5d72b969e52f). Read claims about exclusivity or a unique root cause subject to the [documented limitations](LIMITATIONS.md). The scanner requires three external working directories and overwrites the receipt when run directly.


## Stronger manuscript quantitative contract development

The [development addendum](reconstruction/stronger-contract-development/README.md) gives the separate single-log target, independent Bohr regularity constant 12, explicit rational-quotient metric estimates, Fourier rank-removal bookkeeping and direct scalar step-drop under the stated hypotheses, plus a reviewed source-to-contract map. It contains 27 original packet manifest records and reproducible finite arithmetic controls, not a new complete density proof or independent Lean verification of the stronger manuscript rate. The named upstream quantitative density theorem and reciprocal-sum comparator retain their distinct statements. General nonabelian structural uniformity and joint quantitative instantiation remain proof premises. The original released companions and metadata remain unchanged.

Run `python -B reconstruction/stronger-contract-development/verify.py` for the development evidence checks.

A separate [reviewed square/step-drop uniformity development](reconstruction/general-stepdrop-square-development/README.md) strengthens the conditional general structural setup with actual square lattices, quotient metric, character and fixed-degree resource estimates. This narrows the general uniformity gap but is not a completed independent C1-C8 integration.

## Joint-coarea and conditional generator development

The [reviewed continuation](reconstruction/joint-coarea-conditional-generator-development/README.md) supplies exact aggregate coarea/image-index cancellation, shared conditional generator comparison, individual cover and parameter-order arguments in actual source chart interfaces. They are conditional on the described pivot, mask, reference-law and source rank hypotheses; they do not show independence of arbitrary actual tilted laws or close the integrated stronger manuscript single-log theorem. Distinct upstream named double-log statement and selected reciprocal-sum comparator remain unchanged. No new Lean or external acceptance.

### Late ambient transfer and warm detector continuation

The same [reviewed development index](reconstruction/joint-coarea-conditional-generator-development/README.md#reviewed-late-ambient-transfer-and-warm-detector-continuation) now records restricted Fourier factoring, nonnegative absolute error transfer with no arbitrary site-insertion assertion, warm chart normalization/support counts, bounded-grid isolation in the valid degree range, weighted-CS/dual inverse and original-ensemble fixed-menu approximation. These interfaces require the stated source rank and conditional chart hypotheses and external ordinary bounded inverse/converse; exact signed score restoration, backward rankcut recovery, absolute gain and full single-log theorem assembly remain separate. An exact finite comparison is not a fresh Lean replay or a new density theorem.

## Selected-plane, active marking, kernel-minor and joint-partner development
The [five independently reviewed additions](reconstruction/selected-active-kernel-joint-development/README.md) supply exact selected-plane probability/flag and forward/extraction estimates, active field and restoration maps, a linear independent-column real-minor cutoff, the fixed-menu pivot-bias and witness-cancellation budget, and the conditional algebraic join of actual graded pivot partners. They do not independently establish the source coefficient law, actual joint pivot positivity/sampler, integer cokernel, or integrated stronger single-log theorem. Portable arithmetic and optional exact source-object verification are distinct from Lean. No change to the named upstream theorem, comparator, frozen release or DOI.

## Witness, modular-cap, higher-jet and integrated contract development
The [reviewed continuation](reconstruction/witness-modular-jet-contract-development/README.md) supplies source-specific witness-depth cancellation, complementary modular cap and q=0 spare smoothing, independent principal product jet Fourier estimates, and rectangular pivot small-ball/C1 perturbation arguments. It also gives the reviewed conditional C1-C8 contract map. Integrated actual source laws, positive pivot/absolute gain and full stronger single-log theorem remain open in this reconstruction. The portable replay checks 110,320 finite controls and archived metadata, not the 42 private predecessor manifests; optional exact source object reads do not run Lean. No new global theorem, release or DOI.

## Backward tensor and cold-detector development
The [reviewed development packet](reconstruction/backward-tensor-cold-detector-development/README.md) establishes conditional highest-tuple coefficient invariance, exact rational separation and warm budget restoration, and a source-specific cold polynomial-phase witness. Its 23,229 portable finite controls and separate pinned-source replay do not prove actual uniform source laws, stepdrop or a stronger single-log theorem. The historical source-exact hosted timeout and in-progress follow-up are documented separately; neither is represented as a completed fresh Lean proof.

## Fresh unconditioned rank, corrected unmarked globalization, and rational freezing

The [four independently reviewed developments](reconstruction/fresh-rank-rational-freeze-development/README.md) supply unconditioned sampler geometry, corrected ordinary unmarked globalization and joint partner grade bookkeeping, simultaneous positive-degree graded symbol intersection, and explicit denominator-only rational conjugation/normal cover plus left/right residue periods. Unmarked Section 2 partner can have current grade r, not presumed lower; additive corrigendum retained separately from historical source note. These narrow selected precursor contracts but actual ordinary nonabelian stepdrop, external inverse/detection, constrained sampler and integrated stronger manuscript theorem remain open in this reconstruction. Exact 34,750 portable finite checks and optional read-only pinned source fingerprints; no new Lean, release, DOI or change to original source replay workflow/status.

## Positive conductor-depth marginal development

The [independently reviewed marginal refinement](reconstruction/conductor-depth-positive-marginal-development/README.md) uses genuine positive lower-conductor marginals after the actual source model comparison and its existing positive score. The late CRT modulus is bounded through charge, cap and score budgets rather than directly through largest tested depths. This is only a source-conditioned local improvement; the earlier model comparison still uses Q under its source hypotheses. No universal cost reduction, new Lean, integrated stronger density theorem, DOI or release.

## Adaptive atom-prime support development

The [independently reviewed adaptive support refinement](reconstruction/adaptive-atom-prime-support-development/README.md) restricts the actual source model comparison to the LCM of used atom-component moduli, using the pre-existing uniform residual and good-path family. It preserves same shared inactive conditioning, original score and rank, and combines with positive conductor-depth marginals. Earlier Q testing and source comparison hypotheses remain necessary; no universal cost saving, integrated stronger theorem, new rate, Lean, DOI or release.

## Modular tag-depth envelope development

The [independently reviewed modular tag-depth envelope](reconstruction/modular-tag-depth-envelope-development/README.md) optimizes the actual source tag-depth Fourier implication and improves a sufficient dedicated modular-exception block count and retained-conductor budget under the same source rank and CRT law. The earlier model comparison and complete stronger density theorem remain distinct; no new Lean or release.

## Filtration-sensitive rational normal cover development

The [independently reviewed filtration-sensitive normal cover](reconstruction/filtration-normal-cover-development/README.md) strengthens denominator-only rational freezing to simultaneous invariance, a graded index bound and common two-sided period; the universal matrix-entry UT subgroup and period are sharp. Source-local lattice arithmetic only, not the joined sampler, full stronger theorem or new Lean.
