# Family159: direct higher-cube product jet Fourier estimates

Source pin 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/06-cube.tex cube:multilinear-bias, cube:product-block
(lines 247–470), and sections/02-paths.tex dedicated blocks.
This proves the specific continuous and discrete independent
principal product-block Fourier estimate using an elementary
continuous sublevel argument and the prior scalar stepdrop direct
integer theorem. It does not itself prove the full normalized
cube sampler with nonprincipal perturbations and image-lattice masks.

## 1. Exact Boolean jet tensor

Fix h>=1, q>=0, let Jdim=sum_{r=0}^{min(h,q)} binom(q,r).
Each scalar axis has cube input vector x_l=(x_l0,...,x_lq),
whose vertices x_l0+sum_a omega_a x_la lie in the prescribed
interval, omega in {0,1}^q. In the Boolean polynomial algebra
omega_a²=omega_a, the jet Y=(Y_S) consists of coefficients
of the product of h such affine polynomials:

    product_l (x_l0+sum_{a=1}^q omega_a x_la)
       = sum_{|S|<=h} Y_S omega_S.
    Y_S = sum_{(a_1,...,a_h): set(nonzero a_l)=S} product_l x_l,a_l.

Thus phase sum_S xi_S Y_S is multilinear across the h vectors;
the tensor coefficient of a monomial product x_l,a_l is EXACTLY
xi_{set(nonzero a_l)}, without factorial factors or cancellations.
For every S of size<=h there is an assignment (use each a in S
once, remaining factors choose0). The chosen full coefficient in
the retained single coordinate from each vector group stays fixed
after freezing all other coordinates, because each tensor monomial
uses exactly one coordinate from each group. This covers empty S
and q=0. The integer jet equals the Boolean finite-difference jet;
no evaluation-cover lattice identification needed for this identity.

## 2. Direct continuous decay with coupled intra-column domains

First a real box sublevel lemma. Let g be multiaffine in d>=1
selected coordinates in [-R,R], R>=1, full product coefficient A!=0,
lower coefficients arbitrary. Under normalized uniform box law,
    Pr(|g|<=t) <= C_d (t/|A|)^(1/d)  (t>0).
Take C_d=d (or any larger). Proof by induction. For d=1,
conditional interval length <=2t/|A|, probability <=t/(R|A|).
For d>1 write g=x_d a(x')+b(x'), with a full-product coefficient A.
Split |a|<=u vs >u, use induction on a and conditional interval
bound t/(R u). For 0<t<=|A| choose
u=|A|(t/|A|)^((d-1)/d), obtaining (C_{d-1}+1)(t/|A|)^(1/d).
For t>|A| bound by 1. This is uniform in lower coefficients,
including coefficients from freezing other coordinates.

For one continuous block, fix c with a0<=|c|<=B, and independent
scalar cube vectors uniform on convex polytopes P_l of inverse
volume <=B in containing [-R,R]^(q+1), e.g. R=1 for original
normalized root/difference coordinates, enlarge safely for shifts.
The source uses precisely these coordinatewise product domains;
within a vector coordinates are NOT independent. Select S with
|xi_S|=||xi||inf and tensor coordinates as §1. Integrate first
selected scalar coordinate over the section of P_1 after fixing
all others; convexity makes this an interval (possibly empty).
Its unnormalized integral of the linear exponential is bounded
by min(2R,1/(pi |g|)), where g is its phase coefficient, independent
of that coordinate. For h=1, |g|=|c xi_S|, immediate linear decay.
For h>=2, g is multiaffine in the h-1 chosen coordinates from
other vectors. After freezing every other coordinate, its full
product coefficient is c xi_S. Dominating integration over remaining
polytopes by the containing rectangular domain allows §2 sublevel
bound without pretending their conditional laws uniform on a box.

Let A=|c xi_S|>=1 and choose t=A^(1/h). Normalized box probability
|g|<=t <=(h-1) A^-1/h, while off this event integral bound
1/(pi t) <=A^-1/h. Multiply by containing volume and inverse
polytope volumes: for D=h(q+1) scalar inputs,
    |E exp(2pi i c xi·Y)| <= B^h (2R)^D h A^-1/h
(factor h enlarged harmlessly). Thus for all xi,
    |hat mu_block(xi)| <= min(1,C(1+||xi||inf)^-1/h),
with e.g. C=2B^h(2R)^D h max(1,a0^-1) enlarged for small frequencies.
If c is additionally independently sampled from a buffered
nonzero principal law, condition on c and same bound holds.
For source real cube domains the input measure is uniform.
A bounded C^1 weight on one integrated interval could be
handled by integration by parts with cap+variation, but is
not needed for the unweighted cube domains. Congruence conditions
enter the discrete law, not as a continuum density on a
measure-zero residue class.

