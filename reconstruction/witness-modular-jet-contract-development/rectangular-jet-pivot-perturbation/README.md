# Family159: rectangular jet-Jacobian small-ball and joint C1 perturbation

Source pin 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/06-cube.tex required minors for product blocks
(lines 846–965), cube:image-perturbation and perturbation-cost;
foundations/06-normalized-cube.tex joint conditional image replacement.
New direct improvement to the source nonlinear pivot-discard proof:
a full rectangular Jacobian with independent product blocks permits
arbitrarily prescribed fixed-power singular-value small ball.
No arbitrary polynomial determinant sublevel estimate is necessary
for this part. It provides a rigorous replacement real perturbation
interface while respecting structural-before-numerical choices.

## 1. Uniform directional small ball on an actual product-jet block

Let h>=1,q>=0, m=sum_{i<=min(h,q)} binom(q,i).
One ideal block is
    F_B(x)=c_B J(product_{l=1}^h (x_l0+sum_a x_la omega_a))
where J is the Boolean jet coefficient map, 0<a0<=|c_B|<=B.
The h scalar cube vectors lie in their actual convex vertex-domain
polytopes P_l with inverse volume <=B in fixed [-R,R]^(q+1);
they are independent across vectors and across allocated blocks,
not coordinatewise within one vector. Coefficients c_B may be fixed
or independently sampled from the source buffered amplitude ranges;
condition on them before applying estimates.

For any deterministic real unit row xi in R^m choose S with
|xi_S|>=1/sqrt(m). If |S|<h, select derivative column wrt x_10
of this block, and select one coordinate from each remaining vector
so nonzero coordinate indices have set S (each S index once, rest0).
If |S|=h, choose r in S and derivative wrt x_1r; choose remaining
h-1 coordinates for S without r. The scalar xi·partial F_B is
multiaffine in the selected h-1 variables with full product
coefficient precisely c_B xi_S, by the exact Boolean tensor identity
proved in higher-jet-product-direct. Freeze other coordinates:
this coefficient is unchanged. The chosen derivative column
depends on xi but not random block values.

For h>1 use the direct box sublevel lemma in that packet, and
dominate integration over remaining coupled polytopes by their
containing rectangular boxes. Uniformly in lower coefficients,
    Pr(|xi·partial F_B|<=t)
       <= C_1 t^(1/(h-1)),
where C_1= B^h (2R)^(h(q+1)) (h-1)
            max(1,(sqrt(m)/a0)^(1/(h-1)))
is sufficient, enlarged if needed (density domination).
The integral over the first vector is probability1 and may be
omitted for sharper constant. Crucially the bound does not rely
on full-dimensional density of the derivative COLUMN: often
columns live in low-dimensional varieties or coordinate subspaces.
For h=1, m=q+1 and a block's full Jacobian is c_B I_m, so the
smallest singular value is >=a0 deterministically.

## 2. Rectangular Jacobian singular-value probability

Take J independent dedicated blocks for one axis, full Jacobian
A=(DF_1,...,DF_J), an m x n matrix, n=J h(q+1).
The ideal sum map has this horizontal concatenation; no selected
square minor. Let M>=1 bound its operator norm uniformly on
the parameter support (e.g. Frobenius bound from bounded-degree
entries, c_B and R). Let s_min(A)=min_{||xi||2=1}||A^T xi||2.
For fixed unit xi, if ||A^T xi||<=2kappa then every block's
particular derivative scalar chosen above has abs<=2kappa.
Independence across blocks, conditional all coefficients, gives
    Pr(||A^T xi||<=2kappa) <= (C_1 (2kappa)^(1/(h-1)))^J.

For 0<kappa<=1 take a (kappa/M)-net of the Euclidean unit
sphere, cardinal <=(1+2M/kappa)^m. This follows from a maximal
separated subset, disjoint balls of half radius contained in
ball of radius1+half radius, comparing volumes. If s_min<=kappa,
choose minimizing unit xi (compact sphere), nearest net row xi0:
||A^T xi0||<=2kappa. Union bound:

    Pr(s_min(A)<=kappa)
       <= (1+2M/kappa)^m (C_1 (2kappa)^(1/(h-1)))^J
       <= C_2 kappa^(J/(h-1)-m),
    C_2=(1+2M)^m C_1^J 2^(J/(h-1)).

