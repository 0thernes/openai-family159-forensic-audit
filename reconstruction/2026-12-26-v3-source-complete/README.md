# v3 source-complete upstream replay projection

This additive companion bundles the exact public source of OpenAI Family159
(Erdos Problem #3) for independent reproduction. Original research and
formalization are by **OpenAI**, not the author of this audit.
The public upstream source pin is
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6).

[Download exact source ZIP](Family159-OpenAI-Source-3344da59.zip) (16,431,662 bytes).
[SHA-256](SHA256SUMS) and [packaging receipt](RECEIPT.json).

The archive contains 4,775 exact Lean source modules (58,000,646 bytes),
including distinct Main, Conclusions and comparator challenge roots;
all 30 tracked manuscript objects including original LaTeX and PDF;
root and Lean Apache-2.0 license files; original upstream Lake configuration
and lock; a minimal separate replay projection with nine locked dependencies
whose revisions and URLs match the upstream lock; the exact dependency graph,
Git blob identities, internal SHA-256 manifest and portable verification/build
launchers. There are 4,821 ZIP members, of which 4,810 are original upstream
Git objects. No Mathlib sources or cache, generated .olean, unrelated source
families, private working paths or research traces are included. The ZIP's
original upstream license and attribution are independent of this audit's
top-level repository license.

Two independently regenerated ZIPs were byte-identical. Fresh temporary
extraction passed 4,820 internal manifest entries, 4,810 original Git blob
identity checks and coverage of all 4,775 Lean modules. These are source
identity and completeness checks, not a new kernel proof.

## Replay
Extract into a clean directory with Python 3.10+, Elan/Lean, Lake, Git and
network access for dependencies. Run:
    python verify.py
    python build.py conclusions
    python build.py main
The manual-dispatch [Conclusions workflow](../../.github/workflows/family159-exact-replay.yml)
uses the reviewed archive SHA-256 and filename by default, builds exactly
the upstream Conclusions module at Lean 4.34.1, and records named axiom
checks and a fresh kernel checker when available. It does not automatically
trigger on a push or a pull request. The archived workflow is the original
inert packaging draft; the repository workflow has the reviewed pinned
defaults and precise module-facet build command.

The comparator challenge source intentionally retains its original
placeholder; it is not a verified proof. The named Lean quantitative
statement has a double-logarithmic rate, while the paper states a
quasipolynomial rate. This archive does not establish equivalence,
reconstruct or independently prove the full manuscript rate, or claim
a completed upstream replay. The earlier frozen audit and both v1/v2
companions are unchanged.
