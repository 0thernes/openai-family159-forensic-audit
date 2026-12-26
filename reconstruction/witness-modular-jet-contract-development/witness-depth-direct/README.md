# Family159: direct witness-depth cancellation via scalar single-site tests

Source pin 3344da59991ed94f9ba711217b29c1d760badfa6:
sections/04-return.tex scalar:measure, scalar:witness-cancellation,
sections/04-scalar.tex scalar:outputs, sections/02-paths.tex chart,
foundations/05-constrained.tex finite-residues ambient extension,
foundations/06-transfer.tex model-comparison.
This reconstructs the actual one-site witness integral with explicit
cutoffs and exact cancellation, using the independently derived scalar
stepdrop theorem and the already audited density smoothing and modular
cap. No arbitrary label insertion, no claim of full joined sampler
or stronger density theorem.

## 1. Source coordinates, exact inactive indicators

Write k_i=max(1,ceil(K_i v)), m=v^w prod_i k_i / covol(Lambda),
w=dim W. The source integer unimodular lift coordinates (z,wdeck)
are sheet and deck. Inactive I includes omitted axes, active A is
the complement. Actual congruence outputs b=(u,wdeck,z_A) have dimension
b_dim=n+w+|A| (distinguish target variable wdeck from dimension w).
For fixed actual t_I, set z_I^*=z_I(t_I).

Fix a modular-good path and t_I. Let f be the real density of
(u/H,y_W/v,z_A/k_A) from independent real parallel labels and
the source principal output map, with actual constant shifts.
Its normalized integral over full output space is 1 (or <=1
if a real restriction is retained unnormalized). For this
witness upper bound drop all real slice restrictions. Source
spare smoothing blocks give nonnegative density cap and Lipschitz
bound B_f, uniformly in permitted t_I/path data. This precise
density assumption is required; no arbitrary a.e. representative
or non-Lipschitz label insertion is admitted. The density can be
taken continuous by the source smoothing, and supported in a
pre-bounded box [-R,R]^D, D=n+w+|A|. All constant translations
are from actual bounded normalized principal ranges.

A witness uses full tested depth Q=prod_{p|d}p^a_p, not the
squarefree product d of first-digit flag primes. For a single
bad prime witness Q<=Z; for d<=T², log Q<=2 log T log Z/log2.
For fixed residue B in (Z/Q)^b_dim define

    J_Q(B,t_I)= E_U [ 1_chart 1_{z_I=z_I^*}
                      1_{b(X)=B mod Q} f(u/H,y_W/v,z_A/k_A)]
                   * m^-1 prod_{i in I} k_i * Q^b_dim.

We prove J_Q(B,t_I)<=1+epsilon uniformly under the individual
late-scale/rank requests. This strong bound is only for the
nonnegative smooth site density f, not a universal law
conditioned on arbitrary site insertions. All inequalities
below retain the exact inactive equalities.

For upper bound replace 1_chart by a buffered smooth/PL cutoff
chi between 0 and 1, equal 1 on the actual chart and supported
inside disjoint charts c+beta+y with |y|_infty<1/4. The source
buffer guarantees margin. Exact inactive equality is obtained
at chart points via multiplying
    h_i(y)=max(0,1-k_i| z_i/k_i-z_i^*/k_i |).
Because z_i is integral on site lifts, h_i=1 iff z_i=z_i^*
and is zero at every other grid integer. This works for omitted
axes k_i=1 too. It is a PL extension, sufficient for uniform
Fourier approximation. The normalized coordinate maps on y/v
have controlled norms independently of W height by source
chart lemma. Thus each hat has Lipschitz cost O(poly_dim k_i/v)
in ambient y. k_i<=L^j on inactive axes, so that cost is late
but allowed. The deck and active-sheet residue masks are
constant on each buffered chart indexed by beta mod Q. Reduce
coefficients of the unimodular integer maps mod Q (no dependence
on huge integer lifts). Spatial residue mask remains on u mod Q.

The function on W/Q Lambda extends to the ambient R^d/Q Z^d
by exactly the disjoint buffered chart construction at the
source finite-residues proof. Injection follows from
W intersect Q Z^d=Q Lambda. Put the above formula on each
chart and zero elsewhere; bounded support away from seams gives
global Lip control, by the maximal local bound and inverse
buffer width. The cap is <=B_f, even when many charts are
present. No enumeration cost of all possible subspace bases,
and no Fourier dependence on their height. Product cutoff
costs add, with at most polynomial number of coordinates.
Normalized sheet maps use z_i/k_i, not huge raw integer z_i.

