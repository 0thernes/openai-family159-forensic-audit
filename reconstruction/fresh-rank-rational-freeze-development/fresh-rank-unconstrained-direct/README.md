# Family159: direct unconditioned sampling and dimension-independent fresh rank

Source pin 3344da59991ed94f9ba711217b29c1d760badfa6:
sections/01-setup.tex ap:absolute; foundations/05-constrained.tex
unconstrained version of sampling:constrained and spatial law;
foundations/06-transfer.tex unconstrained proof; foundations/07-lifting.tex
relative-theorem base case; foundations/05-sampling.tex scalar-transfer.
This gives an independent proof of the actual unconditioned sampler
used for the fresh absolute rule, without any constrained chart,
lift, product-jet law, major-refinement or active return. Fresh gain
then follows using the fixed-dimensional absolute rule, unmarked
globalization and scalar transfer (their separately reconstructed
proofs and actual external inverse/converse hypotheses remain).
It is not a new unconditional proof of the stronger final theorem.

## 1. One-site law and injectivity, fixed prime dimension

Fix degree horizon s and choose a fixed base dimension
ell>(s+1)(s+3), enlarging by degree-only constant if source
absolute base rule requires. It is independent of arbitrary
ambient dimension n. Prescribe distinct comparable prime sides
T_l in [L/R,L], R>=2^(ell+1) fixed: Bertrand on ell disjoint
dyadic intervals when L large gives such sides. No equality
or composite side arithmetic required. Parent sides H_i huge
relative to L, lambda widths etc chosen below.

Let x_i nearly uniform on a buffered interior of parent
[0,H_i), with fixed smooth normalized profile equal to
constant except edge margin delta (renormalized). Choose
independent smooth integer V_il with support
|V_il|<=delta H_i/(4 ell L), cap O(ell L/(delta H_i))
in point probability (normalized bump interval length broad).
All variables independent. Their profile norms and inverse
width logs depend only on p,n,ell,delta^-1; domination by the
uniform source product-box law follows pointwise from these
bounds and analogous root cap: total density ratio <=
C^n (C ell/delta)^(n ell), pre logarithm. No tilt.
Choose root interior margin >=delta H_i, so every sampled
path psi(t)=x+Vt lies in parent. Normalized displacement
per row <=delta/4. Discrete root distribution differs from
uniform by TV O(delta+1/H_i) each row (boundary and
normalization); translation by fixed Vt changes a uniform
row law by at most |Vt|/H_i<=delta/4, counting shifts
exactly in integers. Tensor measures TV telescope:
for every fixed t, every bounded f,
    |E f(psi(t))-E_U f|<=C n(delta+1/H_min)
in cap-one test convention after harmless factor2.
Average any prescribed uniform parameter law, same bound.
Choose delta before testing requests from desired one-site
error (density log p), then all cube/model budgets may
use log delta^-1. No constrained perturbation parameter sigma
is needed; no circular dependence of this width on model output.

If psi not injective there is nonzero integer d with each
|d_l|<T_l and Vd=0. Choose one nonzero coordinate d_l.
Condition all entries of ONE ambient row other than V_il;
integer equation determines at most ONE value of V_il.
Probability collision for fixed d <=C ell L/(delta H_min).
Union over <(2L+1)^ell possible d gives injectivity failure
<=C ell (2L+1)^ell L/(delta H_min).
Use n>=1, even n<ell; no assumption rational linear
injectivity of V (which is impossible if n<ell). Integer
injectivity on finite box is all that is needed. Late H
with exponent ell+1 plus pre factor makes it small.
Thus actual one-site and collision clauses hold for prescribed
comparable prime sides using one independent spatial law.

## 2. Parameter cubes, independent free-column cutoff

