# Family159: independent reconstruction of actual cube comparison

Original source pin 3344da59991ed94f9ba711217b29c1d760badfa6, OpenAI.
foundations/06-cube.tex: cube:comparison (43 ff.), product-block
(303 ff.), fiber, polynomial-sublevel, kernel-covers, image-perturbation,
actual assembly (966 ff.); foundations/06-normalized-cube.tex:
one-layer warm/cold modification. Uses previously independently
reconstructed sampler joint-cover law, non-site Fourier removal,
and symbol step-drop. This packet reconstructs the cube comparison
including pre-complexity control; it is not a proof of the later
forward density increment and extraction.

## 1. Single-block multilinear Fourier inverse

Many-multiples estimate. If >=eta N integers in [-N,N] obey
||v theta||<=delta, with delta <=c eta and N>=C eta^-2,
choose two adjacent good integers whose gap d<=C/eta
(by average gap). Then gamma=||d theta||<=2delta.
If gamma=0 done. Split the interval into residue progressions step d.
On a progression of length m, the lifted circle points advance by
gamma up to sign. There are at most m gamma+2 integer crossings.
In each visit to the target interval of length 2delta at most
1+2delta/gamma points occur. Thus count <=C[(delta+gamma)m+1+
delta/gamma]. Sum over <=d progressions. Choosing c small,
C large absorbs C(delta+gamma)N+Cd into eta N/2, and yields
gamma<=C delta/(eta² N). This works for any interval length comparable N.

Dense products in e fixed dimensions follow by induction. A density
eta of good product tuples implies a fraction >=c eta of outer
tuples have >=c eta N_1 good first coordinates. For each such fiber
many-multiples gives d_1<=C/eta, residual tolerance
C delta/(eta² N_1). Pigeonhole d_1; fraction >=c eta².
Induct on remaining e-1 variables with this density/tolerance;
denominator product and exponents grow a fixed number of times,
giving d<=C_e eta^-C_e,
||d theta||<=C_e eta^-C_e delta/(N_1...N_e).
Fix C_e large enough for all size/tolerance hypotheses, e.g.
C_e>4C_(e-1)+10 after enlarging constants.