## 2. Direct single-site Haar comparison from scalar stepdrop

Here is a standalone scalar route to precisely the needed
individual-cover comparison. Let G(x,y) be any test of the
extension form just described, with x=u/H, y in ambient
Q-periodic torus, sup cap C and uniform Lip C' in full
normalized coordinates; spatial residue class r modulo Q
can be imposed. Write the desired unnormalized error as e>0.
The test may vary with fixed path, t_I, B, but bounds on
C,C' are uniform. Cover torus dimension is d_j. A product
Jackson/Fejer approximation in torus y to error <=e/8,
uniform in x, has max integer ambient mode F and coefficient
mass S, with logs bounded polynomially by dimension,
log C,log C',log Q,log e^-1 (explicit prior
fourier-removal-explicit packet). Its coefficients remain
Lipschitz in x: convolution or Fourier projection is an
L1 contraction; finite coefficients can instead be obtained
using fixed product kernels, each multiplier <=1.

Partition each normalized physical x coordinate into K
equal-as-possible intervals, with K chosen so evaluating
at a cell center changes each coefficient by <=e/(8S+8N),
where N=(2F+1)^d_j and S can be any upper coefficient
mass. K>=16 n(C'+1)(S+N+1)/e suffices in max norm
(enlarge constants for normalization). Choose H_i>=4KQ
so each cell and spatial residue has arithmetic side
length >=H_i/(2KQ) after harmless factor adjustment
(use H_i>=8KQ). Counting spatial residues on these cells
differs from uniform 1/Q^n by total error
O(n KQ/min H_i) times test cap. This can be made arbitrarily
small by late parent sides. Uniform approximation and
cell errors are paid in full mass, not by extracting an
arbitrary conditioned law.

For every nontrivial mode on W, the phase on a cell and
residue subbox is (nu/Q) C(u), where nu is an integer ambient
row |nu|<=poly_dim F and nu|W !=0. Write u=u0+Q s.
If its normalized box bias exceeds theta=e/[16(S+N+1)],
scalar-stepdrop-direct gives homogeneous slow+rational
splitting for this degree-j polynomial, with common
denominator <=B0 and slow coefficients <=B0/T^alpha,
T_i>=H_i/(2KQ). Its leading coefficient is Q^{j-1}
times that of nu C_top in original u variables. Multiply
the split by Q, divide by Q^j: the slow coefficient bound
for nu C_top <=Q B0 (2K)^j/H^alpha; rational common
denominator <=B0 Q^{j-1} (take numerator scaling as needed).
There is no u0 dependence in the leading form. Thus rank
R>max(poly_dim F, Q B0(2K)^j, B0 Q^{j-1}) contradicts
this bias. If nu|W=0, phase is constant on the source
C values and equals its Haar average. For nontrivial
characters, Haar mean zero follows from translation
invariance; no distributional assertion conditional on
specific continuous coefficients. The same proof holds for
zero dimensional W (only trivial characters).

Triangle sum of nontrivial modes and bounded mesh weights,
plus uniform Fourier and spatial residue errors, gives
    |E_U 1_{u mod Q=r} G(u/H,C(u)) -
      Q^-n integral_[0,1]^n integral_{W/Q Lambda} G(x,y) dy dx|
      <=e.
This is not a cube non-site removal theorem; it proves only
the actual single-site smooth cover comparison. Bounds depend
on log Q and the uniform test complexity, not W height.
For witness multiplication define M_norm=m^-1 prod_I k_i Q^b_dim.
Request e<=eps/(4 max(1,M_norm)), and use m^-1 pre bound
and k_i<=L^j to forecast it. The rank and side cutoffs have
log costs polynomial in pre data, log L, log Q, log eps^-1
and dimensions, because scalar B0 has that property for
fixed j. This is compatible with the source ordering:
forecast log L by its later allowed upper bound and log Q
by individual witness bound above; no rank test through
full giant modulus. Uniform deterministic norm bounds make
the estimate valid for all permitted paths and t_I/B,
not a union over potentially unbounded field choices.

## 3. Haar chart and active-grid cancellation with explicit bound

Under the Haar cover, conditional on chart sheet z and
continuous y_W, the wdeck residue is uniform modulo Q.
Spatial residue independently has uniform factor Q^-n.
Haar chart sheet density is Lebesgue in y_W times counting
on z divided by covol Lambda; deck cover contributes Q^-w.
One proof: over each sheet beta+l(z) varies by Lambda;
mod Q Lambda there are Q^w translates carrying equal
local Lebesgue measure. This statement does not assert sheet
residues z_A uniform at fixed position. Inactive exact hats
pick one sheet tuple z_I, and no approximate rounding occurs.

Set a=|A|. On multiplying by M_norm, rescaling y_W by v,
and imposing fixed residue B=(r_u,r_w,r_A), the resulting
Haar integral is at most

    prod_{i in A} (Q/k_i)
       sum_{z_A congruent r_A mod Q} integral f(x,Y,z_A/k_A) dx dY.

Indeed factors are Q^(n+w+a)Q^(-n-w)=Q^a,
v^w*m^-1*prod_I k_i/covol Lambda=prod_A k_i^-1.
Here chi<=1 and nonnegative f allow dropping chart masks,
and if the sheet tuple is infeasible the integral is zero.
The chi replacement ensures no unbuffered charts are tested.

Let h_i=Q/k_i, h=max h_i<=1; for each active class use
disjoint half-open cells extending from each grid point by
[0,h_i). For fixed x,Y and arbitrary shift r_A the
point value differs from any value in its cell by <=B_f a h.
Only cells meeting the support of f or with nonzero grid
point need be included; their union lies in [-R-1,R+1]^a
(after safe enlargement). Integrate over spatial/continuous
support [-R,R]^(D-a): total error <=B_f a h (2R+2)^D.
This is uniform over all shift residues and path/tI f.
If a=0 the product and sum are empty-cardinality-one,
and this quadrature error is zero. Thus the displayed
integral is <= integral f + B_f a h (2R+2)^D <=1+epsilon/2
once h<=epsilon/[2 max(1,B_f a (2R+2)^D)]. Source active
axes k_i>=(A L)^j meet this by later A, with individual
log Q and eps^-1 charges. Combining single-site error <=eps/4
(after M_norm multiplication) gives J_Q(B,t_I)<=1+eps.

## 4. Actual witness probability, complementary cap

Write full modulus M=Q M_c with coprime factors.
Conditional on fixed actual t_I, independent uniform
parallel residue copies x_Q,x_c exist by CRT; E_d flag
event depends only on x_Q mod its prime factors and
fixed path coefficients/t_I. Real labels independent
before incidence, as source K defines.
Modular-good complementary density satisfies
    M_c^b_dim Pr(b(x_c,t_I)=b(X) mod M_c) <= B_comp
uniformly for each t_I, independent of witness residue
and of Z (source modular-decay cap for any subset).
Then average the complementary matching, bound it
above by B_comp, retain Q-depth matching, and apply §3:

    K(1_{E_d}) <= B_comp E_{t_I,x_Q} 1_E J_Q(b(x_Q),t_I)
              <= B_comp(1+eps) E_{t_I,x_Q} 1_E.

Any pre-assigned additive error can alternatively be obtained
using J_Q bound 1+eps and eps tiny versus B_comp. This is
actual conditional tI witness-depth cancellation, not assumed
independence after imposing the common site. For arbitrary
bounded insertions bound by their cap; no claim of normalized
distribution after conditioning on E. Whole-path expectation
and individual residue law may now be used to estimate the
right side, dropping modular-goodness only in a nonnegative
upper bound; then sum witness errors by source threshold.
Exact cancellation loses no Q^b_dim and never charges
full M in rank. Modularity, smoothing and feasible chart
uniformity remain the cited source-specific premises, with
earlier independent packets; this proof removes a separate
unproved appeal to joint real/deck conditional independence
for the individual witness integral. Not a C1–C8 final closure.

## 5. Controls

verify.py binds five exact source blobs and checks exact shifted
grid rectangular hat sums, CRT/full-depth cancellation with
nonuniform complementary caps, inactive normalization factors,
and negative cases: first-digit-only matching and failure to
pay the active grid spacing can be wrong. These finite checks
illustrate the actual identities, not proof of source-wide
uniformity or Lean.
