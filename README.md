# Family 159 · Comparing the paper summary with the Lean statements

**Alexander Stephen Donahue** · [ORCID](https://orcid.org/0009-0006-8168-9648) · [Citation](CITATION.cff) · [License](LICENSE)

This repository preserves a December 2026 static audit of [OpenAI's mathematical results](https://github.com/openai/math) and two companion checks. The [frozen receipt](audit_results.json) records excerpts from a local mirror. It provides no Git revision for that mirror. The conclusions below concern those excerpts.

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

## Historical material

The [report](OPENAI_FAMILY159_AUDIT.md), [paper](paper/main.pdf), [TeX](paper/main.tex), [submission bundle](dist/arxiv_submission.tar.gz), [original scanner](audit_family159.py) and [receipt](audit_results.json) preserve the [original release tree](https://github.com/0thernes/openai-family159-forensic-audit/tree/999d7cacdd06f273f1a35ceeb26d5d72b969e52f). Read claims about exclusivity or a unique root cause subject to the limitations below. The scanner requires three external working directories and overwrites the receipt when run directly.
