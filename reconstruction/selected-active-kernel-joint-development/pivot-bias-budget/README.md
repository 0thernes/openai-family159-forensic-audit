# Family159 — explicit active pivot bias, flag and fixed-menu budget

Original source commit 3344da59991ed94f9ba711217b29c1d760badfa6:
sections/06-active.tex active:fields and lines 250–335,
sections/04-return.tex scalar:truncated-flags and scalar:witness-cancellation
(lines 531–625), sections/04-scalar.tex scalar:flags (83–145).
This packet connects the actual selected-plane flag bound and the prior
warm/cold pathwise detection to joint graded partners. Scope conditional
on the genuine finite-residue law, witness-cancellation on K, and
pathwise testing-seminorm model in the source order, which are treated
in the earlier packets. No source-specific independence of site value
and flag is asserted. The score remains on the original slice.

## 1. Flag truncation before mesh or model selection

Let E_p be each bad event, and assume uniform model joint mass for
squarefree d is <=d^-10, with separate pre-controlled approximation
on all tested witness moduli. For integer T>=2 define
    F_T=sum_{d<=T, d squarefree, primes<=Z} mu(d) 1_{E_d},
    E_d= intersection_{p|d} E_p.
By sum_{d|m}mu(d)=1_{m=1}, this equals no-bad whenever the product m of
all bad primes is <=T. Otherwise abs(error)<=T+1. If m>T, either one
bad prime >T or a product of bad primes <=T crosses T with first such
product d in (T,T²]. Both types have uniform exceptional mass <=
    2 sum_{n>T} n^-10 <= 2/(9 T^9).
Thus E abs(error) <= (T+1)2/(9 T^9) <= 1/(3 T^8)
for T>=2. These constants are sufficient, not optimal.

In actual fixed-center path/parameter law use the source individual
finite-residue comparison on each witness BEFORE conditioning on
productive paths. If each witness error <=e, add (T+1)(Z+T²)e.
For forecast K, witness comparison has fixed pre factor C_pre using
actual retained matching at FULL witness depths then complement cap;
the same estimate holds with C_pre and appropriately amplified errors.
Do not use first-digit flags as first-digit matching or simply bound
the full incidence weight pointwise by one. The forecast premise
is the actual witness-cancellation formula, not implied by this
inclusion-exclusion identity.

Let productive path mass p0>0, and let all short label masses in
the original full parameter product law be >=h>0. If total expected
actual truncation error <= p0 h b/64, Markov discards <=p0/8 paths
where full path error >h b/8. On each remaining path, EVERY
conditional short-label truncation error <= b/8. This follows
from positivity and summing short labels with original masses,
not from arbitrary conditional modular independence; no extra
number-of-label factor needed. A bounded payoff cap multiplies
error and is included in threshold; two signs can be budgeted
separately. If a normalized score slice is used instead of full
mass, divide by its mass as source permits. Here pivot selection
uses original full mass at each short label and original slice mask.

For given p0,h,b choose T so 1/(3T^8) times the pre cap is below
half p0 h b/64, then Z and individual witness errors so the residual
below other half. T is independent of subsequent menu sizes; later
models can charge log T. This matters because using full modulus
product for all flags before truncation can depend on late Z and
break pre order.

## 2. Fixed-menu extraction at a significant vertical pivot

Within a retained path, fix the significant short label and tested
mode/payoff. Let local conditional tested average modulus >=b.
Vertical extraction is contraction in sup norm: for a compact
central torus, Fourier projection f_chi(g)=int f(hg)overline(chi(h))dh
has cap<=1 and maps sup errors to <=same error. Thus the field
meshes may be applied before or after taking the fixed mode.
For the positive flagged payoff replace flag by F_T, losing <=b/8
from §1; negative term use only d=1. Slice mask is unchanged.

For each d<=T partition long parameters by normalized real mesh,
integer residues modulo d and the admissible modulus of the field,
and original slice bounds. At fixed path the truncated coefficient
mu(d) 1_{E_d} is constant on each residue piece: polynomial
evaluation and the source flags are determined by t mod d for fixed
path nonconstant coefficients. None of these residues encodes a
site mask by itself. At fixed short/residue/mesh labels choose a
field-sup representative, then bin that fixed field across sites
into point-value net functions. Let field error, point-value error
and normalized-label Lipschitz mesh error each <= e0. The point
bin partition is a set of fixed bounded SITE insertion masks,
and evaluation of the associated fixed vertical test on the local
orbit is the local niltest. It is legitimate for the site map to
be noninjective in this specific decomposition: bins are functions
of the site and fixed field. The actual active theorem additionally
requires modular-good paths and its stated injectivity where needed.