For J independent disjoint principal blocks the characteristic
function decays by product, so ordinary Fourier inversion yields
bounded C^r density whenever J/h>Jdim+r. Explicit bound for
derivative of multiindex alpha, |alpha|<=r, using sup-norm
frequency shells:
    ||partial^alpha f||inf <= (2pi)^|alpha| 2^Jdim [
       1 + (Jdim C^J)/(J/h-Jdim-|alpha|) ].
Indeed low sup-norm<=1 has volume 2^Jdim and factor<=1;
the shell measure derivative is Jdim 2^Jdim t^(Jdim-1),
and use C^J t^-J/h on t>=1. Continuity and derivative
follow by dominated convergence. Fixed shifts only change
phases. This is a direct exponent 1/h for the actual
continuous jet product source, not a generic polynomial
phase on arbitrary non-product domains.

## 3. Discrete single-block inverse estimate

Use source discrete laws: inactive product coefficient exactly 1
and h raw parameter lengths comparable to K^(1/h) up to pre
constant factors; moderate h variables length L and independent
smooth integer coefficient length comparable to K/L^h.
On each cube axis consider the joint root/difference lattice
domain, prescribed coordinatewise slice and bounded stride.
Its dimension q+1 fixed, boundaries affine vertex inequalities,
volume fraction bounded below by B^-1; count in bounding
coordinate boxes comparable to normalized volume once all scalar
sides long. Coefficient-variable weight has pre-bounded normalized
cap and Lipschitz norm. All pre factors, inverse relative side
fractions, stride bounds, comparable lengths ratios, and inverse
normalized volumes may be included in B>=2. When a slice
coordinate box is shorter than the eventual scale requirement,
enumeration at pre cost is allowed only when K itself is pre
bounded, justified in §4.

Suppose one block has character expectation modulus >=zeta in
(0,1]. Partition each coordinate into equal-as-possible mesh
intervals of normalized size comparable to delta. Reindex
prescribed residue coordinates first, so each cell is an ordinary
integer box in the reindexed variable. A cell crossing a
cube-vertex hyperplane (or slice plane) lies within width at
most C_{h,q}delta*B of that plane. Conditional on remaining
coordinates, choose one coefficient of bounded inverse
(the vertex sum root coefficient, or a participating difference
coefficient); number of values in strip is at most
C_{h,q}B(delta*N_i+1). Thus total normalized boundary mass
<=C_{h,q}B^C(delta+sum_i N_i^-1), after dividing by source lower
domain count. For finite-volume polytope this lower count also
follows from the same boundary strip argument and its volume
lower bound. Rounding cells gives side lengths >=delta N_i/2
once N_i>=4/delta. Replace moderate normalized smooth weights
by their value on each cell; residual <=C_{h,q} B^C delta
relative to their controlled normalizer, via bounded variation.
Choose delta=(zeta/(C B))^E0 with fixed E0 sufficiently
large, and min N_i >=(C B/zeta)^E1 to make all losses <=zeta/2,
where constants/exponents depend only h,q. Consequently at
least one retained cell has UNWEIGHTED phase mean modulus
>=zeta/2 (or >=zeta/4 with slack). All its reindexed side
lengths exceed a fixed power of zeta/B times original lengths.
A fixed residue stride and its effect on denominators are
included in pre B.

