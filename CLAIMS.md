# Claim register

All line references refer to the nine excerpts in [audit_results.json](audit_results.json). The frozen values came from an external scan. The [offline verifier](verify_frozen.py) checks the saved record and the local package.

| ID | Evidence | Boundary |
|---|---|---|
| C6.1 | Across 4,774 progression files the scanner reported zero matches for its placeholder and axiom patterns, 53 double-log lines and zero matches for its single-log pattern. | These are text counts. The comparator challenge outside the scanned tree contains a placeholder at line 32. |
| C6.2 | The quantitative expressions in the summary and the named Lean declarations differ. | The selected comparator target is the reciprocal-sum statement. No independent Lean build was run here. |
| C6.3 | The patch and invariant excerpts illustrate a path involving $\exp(U)\le N$. For $U>0$ and $N>1$ this gives $\log U\le\log\log N$. | This explains one scale in the derivation. It does not prove that every possible argument requires this scale. |
| C6.4 | For $n\in\{25,27,29,31\}$ the four recorded numbers differ from $n\cos(\pi/n)/(1+\cos(\pi/n))$ by less than $5\times10^{-11}$ in double precision. | The verifier recomputes the differences. The historical scanner used a looser $10^{-9}$ pass threshold. |
| C6.5 | The receipt lists 18 distinct paths for `10.46298/cm.12763` and no matches for its legacy patterns. | The file contents and DOI registry were outside the offline check. |

The package makes no independent claim to solve Erdős #3 or #142.

## Source-complete companion and evidence-status correction

| ID | Evidence | Boundary |
|---|---|---|
| C7.1 | The v3 ZIP contains the 4,775-module exact lexical import closure of Main, Conclusions and the separate comparator challenge, plus all 30 manuscript files. Its 4,810 upstream Git blobs, internal manifest and deterministic archive bytes were verified. | Source identity and lexical closure are not a kernel certificate. The comparator placeholder remains deliberately unchanged. |
| C7.2 | The named upstream Lean density statement has a double-logarithmic rate; the paper states a stronger quasipolynomial rate. | Source fidelity does not prove their equivalence. The independent local build was incomplete due to a filesystem write failure in a Mathlib dependency; shortened-path retry launched and incomplete; hosted Conclusions run 51879793597 was in progress at the errata checkpoint. |
| C7.3 | The historical DOI 10.5281/zenodo.25644987 is linked to reconstruction-v0.3.0, initially with inherited version 1.0.0 and 4,774-file title; corrected live Zenodo metadata to 0.3.0 and source-complete title without changing the archived file. | See ERRATA.md. All 71 v0.3.0 archived Git blobs match the pinned public commit; the resolved Software Heritage nested directory is exactly its Git tree. The corrected next-release metadata is 0.4.0; no new DOI or SWHID is asserted. |
| C7.4 | Primary target is Erdős #3; #142 is a research cross-reference. | Neither this source archive nor the audit independently solves #3 or #142. |

See [ERRATA.md](ERRATA.md) for the dated source, build-status and attribution
crosswalk. Original research and formalization are by OpenAI.


## Development evidence: quantitative contract coverage

| ID | Evidence | Boundary |
|---|---|---|
| C8.1 | Explicit single-log target, threshold equivalence, fixed-horizon triangular resource adapter and source contract ordering. | Proposed Lean statement definitions are unelaborated; no complete new stronger theorem. |
| C8.2 | Elementary common-width Bohr regularity constant 12, exact reviewed proof; rational quotient separation and controlled pivots under stated structural assumptions. | The latter uses standard Lie/BCH/dexp and rational lattice facts, not an integrated nonabelian proof; empty annihilator only for full row rank. |
| C8.3 | Explicit Fourier approximation and rank-removal estimates; scalar anisotropic step-drop application proved directly. | General nilpotent step-drop and jointly uniform normalized chart/physical comparison are distinct remaining inputs. |
| C8.4 | Reviewed actual source-specific foundational, active/extraction and outer reconstruction paths, plus manifest-bound exact finite controls. | Conditional coverage of source contracts, not proof of every prerequisite or independently kernel-verified stronger theorem; no new #142 or 4c result. |

See the [development evidence](reconstruction/stronger-contract-development/README.md). Original source and external established inputs are credited there.

C8.5: [Reviewed square uniformity](reconstruction/general-stepdrop-square-development/README.md) improves the conditional general nonabelian C1 structural and fixed-resource interfaces, relying on the listed external and lower-level hypotheses. It does not establish the joint integrated quantitative theorem or new Lean. Exact arithmetic 3128 controls are supporting checks only.