There are <=T flagged terms and, on each path, each d has disjoint
label cells of total conditional mass <=1 (already intersected with
original slice). Point bins partition the sites, so sum of bin
weights within a label cell is at most one. The field approximation
error in the expanded conditional average is <=3T e0, using the
triangle inequality. Choose e0<=b/(24T), i.e. error <=b/8.
No approximation of all path-specific orbit coefficients and no
one simultaneous choice of representatives across labels is needed.

Let N_c be an upper bound on number of label cells per d, including
enumeration of all axes too short for a requested mesh/stride. This
is a pre budget: mesh counts product of per-axis O(Lip/e0) choices
and modulus powers (fixed polynomial number of axes). Short axes
have pre-bounded length by threshold. Discard any label cell with
conditional full product mass < b/(8T N_c); total cost <=b/8,
regardless how many point bins are present since they partition.
A Cartesian product residue slice's mass is product of each
relative side mass. Each factor<=1, hence each factor is >= total
cell mass. Thus every surviving slice has pre-relative sides,
including short enumeration and residue effects. If the original
slice intersects a mesh cell in a tiny endpoint region, this same
argument removes it, so no uniform lower bound on all mesh cells
is claimed. Parallel axes cannot become short since their lengths
are chosen after these thresholds.

Remaining conditional complex sum has magnitude >= b - 3b/8 >=b/2.
Let N_b bound number of point bins per field (over site values only).
There must be some retained term/cell/bin whose normalized local
orbit correlation modulus >= b/(2T N_b): otherwise weighted sum
by cell masses <=T N_b of their absolute averages is <b/2.
In fact the stronger use of site-bin masses might improve constant,
but not needed. This bound permits arbitrary dependence of sign
and bin on path/label; no absolute value is inserted into objective.

## 3. Model request order and partner retention

The fixed menu is union of all candidate bounded site masks, for
every short label, normalized label mesh argument, residue argument,
allowed modulus, field-sup code, point-bin code and required sign
or pivot mode. Each tuple count has pre logarithm; number of tuples
has pre logarithm by sum of constituent log counts. In particular
do NOT enumerate Cartesian products of field codes over every
label (which would have log size proportional to number of labels,
possibly exponential). Construct all tests from source permitted
group/test complexity at this stage; no bound on their orbit
coefficients needed.

Put beta=b/(2T N_b). Request pathwise model residual <=beta/2 on
every allowed local slice/test for all site masks in this fixed
menu of size M_menu. Source seminorm is expectation over original
paths of supremum over all permitted slices/tests. If each residual
expected seminorm <= p_remaining beta/(8 M_menu), Markov plus
union gives total discarded mass <=p_remaining/4.
On the surviving paths, for ANY later selected witness slice and
local niltest from §2, pairing of the chosen site's model with the
local test has modulus >=beta/2. If model is sum c_i A_i with
sum |c_i|<=W, at least one ambient atom A_i pairing >=beta/(2W).
Its atom index is from one previously chosen finite model for that
fixed site insertion. Select partners per pivot and pigeonhole
finite lists (number of pivots <=dim marking kernel). This keeps
path fraction pre-inverse, and does not shrink the score's slice.

A selected ambient atom may include a permitted site twist. Its
pre-cost Lipschitz dependence on normalized spatial/lift
coordinates and lift residues can be frozen on a finer slice
with pre-relative sides by the same partition plus discard of
small cells. On actual path the normalized coordinates have
pre-controlled coefficients, so required label mesh threshold is
pre. Apply fixed partner top Fourier truncation with approximation
error below bias/4; by finite triangle inequality a biased pair
of top vertical functions remains, with bias inverse pre-sized.
Select an appropriate phase to express joint frequency; if local
and ambient functions are conjugated the corresponding row
changes sign, harmless to the annihilator argument. Apply genuine
step-drop to the selected pair after fixing newly too-short axes.
Restriction may remove degree, but a degree-r filtered polynomial
is still allowed of degree at most r. The source quantitative step-drop theorem itself remains needed
for pair correlation; a zero top symbol does not permit assuming
that brackets of retained lower grades vanish. Reconcile all retained symbols
on common pure-long variables (joint-graded-partner packet).
Different detection slices need not meet.

What has been proved: exact budget bridge from source significant
pivot and field meshes, through flagged truncation and fixed-menu
models, to individually biased pair inputs and simultaneous
symbol choices, with no hidden global field tuple net or
cold shrinkage of objective score. What has not been proved here:
source conditional sampler all-degree pre-uniformity, bounded
step-drop/nonabelian quantitative theorem itself, or complete
source outer integration. Prior packets contain independent
written proofs/conditional audits of these separate interfaces.
A full strong theorem is not inferred.

## 4. Controls and negative cases

verify.py pins the three exact source blobs and checks flag
truncation on all subsets of a finite prime list for all T in a
range, exact product masses and tiny-cell deletion inequality,
field-mesh/point-bin and model extraction with signed rational
weights, and a counterexample to inferring conditional
small error without a short-label mass bound. Finite controls
illustrate proof only; no formal Lean.
