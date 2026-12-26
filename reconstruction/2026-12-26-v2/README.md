# Family 159 recurrence companion, v2 (26 December 2026 UTC)

An additive scoped appendix to [v1](../2026-12-26-v1/README.md), preserving the prior source-map and frozen forensic-audit history. It is not a revision of the upstream proof or a new unconditional theorem concerning all progression-free sets.

## Findings

- **Generic ordinary-reset obstruction:** for every prime M≥17, a fixed-resource rank-one linear scored patch on N=M² has maximum strictly elevated arithmetic-progression length exactly M. This disproves a uniform additive log-length loss estimate for arbitrary bounded scored input; the source's actual power-scale guarantee is not contradicted.
- **Matching order for independent linear patches:** a simultaneous-Dirichlet construction yields elevated length of order N^(1/(d+1)) under fixed dimension, Lipschitz and positive score parameters. A CRT product construction exhibits the matching worst-case order, within this independent degree-one class only.
- **Conditional log-log potential:** an outer recurrence with the stated resource and drop exponents can pay losses at potential p^(1+μ−ν) log(2+p), if the actual revised source-existence and terminal interfaces are established. The existing named formal density theorem uses a different fixed exponent; the conditional refinement is not a certified new quantitative bound or a bridge to the manuscript's single-log rate.
- The manuscript assumes AP-free input and retains triangular polynomial cells. The rank-one counterexample does neither. Hence it does not refute the manuscript, establish an AP-free counterexample, settle exact Erdős #142 constants, or replace the existing reciprocal-summability theorem.

## Artifacts and evidence

- [Analytic appendix (PDF)](Reset-Power-Appendix.pdf) and [LaTeX](Reset-Power-Appendix.tex), [PDF quality checks](PDF-QA.json).
- [Original source notes](SOURCE-NOTES.md), [original finite-result receipt](ORIGINAL-RESULT.json), [strengthened replay receipt](REPLAY-RESULT.json), [portable verifier](verify.py).
- [Four limited integer Lean arithmetic primitives](ResetPrimitives.lean), [preserved local replay log](lean-replay.log). No new Lean compilation or fresh full upstream replay was performed for this appendix.
- [Source and portability provenance](SOURCE_PROVENANCE.json) binds the five original packet members to the archived private seal 22487b819b9b91a9c5149b1290f1b3ce689093277fb390b1184ce985dde8ccd9; public text normalization and strengthened verifier are explicit.
- Independently reproduced 12 exact source SHA-256 pins and recomputed all 12 Git blob SHA-1 hashes; 5,839,855 proper finite progression counts across M=17,19,23,31 with each exact maximum M and an explicit length-M witness. Every elevated nonmultiple step is strictly shorter than M, and every elevated multiple step has length at most M. Three CRT product means, 120 exact rational Dirichlet controls and 168 triangular recurrence controls reproduce the original receipt. The rank-d controls are numerical product tests, not exhaustive enumeration of rank-d progressions.
- The independent elementary #3 bridge is separately available at [exact commit 5f501ff](https://github.com/0thernes/erdos-3-reciprocal-sums/tree/5f501ff6617bc4317d2870ebed52b79dec5cc902).

## Reproduce

Run this directory's offline manifest verification with Python 3.9+.

~~~sh
python -B -O verify_appendix.py
~~~

For the strengthened exact finite replay, use a local Git checkout of [openai/math](https://github.com/openai/math) containing commit 3344da59991ed94f9ba711217b29c1d760badfa6. Source extraction uses immutable Git objects and does not execute upstream scripts, mutate source or require network access. Use a new output directory; the verifier refuses optimized-mode Python because its original exact assertion checks must remain active.

~~~sh
python -B verify.py --upstream /path/to/math --output ../recurrence-replayed
~~~

The new REPLAY-RESULT.json should match the published strengthened receipt. The original finite-result fields are checked for semantic equality before writing the additional verification controls.

Upstream source license: [Apache License 2.0](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/LICENSE). The appendix contains original research commentary and code, source-object metadata, and scoped finite proof receipts; it does not copy the upstream manuscript or claim authorship over the original Family 159 work. Original companion materials are Apache-2.0 under the repository LICENSE. No complete upstream kernel/comparator verification or stronger all-N density theorem is claimed.