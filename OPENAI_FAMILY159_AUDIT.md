# Forensic Audit of OpenAI Family 159 (`openai-math-verify`) & Hygiene Verification (Dossier Points 30, 45, 46)

- **Author:** Alexander Stephen Donahue (`0009-0006-8168-9648`, Independent Researcher, Spokane, WA, USA)
- **Date:** 14 December 2026
- **Reproducible Audit Script:** [`audit_family159.py`](audit_family159.py) → [`audit_results.json`](audit_results.json)

---

## 1. Dossier Point 30 — OpenAI Family 159 PDF/Metadata vs. Lean 4 Audit

### Executive Verdict
Across all **4,774** `.lean` files in `OAI/Combinatorics/Progressions/` (Lean `v4.34.1`), a full static scan finds **`0` `sorry`/`admit` tokens** and **`0` custom `axiom` declarations**. However, there is a **sharp, line-numbered quantitative discrepancy** between the repository's catalog/manuscript claim and the actual quantitative density theorem stated and proved in Lean 4:

| Artifact | Quantitative Statement on $r_k(N)$ | Functional Regime |
|---|---|---|
| `CONTENTS.md:L3793–3806` (`1b9865b0...`) & `overview.tex:L405` (`1edd3bdf...`) | $r_k(N) \le C_k N \exp\bigl(-c_k (\log N)^{\varepsilon_k}\bigr)$ | **Single-log quasipolynomial** |
| `OAI/Combinatorics/Progressions/Model.lean:L31–38` (`9296d83a...`) | $r_k(N) \le C N \exp\bigl(-c (\log \log N)^{1+\eta}\bigr)$ | **Double-log super-polylogarithmic** (`53` double-log hits, `0` single-log hits) |
| `lean/docs/159.md:L11` (`38cdfb70...`) & `ComparatorChallenges/ErdosReciprocal.json` | `ReciprocalProgressionTheorem` only (`enable_nanoda = false`) | **Qualitative Erdős #3 consequence only** |

### Exact Root Cause in the Lean Proof
1. **`OAI/Combinatorics/Progressions/Estimates/UniformRelativePatchSource.lean:L450–472` (`ad820c9f...`):**
   - Sets $U := (2 + P_j)^E$ with $\log U \le D \, p^{1/4} \log(2 + p)$ (`L461`).
   - Imposes the density-increment potential invariant $p^{\mathrm{potentialExponent}(K)} + \log 2 \le \log(\log N)$ (`L466–468`), passing to length $N$ via $\exp(U) \le N$ (`L469`). Because $\exp(U) \le N \iff U \le \log N \iff \log U \le \log\log N$, the step budget consumes one extra exponential relative to a polynomial-loss quasipolynomial iteration.
2. **`OAI/Combinatorics/Progressions/Probability/DensityBoundFromInvariant.lean:L51–88` (`c0dd88f0...`):**
   - `quantitative_density_of_no_invariant` assumes $0 < \beta < 1$ and $\forall S,\; \neg(A \, S.\mathrm{parameter}^\beta + C_0 \le \log\log N)$, sets $c := (1/(2A))^{1/\beta}$ and $\eta := 1/\beta - 1 > 0$, and concludes $r_k(N) \le e^2 N \exp\bigl(-c (\log\log N)^{1+\eta}\bigr)$.
3. **`OAI/Combinatorics/Progressions/Estimates/UniformRelativePatchSource.lean:L18–127`:**
   - `eventually_exp_loglog_rpow_le` proves $\exp(-c (\log\log x)^{1+\eta}) \le (\log x)^{-B}$ for every $B > 0$ (`L18–38`), yielding `summable_dyadic` (`L104–108`) and `ReciprocalProgressionTheorem` (`L121–126`).
4. **`OAI/Combinatorics/Progressions/Results/Conclusions.lean:L26–39` (`6b4f64c5...`):**
   - Exports `manuscript_main_theorems : QuantitativeDensityTheorem ∧ ReciprocalProgressionTheorem`, `manuscriptQuantitativeDensityTheorem`, and `manuscriptReciprocalProgressionTheorem`.
5. **Verification Boundary:** Local `.olean` build caches for `Conclusions.olean` are not prebuilt in the checkout, and `ComparatorChallenges/ErdosReciprocal.json:L13` sets `"enable_nanoda": false`. Thus our audit establishes the exact theorem-statement mismatch and zero-`sorry`/zero-custom-`axiom` source scan, without claiming an independent local Lean kernel replay of all 4,774 files.

### Quantitative Positioning Relative to Erdős Problem #142
- **Versus Erdős #3 (Reciprocal-Sum Conjecture):** $\exp(-c(\log\log N)^{1+\eta}) = (\log N)^{-c(\log\log N)^\eta} = o((\log N)^{-B})$ for every $B > 0$, which is **strictly sufficient** to force $\sum_{n \in A} 1/n < \infty$.
- **Versus $k = 3$ (Kelley–Meka):** Strictly weaker than Kelley–Meka's $\exp(-c (\log N)^{1/12})$.
- **Versus $k = 4$ (Green–Tao) & $k \ge 5$ (Leng–Sah–Sawhney):** If kernel-verified, $\exp(-c (\log\log N)^{1+\eta})$ strictly improves Green–Tao's $N/(\log N)^c$ ($k=4$) and Leng–Sah–Sawhney's $\exp(-(\log\log N)^{c_k})$ ($k \ge 5$, where $c_k < 1$), yet remains **exponentially weaker** than the single-log quasipolynomial bound $\exp(-c_k(\log N)^{\varepsilon_k})$ advertised in `CONTENTS.md` and `overview.tex`.

---

## 2. Dossier Point 45 — `zero-error-torus-frontier` Lovász $\vartheta(C_n)$ Verification

Every `lovasz_upper_bound` entry in `Z:\[Vibe Coded (AI)]\ANTIGRAVITY\zero-error-torus-frontier\data\witnesses.json` (SHA-256 `30311493e7bb90f35831cfb36cd26de5be3a83a9887b2531dfdaa9e3c543206a`) matches the exact Lovász formula $\vartheta(C_n) = \frac{n \cos(\pi/n)}{1 + \cos(\pi/n)}$ to `< 5 × 10^{-11}`:

| Cycle | $n$ | Recorded `lovasz_upper_bound` | Exact $\vartheta(C_n)$ | $|\Delta|$ | Status |
|---|---:|---:|---:|---:|---|
| $C_{25}$ | 25 | `12.4505218081` | `12.450521808055` | `4.55e-11` | **PASS** |
| $C_{27}$ | 27 | `13.4542040870` | `13.454204086968` | `3.23e-11` | **PASS** |
| $C_{29}$ | 29 | `14.4573752553` | `14.457375255329` | `2.93e-11` | **PASS** |
| $C_{31}$ | 31 | `15.4601349890` | `15.460134989048` | `4.76e-11` | **PASS** |

---

## 3. Dossier Point 46 — `simplex-laver-frontier` Mazzotta DOI Verification

Across the entire `Z:\[Vibe Coded (AI)]\ANTIGRAVITY\simplex-laver-frontier` repository (excluding `.venv`, `.lake`, `.git`):
- **18 files** cite the canonical *Communications in Mathematics* DOI `10.46298/cm.12763` (Mazzotta 2025, `cm:12763`, `arXiv:2312.16958`).
- **0 files** contain any legacy incorrect Mazzotta DOI (`10.1007/s00233`, `10.1142`, etc.).
- Status: **PASS (clean)**.
