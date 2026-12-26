# Scope and corrections

## Source coverage

The December 2026 [receipt](audit_results.json) records paths, nine excerpts, selected whole-file hashes, four numerical inputs and a list of DOI matches. The original receipt omits Git revisions. The [follow-up comparison](README.md#replay-the-external-source-comparison) identifies two matching source revisions and records a new digest covering all progression files. The excerpts alone cannot reconstruct the whole-file hashes. The recorded toolchain is Lean 4.34.1. The local build artifact was absent and the comparator configuration disabled Nanoda. These facts describe the historical environment only.

The [original scanner](audit_family159.py) strips text following a line comment delimiter and tests individual lines with regular expressions. In particular its single-log pattern can miss a closing parenthesis before an exponent, as in `(Real.log N) ^ ε`. Multiline expressions, aliases, strings and block comments can change the counts. Zero hits cannot establish absence of a theorem or certify an axiom inventory. The separate challenge file includes a `sorry` stub. No conclusion about the solution module's dependencies follows from that stub.

## Reproduction boundary

The [original manifest](https://github.com/0thernes/openai-family159-forensic-audit/blob/999d7cacdd06f273f1a35ceeb26d5d72b969e52f/CHECKSUMS.sha256) recorded a CRLF hash for the JSON. Converting the tracked LF bytes to CRLF reproduces that digest. The current manifest uses the tracked LF file unchanged. Its integrity depends on obtaining a trusted revision. Matching the two PDF copies establishes byte equality only.

The offline checks make no network requests. A new survey needs independently identified source revisions, a separate output location and a review of the scanner's hard-coded interpretations. A fresh Lean verification would also require the pinned dependencies, builds and inspection of the exact declarations and their axioms.

## Further conditional contracts
The selected-plane, active field, linear real-minor, pivot-bias budget, and graded-partner continuation maintains actual source premises and unresolved interfaces. Finite exact replay verifies the stated arithmetic only, and offline source object metadata is not a substitute for optional pinned upstream source inspection. Positive joint pivot tests, actual sampler uniformity, and full integrated single-log proof remain open in this reconstruction; no new Lean or external acceptance.

The integrated contract map v2 public evidence contains an abstract DAG and archived predecessor fingerprints, not every private proof. The 42-manifest private audit and six-source-object private replay are distinct from portable arithmetic. No source-specific uniformity after arbitrary output conditioning, automatic positive pivot/gain or complete stronger single-log proof is inferred.

The backward exact tensor budget uses matching positive-degree coefficients before multiplying by unbounded predictors and actual source warm recovery hypotheses. The cold phase detector is a specific local witness, not a general niltest converse or automatic warm gain; actual uniform ensemble mixture and nonabelian stepdrop remain integration obligations. Task counts from hosted timeout are progress telemetry, not theorems checked or a proof percentage.

The fresh unconditioned rank proof does not justify arbitrary conditioned/tilted ensembles. Simultaneous graded coefficient intersection avoids nonideal quotient-group assumptions, but uses positive-degree slow scales, early size bounds and fixed-step BCH. Rational freezing requires selected common denominators and target lattice grids; bounded representative count requires controlled fundamental representatives, not period count alone. No completed stronger theorem or new independent Lean claim.