Represent Fourier phase theta·Y with coordinates theta in
[0,1) modulo integer characters; in the moderate case multiply
by the extra coefficient variable. Pick any tensor coordinate
representing theta_S as in §1, and retain one scalar variable
from each of the h groups plus that coefficient variable if
moderate. On the rectangular cell average over all other
scalar variables, fixing them at some values preserving at least
zeta/4 bias by triangle inequality. The full-product coefficient
in selected variables is theta_S times product of reindexing
strides, unchanged by shifts or frozen values; other monomials
have strictly smaller total degree in these selected variables.
Let e=h or h+1 respectively. Apply elementary scalar-stepdrop-direct
(its exact B0 bound for n=e degree=e) to these selected
variables, taking their actual side lengths. Since e fixed,
B0 <=(C/zeta)^E2 from its explicit formula. The product of
raw selected lengths is comparable to K within B factors;
mesh and reindex losses are bounded by powers of B/zeta.
Dividing the top coefficient splitting by product of strides
and translating back (translation doesn't change top) gives
    |theta_S - a_S/d_S| <= H/K,  1<=d_S<=H,
where H=(C B/zeta)^E3, E3 fixed. This is uniform for every S;
the favorable frozen variables/cells can differ, since the
actual full tensor coefficient is fixed. Take d'=prod_S d_S
<=H^Jdim and express all rational coordinates over this one
denominator. Enlarge exponent so simultaneously
    theta = a/d' + xi'/K mod Z^Jdim,
    1<=d'<=H', ||xi'||inf<=H', H'=(C B/zeta)^E,
for fixed E. Inactive coefficient fixed one is essential
here; an arbitrary huge deterministic coefficient with
growing gcd would need separate treatment, not claimed.
Moderate random coefficient supplies the extra scalar variable;
its center is irrelevant to top degree. This directly proves
the single-block major arc inverse without an independent
multilinear bias assumption beyond the already proved scalar
integer top-coefficient theorem.

## 4. Uniformity down to polynomial cutoff and Fourier absolute mass

Use the actual scale range K<=L^C_s, K/L^h>=A^h,
log L<=C_0 d log A, d initial structural dimension.
All selected original scalar sides >=B^-1 K^kappa for
kappa=1/(C_s C_0 d) after enlarging fixed constants
(cover both inactive and moderate coefficient lengths;
pre stride factors absorbed in B).
Let E_req include ALL mesh and scalar-stepdrop side
requirements in §3. Choose P0>=2 E_req/kappa and B' such
that at zeta=B' K^-1/P0 these requirements hold:
(CB/zeta)^E_req <=B^-1 K^(kappa/2) <= B^-1 K^kappa.
For example B'>=CB*B^(1/E_req) suffices. Thus whenever
zeta>=zeta_*:=B' K^-1/P0 and <=1, the inverse holds. P0
is polynomial in initial dimension, B' pre, independent
of final Fourier truncation accuracy. If zeta_*>chosen
retained level zeta0, K<(B'/zeta0)^P0 is pre bounded,
so enumerate whole finite Fourier grid. This is the only
use of small-scale enumeration, not an illicit shortcut
when some selected side is tiny at growing K.

Let torus period Rtor K (Rtor fixed support enlargement)
and frequencies theta in (1/(Rtor K)) Z^Jdim/Z^Jdim.
At bias level zeta the candidate major frequency set has
size <=(C' B/zeta)^E_count for fixed E_count: d'<=H',
at most (d')^Jdim rational vectors mod1, each ball of
radius H'/K contains <=(2Rtor H'+3)^Jdim grid points.
This counts character indices, not raw unbounded phase
numerators. Sets M(zeta) nested by increasing H' as
zeta decreases, and are common to every block independently
of its actual parameter range satisfying the same B.
For zeta_l=2^-l above cutoff, outside M_l every single
block coefficient has abs<zeta_l; independence yields
sum-block coefficient abs<zeta_l^J0. The phase of a fixed
integer shift has modulus1.

Pick J0>max(2 E_count, 2P0 Jdim), structural polynomial.
For l0 retained, annulus M_{l+1}\M_l has count <=A0
zeta_{l+1}^-E_count, with A0=(C'B)^E_count; its absolute
Fourier mass <=A0 2^E_count zeta_l^(J0-E_count).
Sum l>=l0 to last dyadic level zeta_L>=zeta_*>
zeta_{L+1} for geometric tail
    <=A0 2^E_count zeta_l0^(J0-E_count) /
       (1-2^-(J0-E_count)).
All remaining frequencies outside M_L have total
<= (Rtor K)^Jdim zeta_L^J0
<= Rtor^Jdim (2B')^(P0 Jdim) zeta_L^(J0-P0 Jdim)
since zeta_L<2B'K^-1/P0. This tends uniformly small with
zeta_l0; if zeta_*>zeta_l0 enumerate as above. Thus density
D_K=K^Jdim Pr(Y=z) has absolute Fourier cap by taking
l0=0, and arbitrarily small pointwise discarded error by
decreasing zeta_l0, independent of K (Fourier inversion
normalization factor Rtor^-Jdim). Kept characters have
major form e((a/d'+xi'/K)·z), with d',||xi'|| pre bounded
from retained zeta, so split into bounded modulus residue
factor and smooth normalized real factor. Enumeration also
has this form with d'=1 and xi' pre bounded. This proves
the exact source discrete principal product-block Fourier
estimate with explicitly tracked polynomial cutoff. The
source uses varying dimensions and fixed h,q; exponents E
are fixed by those ranges, while P0 may grow polynomially
in structural d, exactly as above.

## 5. Scope and next source interfaces

This covers independent dedicated principal product-block
laws for all fixed h,q (continuous and discrete), including
actual cube polytope geometry inside each axis. It does not
prove the full constrained ensemble law once small nonprincipal
coefficients and actual spatial displacements are added:
source comparison still needs its joint coarea perturbation
argument, kernel cover/exponent mask, conditional generator
instantiation and actual non-site Fourier removal. Earlier
packets treat those explicitly; no inference of independence
after conditioning on the jet output or image-lattice mask.
This also does not replace the nonabelian inverse/stepdrop
and rankcut outer theorem. A complete stronger manuscript
proof/Lean theorem is not claimed.

verify.py binds source blobs and uses exact Boolean jet
expansion, coefficient recovery under arbitrary freezes,
integer sublevel tests as finite analogues, and exact dyadic
Fourier tail/counting inequalities. Computational tests are
controls on algebra and resource budgeting, not proof of
continuous or asymptotic claims.