C8.6 development: independent scoped joint-coarea and conditional generator arguments, exact source pins and finite controls. Index cancellation in aggregate L1 does not remove masks or controlled-pivot hypotheses; comparison requires common conditional reference generators. This narrows C4/C5/C6 proof interfaces without independently discharging every joined source premise or proving the complete density theorem. No new Lean or release.

C8.7 development: late absolute-error and warm chart normalization/count plus warm detector/weighted approximation interfaces are independently reviewed in the scoped source development. No-site Haar comparison is used only for nonnegative error domination; arbitrary inserted site functions are not equidistributed. Warm q≤j restriction and bounded ordinary inverse input are essential. Conditional reference law, chart/rank and external LSS hypotheses remain. Markov menu filtering preserves the original ensemble and score domain. No new global density bound, Lean or release claim.

C8.8 development: five independently reviewed scoped contracts. Selected-plane/flag/forward requires actual independent pure-free coefficient law and source conditional reference inputs; active exact field/marking requires matched graded source symbols and strong projections; the linear real-minor estimate assumes independent columns before rank selection; joint partner assembly is conditional on positive actual pivot tests and step-drop. Pivot bias requires actual full-depth witness cancellation and fixed-menu original-ensemble tests; no new sampler theorem. Exact finite checks do not prove these remaining premises or the complete stronger theorem. No new Lean or global density bound.

C8.9 development: [witness/modular/jet contract packet](reconstruction/witness-modular-jet-contract-development/README.md) derives four scoped mathematical interfaces under explicit actual source normalization, modular/reference law and variable-first independent principal block hypotheses. The composed C1-C8 outer implication remains conditional on integrated earlier actual sampler, pivot, gain, extraction and structural contracts. No new Lean, external verification or stronger density theorem; 110,320 arithmetic controls are not proof of the joined hypotheses.

C8.10 development: [backward tensor/cold-detector packet](reconstruction/backward-tensor-cold-detector-development/README.md), conditional on actual normalized leading lifts, sharp recovery, constrained ensemble/cube-mixture and bounded ambient inverse/stepdrop. The earlier source-exact hosted four-hour build reached last reported 11,776/11,808 tasks and exited 124; independent axiom/fresh checking was not reached. No theorem failure, completed stronger-rate proof or new Lean theorem is inferred.

C8.11 development: [fresh rank and rational freeze](reconstruction/fresh-rank-rational-freeze-development/README.md) includes four independent source-conditional analytical components. Fresh rank requires retained absolute-rule, globalization and scalar-transfer hypotheses. Corrected unmarked partner degree is at most current r; joint projection injectivity, not original coordinate alone. Joint symbol intersection uses positive-degree strict separation and controlled-size graded subalgebras only. Rational freeze proves denominator-only conjugation into target lattice and distinct ordered left/right periods, not self-normality of arbitrary rational conjugation. No full stronger-rate theorem or independent Lean.

C8.12 development: [positive conductor-depth marginal](reconstruction/conductor-depth-positive-marginal-development/README.md) gives exact positive conditional output marginals, additive score loss at most s0/2 and the stated source charge-sensitive late CRT budget, with unchanged rank and discounted target. Earlier actual model comparison, source rank/charge assumptions and integrated stronger theorem remain distinct; no new Lean or complete stronger-rate theorem.

C8.13 development: [adaptive atom-prime support](reconstruction/adaptive-atom-prime-support-development/README.md) proves exact actual conditional polynomial output marginals on the LCM of flattened source atom moduli, same positive score and source slot count under existing uniform residual/good-path and model-comparison hypotheses. No unconditioned factorization, universal saturation or strict cost reduction, removal of earlier Q, integrated stronger theorem or new Lean.

C8.14 development: [modular tag-depth envelope](reconstruction/modular-tag-depth-envelope-development/README.md) proves the sharp abstract depth-only frontier, stronger sufficient local Fourier exponent and separate prefactor penalties, then preserves the actual positive conditional lower-conductor marginal and same-z averaging. No actual Fourier sharpness, new global rank law, integrated stronger theorem or Lean claim.

C8.15 development: [filtration-sensitive normal cover](reconstruction/filtration-normal-cover-development/README.md) provides the simultaneous graded normalized lattice and common polynomial residue period under declared rational logarithmic denominators; the matrix UT model is exactly optimal for its universal entry-denominator translation class. No actual source chart identification, new sampler law, stronger theorem, density exponent or Lean.
