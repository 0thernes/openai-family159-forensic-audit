# Backward tensor budget and cold polynomial-phase detector

Two independently reviewed, source-specific conditional developments for
Family159, at upstream pin
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6).
This is original explanatory analysis and portable exact finite arithmetic,
not redistributed upstream source or a new end-to-end theorem.

* [Backward tensor subtraction and own-width-independent budget](backward-tensor-exact-budget/README.md)
  establishes highest later-block coefficient preservation under triangular
  shears with arbitrary raw predictors, exact positive-degree rational
  separation before multiplication, shifted-lattice counting, and scoped
  short-direction restoration. Uniform actual warm thresholds require
  source sharp recovery, normalized leading lift/substitution and common
  denominator bounds. No automatic candidate-major existence or new
  inverse theorem follows. [Independent review](backward-tensor-exact-budget-independent-review/README.md).
* [Cold polynomial-phase detector](candidate-major-cold-detector-direct/README.md)
  obtains an explicit supported cube lower bound by shrinking and residue
  restriction, using actual weighted integral lifts, common-slice finite
  selection and Gowers-CS on a zero-extended product group. Conversion
  into candidate-major still requires the source constrained ensemble,
  arbitrary-insertion cube-mixture law, bounded ambient inverse and
  nonabelian stepdrop. Cold detection alone does not guarantee a warm
  normalized budget. [Independent review](candidate-major-cold-detector-direct-independent-review/README.md).

## Reproducibility and limits

`python3 -B reconstruction/backward-tensor-cold-detector-development/verify.py`
replays 12,000 + 11,229 = **23,229 exact finite controls** and verifies the
packet manifest. With `--upstream /path/to/authorized/git/checkout`, the
same checks additionally verify six source-blob occurrences (five distinct
objects), against the exact upstream Git tree. Without that argument source
object IDs are metadata only. Neither mode reads or redistributes private
source or performs a fresh Lean replay. The four predecessor manifests and
12 listed original members were checked in the authoring environment;
the public packet contains only sanitized original derivation prose,
finite replay code, result receipts and provenance, not raw replay logs.

The [hosted replay receipt](hosted-replay-status.json) records a separate
historical source-exact attempt, [run 51879793597](https://github.com/0thernes/openai-family159-forensic-audit/actions/runs/51879793597),
at commit 85511f570f1c2ef7bf73915be6e260048ec65f59. Source/install/cache
checks passed; the four-hour build hit timeout exit 124, with last reported
11,776/11,808 tasks. Axiom and fresh kernel checks were not reached. The
reported task counter is not a proof percentage or theorem failure.
[Follow-up run 51905571994](https://github.com/0thernes/openai-family159-forensic-audit/actions/runs/51905571994)
at 5ea39d1ea626f4a24f7a360fc570f6b7d66cac7f was in progress at the review
checkpoint, with the 300-minute build limit and 355-minute job limit.
The source-exact workflow is preserved byte-for-byte by this packet;
the separate frozen-artifact CI success does not establish a completed
upstream Lean build. No raw log or artifact is included.

This work narrows C6's conditional algebraic and detector interfaces
and does not close the actual uniform source law, rank/stepdrop rerun,
short-direction assumptions or the integrated stronger single-log
density statement. The selected reciprocal-sum comparator remains separate
from that unresolved stronger-rate reconstruction, and from Erdős #142
and 4c. No external acceptance, new Lean theorem, priority, DOI or registry
claim.