J can be chosen BEFORE accuracy to make exponent any fixed
positive E (J>=ceil((h-1)(m+E))). For fixed h,q the structural
count is constant per axis for fixed E, hence polynomial in
initial dimensions across axes. This may be much stronger than
the source fixed-minor sublevel exponent. It does NOT assert
determinant lower bound for any prechosen single square minor
on every good point. We will use the rectangular inverse itself.

For multiple disjoint ideal real lift axes, their full partial
Jacobians in the dedicated variables are block diagonal; spatial
kernel block separate as source (already fixed good normalized
kernel minor or bounded spatial inverse). Full ideal Jacobian
in those selected variables has s_min bounded below by minimum
of block s_min and spatial block s_min. Union over axis count
D gives bad mass <=D C_2 (2kappa)^E. This uses fixed degree per
axis, no determinant of growing degree. Source kernel tuple
bad event already handled by independent kernel-minor-linear-cutoff;
nothing here assumes that retaining a good full kernel mask
preserves all original column independence in unrelated law.

## 3. Smooth cutoff with uniform inverse, no fixed minor pivot

Let input domain a product of scalar cube polytopes and smooth
coefficient densities in normalized coordinates of total dimension
n_total. Their fixed-face counts and normalized inverse volumes
are pre-bounded. Choose eta>0. Choose kappa so D C_2(3kappa)^E
<=eta/2 (and <=spatial lower bound/3). Remove source boundary
strips of width r_b chosen to have total mass <=eta/2 by
conditioning one coordinate on each face in a containing box;
face count O_{h,q}(n_total), cap/volume pre. A standard smooth
cutoff supported away from boundaries, equals1 outside double
strips, has Lip <=C facecount/r_b. All choices precede perturbation
size.