Fix 1<=q<=s+1 and one prescribed pre-cost Cartesian
residue slice B of parameter box. Uniform cube tuple
(t0,t1,...,tq) in Cub_q(B) factors across ell parameter
axes. Within each axis the root/difference entries are
coupled by vertex inequalities. Reindexed interval boxes
have normalized volume and grid count pre lower bound;
for small slices, ensure L exceeds pre inverse side cutoff.
Actual strides bounded pre. Let D be q x ell matrix of
differences t_i in original raw parameter variables.

Apply direct independent-column real minor proof from
kernel-minor-linear-cutoff to these q difference columns:
marginal densities of normalized vector columns are
pre-bounded (count roots, jitter exact integer difference
grid if needed), independence only across ell axes.
For any fixed q columns, probability normalized determinant
small <= C(eta+1/L) with pre constants. Thus except pre
small probability, a q-minor >=L^q/B0.

Integer cokernel bound separately: full rank implies
cokernel exponent<=max nonzero minor<=C_q L^q.
If exponent>B1 there exists annihilating character of exact
order a>B1 of Z^q (finite abelian dual has an element of
order equal to exponent). Some coordinate order >=a^(1/q)
because lcm of q coordinate orders<=product. In a single
column, count solutions of that character equation by
fixing other difference entries and root, chosen entry
lies in one class modulo its character order (or none);
ordinary box count and division by actual scalar cube
domain count lower bound gives <=C(a^-1/q+L^-1).
Prescribed bounded stride enlarges C by bounded factor
(use effective order divided by gcd); no conditional
uniformity within column is claimed. Since a<=C_q L^q,
L^-1<=C'_q a^-1/q. Independence across ell columns gives
C^ell a^-ell/q, and at most a^q characters of exact order a.
Union over a>B1 bounded by
    C^ell sum_{a>B1} a^(q-ell/q).
This tail tends to zero for ell>q(q+1), certainly source
ell>q(q+2). B1 chosen pre from desired discard error,
independent L and ambient n. On retained tuples image
lattice D Z^ell has exponent a<=B1 and index g<=a^q
since a Z^q subset image. No conditioning-then-independence
argument: both exceptional estimates are under original
product parameter tuple law and then discard their union.
All ell fixed structural before requested errors.

## 3. Exact rowwise spatial fiber and common Fourier model

For a fixed retained parameter tuple, parent row output
(root of sampled cube, q differences) is integer linear
map A_t from independent x_i,V_i1,...,V_iell:
    A_t = [1  t0^T;
           0  D].
Its image lattice is exactly Z x D Z^ell because integer
x coordinate covers root unrestricted. Thus index g,
exponent a as above, and normalized q+1 pivot uses
x column plus q good D columns. Scale input coordinates by
(H_i,H_i/L,...), output by H_i per coordinate; matrix
entries pre bounded, selected inverse pre by good normalized
minor and fixed q. Raw entries <=C L and pivot determinant
<=C L^q (first column x has determinant1 on block),
free-column kernel vectors have size O(L^(q+1)) by generic
adjugate bound; in fact O(L^q) via root adjustment may cost
L^{q+1}. Use safe fixed exponent q+1. The source linear
fiber lemma gives row normalized pointwise error at most
    C_row L^(q+1)/min input scale
    <= C_row L^(q+2)/H_i
after comparing to g times continuous row output density on
attained image, zero off image. This safe exponent suffices
as parent side can exceed any fixed polynomial of L.
No exponent depending on ambient n. Include discrete input
normalizer Riemann error O(L/H_i) as source. All constants
pre from smooth bounded profile in normalized coordinates,
support, inverse minor and g. This is a direct application
of the proved coarea/fiber identity: normalized lattice
covol=det(P)J(A_scaled)/(g det(S)), covering radius by
integer kernel basis vectors, pointwise Riemann sum.
Distinct output row coordinates remain independent because
the spatial input rows independent, even conditional the
same fixed parameter tuple (path law only spatial here).

The actual conditional ambient cube law therefore has
density relative to grid volume prod_i H_i^-(q+1) equal,
up to aggregate pointwise error
    n C_pre^n L^(q+2)/H_min,