For multilinear phase on independent intervals lengths N_i
with full coefficient theta and bias >=zeta, repeatedly square
and CS in first e-1 variables, then take absolute mean in last.
All terms missing one differenced variable disappear; surviving
coefficient of x_e is theta Π(x_i-x'_i), constant terms harmless.
The geometric-sum bound yields average of min(1,
2/(N_e||theta Πdiff||)) >= zeta^{2^(e-1)}=a.
At least a/2 probability has ||...||<=4/(a N_e).
Each difference atom has probability <=1/N_i, so densities of
good difference tuples in full [-N_i,N_i] boxes are >=c_e a.
Dense-products estimate gives theta within
C_e zeta^-C_e/(N_1...N_e) of rational denominator <=C_e zeta^-C_e.
The hypothesis min N_i>=C_e zeta^-C_e makes every intermediate
size/tolerance condition valid. There is no equal-length requirement.

## 2. Uniform product-block jet law, including late cutoff tail

A Boolean jet of order q and polynomial degree h has
j=Σ_{a<=min(h,q)} binom(q,a) coordinates, fixed independent of
the number of input axes. In a single principal product block,
phase against jet frequency vector is multilinear in h affine
factor vectors of q+1 cube coordinates. If coefficient sampled,
include one further scalar group. Every jet-coordinate frequency
is a full tensor entry: select a variable ω_i in factors for
i∈S and select constant term in remaining factors. The resulting
Boolean product is exactly ω_S. Thus controlling each full
multilinear coefficient controls all j frequencies (times
fixed nonzero principal scalar if coefficient frozen).

For a bias ζ, partition each fixed-dimensional normalized cube
polytope into rectangular boxes of fine mesh (ζ/B)^C. Boundary
discard volume O(mesh) times bounded normalized density; grid
error O(sum inverse scalar lengths). Smooth weight variations
pre-small; if min length >=(B/ζ)^C, one retained unweighted
box has bias >=ζ/4 and side lengths at least (ζ/B)^C times
original. Modulo conditions simply reindex allowed strides.
Freeze scalar coordinates not selected for desired tensor entry
at values retaining bias; full multilinear coefficient unchanged
because terms use one scalar per vector group. The inverse just
proved gives approximation to each component by a rational of
denominator and error numerator <=(B/ζ)^C (combine only fixed j
denominators). Product of selected scalar lengths is K up to
these factors: inactive case h sides ~K^(1/h); moderate case
h sides L and coefficient width ~K/L^h. Thus discrete character
frequency lies within (B/ζ)^C/K of a rational of such denominator.
The number of possible major grid frequencies at this level is
<= (B/ζ)^C (increase exponent depending only h,q): on normalized
torus each rational denominator/numerator ranges polynomially,
each interval width H/K contains O(H) grid frequencies, and j fixed.

The scale condition is essential for summability to very small bias.
Moderate K<=L^C_s, K/L^h>=A^h, log L<=C0 d log A gives
 min scalar length >=B^-1 K^κ, κ=(C_s C0 d)^-1.
Inactive axes satisfy same weaker bound. Choose P0>=2C/κ and
B'≥B^(1+1/C), lower cutoff ζ_cut=B' K^-1/P0; then
 (B/ζ_cut)^C<=B^-1 K^(κ/2)<=min length.
Valid at every larger ζ. If cutoff exceeds desired retained ζ0,
K<=(B'/ζ0)^P0 pre-bounded, enumerate grid. Otherwise use nested
major sets at dyadic bias levels across every principal block:
outside level ζ, every block modulus<=ζ, and J0 independent
blocks multiply to <=ζ^J0. Dyadic sum ≤Σ (B/ζ)^C ζ^J0
converges for J0>C. Frequencies below cutoff (O(K^j) total) contribute
 O(K^j)(B'K^-1/P0)^J0
 <=O((B')^(P0 j) ζ0^(J0-P0 j)).
Take J0>2P0 j+2C. This fixed structural polynomial count suffices
for every eventual truncation accuracy; make ζ0 pre-small.
Retained frequencies are a/d'+ξ/K with d',|ξ| pre-bounded,
modulus d' and smooth normalized factor ξ. Coefficient mass pre
bounded independently K,L. Fixed or independently conditioned shifts
multiply Fourier coefficients by unit phases and do not change bounds.

Continuous case: approximate normalized variables on grid mesh 1/m.
For fixed nonzero jet frequency ξ with bias β, eventually the grid
bias >=β/2, and tensor coefficient becomes t(ξ)/m^e. Discrete
multilinear bound with H=(CB/β)^C independent m gives
 |t(ξ)/m^e-a/d'|<=H/m^e, 1<=d'<=H.
For m^e>H(|t(ξ)|+H), any nonzero rational a/d' impossible,
so |t(ξ)|<=H. The full tensor contains each frequency (up to
fixed pre nonzero scalar), hence polynomial-decay bound
B'(1+|ξ|)^-c. Multiplying J0 factors with cJ0>j+r yields
absolutely summable Fourier density derivatives through fixed order r.
All constants depend on pre data, not late scales or target accuracy.

## 3. Integer fiber counting, exact coarea and cell mesh

Integer A:Z^e→Z^j full row rank, entries bounded C L^h, image index g.
Let S,P be input/output diagonal scales, normalized matrix
At=P^-1 A S with bounded coefficients and some pivot inverse
bounded K0. For any nonsingular integer j-pivot A0, use the kernel
vectors (pivot part -adj(A0)a_i, free component det A0).
They are independent, span real kernel, length O_{e,j,C}(L^{hj}),
so full integer kernel lattice covering radius no larger.
Lambda=ker A∩Z^e primitive. Lift basis of image and adjoin kernel
basis to get basis Z^e. Orthogonal projection onto kernel-perp
and volume scaling J(A)=sqrt(det A A^T) yields covol(Lambda)=J(A)/g.
Determinant/coarea of A S=P At gives
 covol(S^-1 Lambda)=det(P) J(At)/(g det(S)).
One way to see exact scaling: choose orthonormal kernel basis
and complementary image basis; S maps kernel to kernel, and
complementary volume modulo kernel determined by P times At
and inverse of A's restriction to kernel-perp. Multiply both
block determinant factors to obtain the ratio.

The transformed kernel cells tile each attained normalized affine
fiber, diameter <=C L^{hj}/min S_i. Discrete weighted sum times
det P is its cellwise Riemann sum for g times continuous pushforward
density. Coarea normalization J(At)^-1 times fiber volume inside
fixed box is <=K0^j (2R0+2)^(e-j) by solving normalized pivot.
Sum cellwise oscillation ≤Lip(phi)*mesh times this volume and g.
Hence uniform error C_phi L^{hj}/min S_i, with exponent hj fixed
by output rank j; e enters constants only. Off image lattice
density is zero. The same full-lattice cell argument normalizes
integer input mass vs its integral. No claim of independent
output coordinates.

## 4. Kernel tuple covers and their actual probability bound

Fix q>=1, J>q(q+2) independent kernel columns. Difference matrix
D q×J entries size O(L). A fixed q-minor in normalized coordinates
is nonzero degree-q polynomial with coefficient 1. Standard explicit
sublevel estimate: in one variable use d+1 points of sublevel
set separated >=measure/(4d+4), interpolate magnitude to bound
all coefficients <=C u measure^-d. Induct on number N variables
by selecting coefficient polynomial, splitting at τ and bounding
base sublevel plus one-variable sublevel; choose
τ/c=(u/c)^((N-1)/N), yielding C(u/c)^(1/(Nd)).
Apply to fixed q×q minor, bounded normalized domain densities,
then smooth majorant+grid approximation. With pre probability
error, determinant≥L^q/B for B chosen pre.

On full rank, finite cokernel exponent a divides a nonzero q-minor,
hence <=C_q L^q. A character of exact order a on Z^q has one
coordinate of order >=a^(1/q) (lcm of coordinate orders=a).
After fixing all other entries, one difference coordinate must
lie in at most one residue class modulo this order; in containing
interval length O(L) and normalized cube-domain density bounded
pre, probability <=B'(a^-1/q+L^-1). Prescribed strides/residue
conditioning reduces the effective modulus by at most their
bounded modulus, absorbed in B'. Since a<=C_q L^q, this is
<=B'' a^-1/q. Kernel columns independent before rank conditioning.
Union over <=a^q order-a characters and all a>B gives
 P(full rank, exponent>B) <=(B'')^J Σ_{a>B} a^{q-J/q}
 <=C (B'')^J B^{q+1-J/q}.
Exponent negative (indeed <-1 when J>q(q+2)).
B can be fixed pre for desired error; no new columns.

For good tuple, choose n_i integer with D n_i=a e_i. Then
 ℓ_i(t)=n_i·(t_K-t0,K)/a
evaluates to Boolean coordinate ω_i. Products <=h form rational
right inverse of degree-h jet evaluation matrix E_ht, denominators
dividing a^h, so image contains M Z^j with M=a^s (times any
prescribed cover). Image membership and index exactly determined
mod M: index=M^j/|im(E mod M)|. Spatial root coordinate has a
free root variable x, so image lattice likewise contains
M Z^(q+1); nonkernel columns may reduce index, not enlarge it.
For real normalized right inverse, choose real good q-minor
on kernel differences divided by L; its inverse bounded pre.
Products give normalized weighted-degree jet right inverse with
pre norm. By Cauchy-Binet some normalized j×j minor inverse
pre (number of columns polynomial, j fixed).
For q=0 all arguments degenerate harmlessly: empty difference
determinant1, exponent1, constant polynomial evaluation integral.

**No global LCM** over possible a: the comparison first FIXES
one good kernel tuple, uses that individual cover, conditions
nonkernel tuple residues mod M. Only its log modulus enters late
error transfers. This independently confirms the source response
to potential rational-factorization/torus-cover gap.
Negative control E:Z→Z, E(x)=2x: real rank1 does not imply integral
image all Z; image mask excludes odds, and a character e(x) does
not factor through 2x mod1. Dropping masks/covers would give
an actual wrong cube law; manuscript retains them.

## 5. Joint real image stability with explicit nonsingular minors

Let normalized real source probability ρ on bounded domain,
cutoff w=χρ compactly supported C1 losing mass≤η. For F_t=(1-t)F+tG,
selected b×b minor A_t uniformly invertible on support. Vector
field V_t,r supported on selected columns with coordinates A_t^-1 e_r.
Chain rule gives ∫ ∂_r φ d(F_t)_*w=∫ w V_t,r·∇(φ∘F_t)
=-∫φ(F_t) div(w V_t,r). If L1 divergence<=B each coordinate,
distributional derivatives finite measure norm<=B. Translate
along coordinate axes and integrate derivative to get
 ||τ_z μ_t−μ_t||TV<=B||z||_1.
Mollifier at δ gives distance <=bBδ to original. Couple F,G by
same source; uniform displacement ε implies mollified distance
<=C b ε/δ by L1 derivative of product bump. Cutoff restores
2η. Total variation bound 2η+2bBδ+C b ε/δ; choose
δ=sqrt(ε/B). No pointwise density on bad fibers is asserted.

If F,G C1-close, there is stronger direct derivative argument:
U_t selected coords A_t^-1(G−F), differentiate ∫φ(F_t)w in t,
integrate by parts, divergence L1 <=C' ε using inverse derivative
identity and w W1,1 bounds. Thus TV<=2η+C'ε. It uses actual
smoothness of source, not just map continuity.

For each output jet axis with disjoint principal product blocks,
allocate a block per Boolean monomial S (|S|<=h). Differentiate
one factor in constant coordinate if |S|<h, or in chosen ω_i
coefficient if |S|=h; specialize other factors to remaining ω's
and constants1. The selected minor is diagonal c_B, determinant
prod c_B nonzero at 0/1 point, so its polynomial coefficient
magnitude >=c0^j/constant (fixed j,h,q). It need not be nonsingular
at this special point INSIDE the domain: prior polynomial-sublevel
estimate applies on containing box, then normalized density.
Condition on principal coefficient magnitudes with fixed lower
bound. Union over D axes: select κ pre so total sublevel loss<=η/2.
Block-diagonal ideal inverse norm is maximum of individual inverse
bounds C H0^(j-1)/κ, not determinant of growing degree. Select
pre boundary strips of width r small relative to total face count,
smooth product cutoffs with derivative sums bounded; normalized
product source W1,1 norm is sum of one-factor bounds. Only then
choose perturbation σ small so Neumann inverse remains ≤2K
and total variation target holds. This is a joint real-image result
conditional on all integer-grid-generating inputs, not a mere
real marginal comparison. Small coefficients are represented as
width times unit-scale auxiliary variables, so normalizing their
source laws does not introduce σ^-1 into this PRE calculation.

## 6. Actual cube comparison assembly and complexity separation

Fix good kernel tuple and individual cover M. Non-site removal from
the previous packet leaves real jet-factoring Fourier modes even
with arbitrary vertex insertions retained. On cover a rational
right inverse of E with denominators dividing M reads those
characters through the jet map (equivalently use source torus
characters λ and solve E^T μ=λ, then clear μ denominator on
evaluation cover). The pulled-back coefficient density has original
base characters (or prior prescribed modulus M0); the new cover
M=a^s M0 clears those and the inverse denominator together. One
must not start with arbitrary frequencies of denominator M and
reuse M for the inverse without this restriction. Conditional Haar
averaging produces the exact
pushforward density D_t. No global independence of actual samples
is being assumed. This step needs late Fourier accuracy only.

Spatial map (x,V)→ambient cube root and differences: apply integer
fiber formula coordinate-by-coordinate. Normalized pivot uses
root and good kernel tuple. Weight is smooth normalized real
density times exact image membership mask and index, retained.
For fixed kernel tuple, integrate nonkernel spatial coefficients:
their contribution Z_N to normalized cube coords is O_q(σ)
by support cσH/(mT). Kernel-only real image density f_K has
pre C1 bound by normalized pivot and smooth input integration,
so ||E f_K(·−Z_N)−f_K||∞<=C_pre σ. The integer image mask/index
is unchanged by this replacement. Its error in full functional
is bounded by C_preσ times ambient average of D_t; Haar mass1,
transferred by actual no-insertion jet equidistribution with late
Fourier budget. No pre supremum assumption on D_t.

Having already summed spatial fibers, condition only on fixed
kernel tuple and nonkernel tuple residues mod M. Integer image
mask/index depends only on these, real spatial density now only
on kernel tuple. Nonkernel cube parameters retain product law
between axes: one does NOT condition on equations Vt=v.
The ambient functional is therefore weighted by
g_sp(u_cube)*E[D_t|kernel,residues](χ(u_cube)), with |U|^(q+1)
normalization. g_sp has pre decomposition into individual site
factors: finite residues via Fourier on bounded modulus, normalized
root/difference continuous weight via Fourier smoothing, and cube
coordinates are differences of sites. Conversion to genuine cube
probability costs exp(O_q(n)) by cube counts.

Buffered lifts small enough that every alternating Boolean
difference of order>h is max norm<1/2. Since Δ C_h=0 at that order
and β integer, Δ y_h=-Δ β_h integer must vanish. Thus Boolean
jets are actual real lift jets, no hidden carry. The Haar
split coordinates are continuous orthogonal W parts, normalized
projection grids of volume K_i^-j, covolume factor, and independent
deck residues. Evaluated deck coordinates of β+l(z) are independent
of small coefficient lifts: l integer-linear commutes with E_t.
Their image membership/index is an output mask, not an additional
conditioning law on principal coefficients. Keep the mask outside.

Enormous grid axes: all their coefficient scales at least K/L^h
(or k_i/L^{j²} in one-layer parameters T≤O(L^j)), normalized real
jet pivot pre-conditioned by kernel monomials. Integer fiber mesh
error ≤B_late L^{h(j_out+1)}/K (replace h by fixed larger power
for one-layer). Here log B_late polynomial pre+log σ^-1, independent
log L because normalized input widths and pivots controlled.
Choose enormous threshold exponent C_s larger than this fixed
power, then L sufficiently large after σ. This gives a normalized
conditional L1 error, retaining output mask/index. In one-layer
case condition on all other grid variables and coefficients, whose
laws have mass1; no product of other axes' pointwise grid caps
multiplies the error. This is what lets fixed-degree threshold C_s
work independently of growing dimensions. Real axes have analogous
late Lipschitz bounds without grid error.

Riemann-sum replace dedicated long real/enormous parameter grids
by real polytopes, conditional on all grid-generating inputs:
boundary/mesh errors O(B_late M/L). Remove σ perturbations jointly
using the real-image lemma just proved, conditioning on the discrete
inputs and principal constants; normalized polynomial C2 difference
O(C_pre σ) including conditioned variables bounded in normalized
coordinates. Block counts fixed; discard/cutoff choices precede
σ. Grid outputs remain unchanged and conditional laws total mass1.
One-layer extra inactive linear columns are conditioned shifts;
moderate pure-free perturbations depend only disjoint free columns
and are conditioned integer jet translations. They do not consume
principal smoothing variables, so product-block Fourier modulus
bounds survive. Omitted axes pre/warm normalized bounded cases
enumerated exactly. All remaining axes factor after replacement.

At each intermediate approximation compare TRUE and IDEAL density
on same individual cover by normalized Haar L1; grid components
with K≤L^C have allowed late singleton interpolation, enormous
components smooth. |density difference| Lipschitz in allowed
normalized/cover variables. Transfer its Haar integral, with
spatial weight, using actual no-site jet equidistribution; vertex
insertions |P|≤1 can be discarded for the error estimate.
This route does not apply unweighted equidistribution to arbitrary
site inputs (those required the initial non-site removal).

Final ideal Fourier truncation is pointwise in normalized units,
not an L1 error needing a common product cover. Product-block
retained characters have form bounded-modulus times smooth normalized
frequency; Boolean jets integer linear combinations of site
values, hence separate into individual site twists. Mix over
conditioned kernel/residue and grid-translation variables;
coefficient masses pre bound uniformly before this average so
averaging does not charge number of parameter tuples. Quantize
bounded continuous normalized frequencies to pre fine mesh,
and enumerate pre-bounded modulus choices/factors. Terms change
uniformly little on normalized support; average coefficients,
obtaining finite sum with same pre total coefficient mass.
Only a polynomial number of retained rational denominators per term
need be multiplied, log bound pre. No common modulus over all
possible tuple covers or all retained terms is used.

For one-layer warm q≤j, Boolean jet has all 2^q unrestricted
vertices; Möbius inversion between jet and sites integral unimodular,
so Haar volume on buffered chart is exactly product of site chart
volumes, up to warm dimension constants. Chart mass m_j contains
continuous v factors and projection grid counts k_i, covolume;
normalized Fourier factors have warm bounds, each vertex carries
scale m_j^-1, yielding ap:path:sparse-comparison after multiplying
these factors. Any pointwise normalized error supported on buffered
charts integrates to warm error because Haar jet chart volume
~m_j^{2^q} cancels. Physical-coordinate v^-1,K_i,m_j^-1 costs
appear only in late transfer of approximation errors, not final
normalized site twists and coefficient mass. This is the exact
warm/cold distinction needed by the single-layer detector.

These derivations reconstruct the actual cube comparison under
the original geometry, rank, parameter choice order and prior
step-drop/no-site estimates, including the normalized variant.
I found no concrete counterexample to the examined ingredients.
The source's finite-cover, image mask and condition-then-average
conventions are substantive; omitting them would invalidate the
comparison. This packet does not claim independent formalization
or the full manuscript theorem. The q≤j warm relative detection
argument uses a separate weighted chart measure and must now be
checked, followed by actual forward mass and replacement/extraction.

Exact finite controls exercise Boolean jet right inverse, integer
fiber covolume identity, exponent/image masks, product-block
tensor entries and normalized image-minor specializations. They
are checks of the analytical formulas, not an empirical proof
of asymptotic bounds.