Each block smallest singular value is Lipschitz in its entries:
|s_min(A)-s_min(A')|<=||A-A'||op by definition. On a fixed
containing box the polynomial Jacobian is Lipschitz with pre
bound H2; compose a Lipschitz cutoff equal0 at s_min<=kappa,
equal1 at s_min>=2kappa, with Lip O(H2/kappa).
If a smooth cutoff desired, mollify in input coordinates at radius
<=kappa/(4 max(1,H2)); extend to slightly larger box first with
same polynomial bounds. Then zero on s_min<=3kappa/4, one on
s_min>=9kappa/4, bounds 0..1 and same Lip up to constant.
Combine with boundary cutoffs by product; discarded mass <=eta
using 3kappa threshold. This construction avoids differentiating
singular values at multiplicities, which would be invalid.
Let w=chi rho be cutoff product density, extended by zero;
w in W^{1,1}, compact supported away from source faces.
    ||w||1<=1,
    ||grad w||1 <= ||grad rho||1 on interior
                    + O(facecount/r_b + sum_l H2_l/kappa).
Product density interior derivatives sum individual L1 costs.
If raw perturbation coefficients have shrinking support, use
unit-scale coefficient variables and put physical width in the
map, not in derivative costs, as source requires.

Let F,G be ideal and actual REAL maps on normalized variables
(remaining grid-generating variables/coefficients fixed BEFORE
sampling the real inputs), with ||G-F||_{C^1}<=eps,
uniform ||D²F||,||D²G||<=H2_full. Assume F's Jacobian has
s_min>=3kappa/4 on w support and eps<=kappa/4
(operator norm, include dimension constants for coordinate norms).
For F_t=(1-t)F+tG, A_t=DF_t rectangular, s_min>=kappa/2.
Use smooth right inverse on the good open neighborhood
    R_t=A_t^T (A_t A_t^T)^-1,   A_t R_t=I.
Then ||R_t||<=2/kappa (via SVD or finite-dimensional Gram
diagonalization). If ||A_t||<=M_full, derivative in any input
direction satisfies by product rule
    ||partial R_t|| <= 4 H2_full/kappa²
                     + 32 M_full² H2_full/kappa^4.
Indeed ||(AA^T)^-1||<=4/kappa²,
partial(AA^T)=partial A A^T+A partial A^T has norm<=2M H2,
and derivative inverse equals -B^-1 (partial B) B^-1.
We only need this nonoptimized polynomial bound.
Define U_t=R_t(G-F); outside good neighborhood set arbitrary
extension with cutoff w (the product is supported inside).
Then
    ||U_t||<=2 eps/kappa,
    ||partial U_t||<=eps(2/kappa+4H2/kappa²+
                         32 M² H2/kappa^4).
For smooth compactly supported output test phi with |phi|<=1,

    d/dt integral phi(F_t) w
      = integral grad phi(F_t)·(G-F) w
      = integral grad_x phi(F_t)·U_t w
      = - integral phi(F_t) div(w U_t).

Hence absolute difference in cutoff image measures tested
against such phi <=eps B_rect, where e.g.
    B_rect=(2/kappa)||grad w||1 +
             n_total(2/kappa+4H2/kappa²+32 M²H2/kappa^4)||w||1.
Integrate over t. Smooth output tests suffice for the variation
norm of finite Borel measures by regularity and smooth
approximation of continuous compact-support tests; equivalently
approximate sign by regular compact/open sets and smooth cutoffs.
Discarded input masses account for at most 2eta in this
norm (sup |test|<=1). Thus joint output TV in this convention
    ||F_*rho-G_*rho||var <= 2eta+eps B_rect.
No density estimate on singular bad fibers and no
pointwise density approximation asserted. This is the source
stronger C1 divergence route, with full rectangular right inverse
instead of a fixed selected square minor; valid for any codomain
dimension, provided the uniform normalized derivative costs and
structural block counts above. For usual probability TV defined
as sup event, divide by2 if desired.

## 4. Joint grid-plus-real conditional transfer

Original source explicitly conditions on parameters generating
the retained integer-grid outputs. If those fixed variables
are denoted by a, they have probability law lambda, and
the fixed grid output is Z(a), not a conditioned output
value that may mix real inputs. Source dedicated disjoint
remaining real blocks retain product law conditional a. For
each a, F_a,G_a satisfy preceding uniform bound. Then for any
bounded test H(real_output,grid_output),

    |E H(F_a,Z(a))-E H(G_a,Z(a))|
       <= integral ||(F_a)_*rho_a-(G_a)_*rho_a||var d lambda(a)
       <=2eta+eps B_rect.

Same conclusion for any deterministic fixed residue/cover
label in a (and same image-lattice mask retained in both
forms); masks multiplying normalized measures by a factor
>1 need separate source cap or Haar integration, not this
probability-TV inequality alone. This is the source conditional
joint real/grid image step ONLY, not full ambient transfer.
The earlier late-ambient-transfer-warm-count packet deals
with signed densities and masks before site insertions.
No product of pointwise integer-grid density caps is used.

This argument fails if one conditions on the output of a
sum of blocks and then assumes the blocks independent:
e.g. uniform independent bits X,Y, conditioned X+Y=1,
have perfect negative dependence; or take real identical
columns with continuous marginals, then their joint matrix
can be singular always. These are exact countermodels to
strengthened conditioning/independence claims, not
counterexamples to the source variable-first product law.
Also if G-F small in C0 but derivatives uncontrolled,
this particular divergence estimate cannot be used (earlier
joint chart packet gives actual oscillatory counterexample).

The required error choice order is explicit: eta → kappa and
boundary r_b → derivative budget B_rect → perturbation eps
<=min(kappa/4, requested_error/(2 B_rect)), choosing eta
<=requested_error/4. All logarithms polynomial in pre budget
for polynomial structural dimensions and E fixed positive.
No late scale used for image perturbation; late grid mesh
fiber and Fourier transfer remain separate. This supplies
the normalized-cube continuous joint image replacement
interface under the source, while preserving exact integer
image masks, not a proof of every other C1–C8 gate or
complete stronger single-log theorem.

verify.py binds two exact source blobs, checks derivative
tensor coefficients by alternating evaluation, structural
singular net powers and exact right-inverse identities for
rectangular rational full-rank matrices; conditional
independence countermodel. No formal Lean.