to product over i of f_i(y_i) g 1_{Lattice}(v_i).
Real row f_i from continuous pushforward has uniformly
bounded support and C^1 norm: solve fixed invertible
q+1 input pivot and integrate other variables, derivative
using normalized inverse and input C^1 bounds. Include
root smooth cutoff support in bounding box. No lift
polynomial or chart-dependent cutoff. The exact image
index factor g1_L on Z^(q+1) is sum of its annihilator
characters on quotient modulo a (number g<=B1^q).
Use mask in full, not drop index, and never require full
joint equidistribution across all possible a.

Approximate f_i uniformly to prescribed pre accuracy by
finite Fourier on a fixed containing torus (use period
buffer and source square Fejer, cap/Lip uniform). Choose
same Fourier integer indices for every retained tuple,
at most pre per row, and uniform coefficient mass.
On parent cube coordinates each character of root/differences
factors exactly into site characters at u_root and u_{e_j}
because diff_j=u_{e_j}-u_root; same for normalized real
smooth Fourier. These are source allowed site twists in
u/H and u mod a with no additional degrees or lift heights.
Other vertex twists equal1. Product over rows yields
uniform coefficient absolute mass exp(poly(p+n)).
The union over possible integer exponents a<=B1 of such
terms has pre logarithmic count, no LCM over all a.
For fixed tuple coefficients depend on it, but average
them over parameter tuple law to obtain ONE finite mixture
with same absolute coefficient mass (triangle inequality).
This averaging requires no continuity of tuple-dependent
lattice selection; finite tuple law. Spatial residue and
Fourier factors are unchanged on common list.

Error relative to ambient uniform cube measure: C_q(U)
divided by prod H_i^(q+1) is <=C_q^n and >=c_q^n
by integer cube counting (root interior, bounded increments).
Consequently multiplying conditional grid density by this
normalizing factor expresses ambient cube probability
functional, and errors bounded by its upper factor.
Choose parent H sufficiently large relative to L and pre
n constants to make row product errors negligible; choose
single-row Fourier uniform errors relative to C_pre^n.
Bad parameter tuples contribute at most their probability
for cap-one vertex products; choose cutoff before L to pay
this. All choices of one-site widths, minor/exponent
cutoff, Fourier frequency, model complexity and testing
precision use only pre p,n,ell,s and desired error before
L,H. No W heights, chart widths, constrained lift law,
or small-perturbation output assumption. Thus this proves
the exact source UNCONDITIONED cube comparison for fixed
ell, prescribed comparable sides, and all bounded vertex
insertions, including complex ones. q=0 root map has trivial
mask/index and same smooth row argument or §1.

For finitely many requested slices/orders, forecast max
bounds and allocate errors before L,H; SAME spatial law
works, not different input-specific ensembles. Pathwise
detector follows from cube comparison + cited local
niltest converse and bounded ambient inverse, finite slice
mesh, and previously reconstructed finite-model convex
separation. For ordinary local polynomial phases use direct
candidate-major-cold-detector-direct argument without
local general converse. This does not reprove LSS inverse
for arbitrary niltests.

## 4. Fresh gain from base case alone, no constrained rankcut

Fix p>=2 and parent progression-free f mean>=a>=e^-p.
Let xi0>0 be fixed gain of source fixed-dimensional
absolute rule on dimension ell prime boxes; p_abs=p+O_k(1)
absorbs a fixed small c>0 and its target lower bound.
Absolute fresh rank d0=(2+p_abs)^C fixed by the rule before
enlarging any parent dimension budget. Put a'=(1-c)a,
sigma0=c a. Choose unconditioned sampler §1 error and
collision probability <=sigma0/16 each. If Z=path mean-a',
then |Z|<=1 and E[Z 1_inj]>=7sigma0/8 by removing at most
sigma0/16 on collision. Thus fraction injective with
Z>=sigma0/2 is at least sigma0/4 (since E Z1_good<=
sigma0/2+Pr(positive high event)). Injective finite affine
pullback preserves no proper k-AP. All local means exceed
a'. Fixed-dimensional rule gives on each such path a patch
of rank <=d0 and positive score >=exp(-poly_k(p_abs))
against target Lambda=(1+xi0)a' (and local slice costs
bounded by same rule), or impossibility if Lambda>=1.
This is source counting:absolute and counting:conversion
with shift:required, external inverse/shift inputs, not
an assumption that arbitrary AP-free sets have such patch.

