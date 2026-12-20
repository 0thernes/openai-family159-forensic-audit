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