Source fixed-patch-function rank-preserving reduction:
normalize residual polynomials by triangular integral changes,
pigeonhole rank and weights, approximate each cap-one
Lipschitz kernel by tensor tent interpolation at mesh h
small enough for score. Enlarged support width<1 ensures
at most one contributing integer tuple (triangular uniqueness);
uniform kernel error thus bounds patch error, no unbounded
tuple sum. Positive signed score of sum of tents forces one
tent center with positive score >=oldscore/(2 #grid),
since coefficients in [0,1]. Finite pigeonhole fixes the
tent/weights/function on a pre-inverse subset. Group
coordinates have complexity budget allowed depend on n and
slice/test data, but output patch retains d<=d0 slots.

Apply UNMARKED candidate-globalization (marked group trivial)
to this fixed patch group using actual unconditioned geometry
and pathwise testing just proved. General nonabelian step-drop
and the source unmarked globalization proof are separately
required. They return one fixed ambient polynomial patch
evaluation in ORIGINAL group, with same d slots; auxiliary
partners/lower-degree quotient variables used in proof are
not extra slots in output. Thus rank remains d0; no need
C6 rank preparation or active marked return for this base.
A fixed patch is ordinary niltest cap1. On a pre-inverse
path fraction varrho it gives local slice score >=b>0 at
Lambda. Set lambda'=(1-tau)Lambda and scalar transfer
epsilon=tau/[2(1-tau)], so (1+epsilon)lambda'<=Lambda.
Choose parent resource p_sc much larger than p_abs (can use n,
model complexity, domination, inverse score and path fraction).
Finite mesh of slice endpoints/residues preserves local score
to <=b/4; count Mmesh has pre log because side cost pre
and ell fixed. Under hypothetical no positive ambient slice
at target lambda' past scalar transfer threshold, apply
source scalar transfer to EACH fixed mesh choice with its
own uniform t law, unchanged outer dominated spatial law.
Choose e^-p_sc<min(b/4,varrho/(2 Mmesh)).
Union bounds productive paths by Mmesh e^-p_sc<varrho/2,
contradiction. Therefore one permitted ambient slice has
quantitative positive score at lambda', same d0 patch.
No adapting t weights after observing path; all mesh choices
fixed before L. Source scalar transfer theorem itself remains
the independently reconstructed C3 source proposition.

Choose c,tau>0 fixed small so (1-tau)(1+xi0)(1-c)>1+xi
for fixed xi>0. Then fresh gain at (1+xi)a with rank
d0=(2+p_abs)^C, independent of parent n. Other complexity,
side/slice and inverse score logs polynomial in p_abs+n,
via bounded number of source early budget increases.
This proves the fresh-rank lemma ap:absolute directly using
only the d=0 base route, conditional on actual fixed-dimensional
absolute rule, source unmarked globalization/nonabelian step-drop
and scalar transfer plus cited external bounded inverse/converse.
No dependence on the full constrained sampler C4/C5 or C6/C7
marked tensors for this lemma. It is an explicit reduction
of the remaining fresh-gain research obligations, not an
independent proof of those imported/source theorems or the
stronger final density theorem.

verify.py pins source objects; exact controls verify one-site
finite shift, collision bounds, integer root/difference image
mask, Fourier-site factorization and gain constants.
