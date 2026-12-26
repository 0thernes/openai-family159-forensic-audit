# Family159: exact backward tensor subtraction and own-width-independent budget

Immutable source pin 3344da59991ed94f9ba711217b29c1d760badfa6,
sections/03-major.tex relative major refinement (594–704) and
backward failed relation (704 onward); foundations/02-symbols.tex
prelim:separation. This isolates the critical C6 algebraic operation
with unlimited raw predictor coefficients. It is an independent
derivation of exact tensor matching, short-direction restoration cost
and warm minimum-side threshold, conditional on the actual source
candidate-major/recovered sharp decompositions and normalized lifted
path identities. It does not infer actual sampler/detection or full
strong theorem from this algebra.

## 1. Polynomial coefficient norms and triangular shears

Fix weighted degree r and weight horizon D. Work in real vector
coordinates u, b_j in primitive lattice coordinates on K_j, and
later formal blocks b_i in K_i, j<i<h. Each variable block has
positive weight, so all ordinary degrees <=r. Let
   B_i = b_i - A_i(u,b_j,b_{j+1},...,b_{i-1})
be deviation coordinate (absorbing appropriate normalized scales
below). A_i may have arbitrary unbounded coefficients, weighted
degree<=i, independent b_i and all higher blocks. This is a
triangular polynomial shear, invertible by recursive substitution,
preserving weighted degree, not a bounded real norm map on raw
polynomial coordinates. Throughout use normalized slow variables
B_i/v_i and u/H etc., with v_i=w_i eps_i, not raw b-coordinates.

Order later block-degree tuples lexicographically with highest i
first. In expansion of any monomial in B_i (deviation) into b_i,
choosing raw b_i in EVERY later factor gives the original tuple
with coefficient unchanged (apart from explicitly factored
scale v_i); any use of A_i decreases its largest changed block
degree and affects only lower blocks. Thus the maximal surviving
tuple's coefficient tensor is exactly the same in raw polynomial
and deviation representation, after correcting the explicit
v_i powers. This applies to multiindices within blocks and
to polynomial coefficients in u,b_j: distinct multiindices of
the same block degree do not mix at that tuple, because all
highest-block factors had to stay raw. No norm bound on A_i
is used. Fixed horizon and degree mean number of possible tuples
<=binom(r+D,D), independent of dimension; component tensor
count at most binom(r+d_total,r), polynomial at fixed r.

## 2. Exact coefficient separation in warm units

At one backward node fix the recovered raw highest tuple
coefficient D_alpha(u,b_j) and suppose a productive set of paths
has local slow/rational splits (already supplied by source).
By sharp refinement recover global slow S_alpha in normalized
deviation coordinates and rational R_alpha in primitive raw
integer coordinates. Both evaluate back to local polynomial
splits of the same tensor on every retained productive path:
the polynomial identity holds on K_j, and the actual leading
site/lift map takes values in K_j.

Let all retained parameter lengths T_l be above a warm threshold
T_min. For a positive multiindex nu, let s_old,s_new denote the
two slow coefficients of raw parameter monomial t^nu (after
factoring the same higher-layer normalization) and r_old,r_new
the corresponding rational coefficients. If normalized bounds
for the two slow tensors are B_old and B_new, and respective
common denominators d_old,d_new, then
    r_old-r_new = s_new-s_old,
    |s_new-s_old| <= (B_old+B_new)/prod_l T_l^nu_l.
If d_old,d_new<=D_w and T_min> (B_old+B_new) D_w^2,
the right-hand side is <1/D_w². A nonzero rational difference
would be >=1/(d_old d_new)>=1/D_w². Hence both differences
exactly zero. This is simultaneous for all positive-degree
monomials with one threshold: no factor of #monomials required
in a max norm, or include it in the pre conversion of norms.
If coordinates of a fixed later tensor are primitive lattice
coordinates with pre height, use the controlled component
norm conversion once in B_old+B_new. Scalar proof componentwise.

Why threshold is warm: sharp refinement outputs slow norm
B_old times dimension-controlled factor, and denominator
controlled by original input rho and D0 (denominator exceptional
product), not lower cold candidate denominator H. Normalized
forward evaluation uses exact b_j-A_j(u)= -y_top,
and y_top/(v_j zeta^j) has controlled coefficients by source
principal map and chart normalization. Spatial u/(H a_j zeta)
has controlled coefficients likewise. Thus pullback slow bound
B_new charges no 1/v_j, even though A_j raw coefficients
unbounded. Common denominator R_alpha under integer substitution
unchanged (not multiplied by numerators). All later v_i
factors and primitive coordinate heights are from higher data.
A warm T_min can be forecast before current cold candidate
selection; temporarily deleting much shorter directions for
proof construction may require cold threshold, but restoring
those directions by §4 produces the sharp bound before this
final full-path comparison.

Positive-degree separation MUST precede multiplication by
later A_i. Approximate equality alone is insufficient:
take delta>0 small and predictor A_i=M u^i, then
delta (b_i-M u^i) has arbitrarily large raw coefficient for
M>R/delta despite small normalized deviation coefficient.
Source does not make this invalid approximation.

## 3. Remaining degree-zero tensor: exact finite shifted lattice

For a fixed highest tensor with zero remaining weighted degree,
no variables u,b_j remain. Its raw value D is fixed across
productive paths. For a local split s+r=D, assume each slow
tensor coordinate |s_l|<=B and rational common denominator
<=D_w. Numerators unrestricted, D may be huge. Number of
distinct such splits is bounded independently of |D|:
for each possible denominator d<=D_w, rational coordinates
r_l lie in interval [D_l-B,D_l+B], hence each has at most
floor(2Bd)+1 possibilities. For M tensor components,

    #pairs <= sum_{d<=D_w} (floor(2Bd)+1)^M
           <= D_w(2B D_w+1)^M.

If coordinate height conversion required, absorb fixed higher
data into B. This is exponential polynomial log bound in
dimension and warm inputs, independent of raw D. Pigeonhole
actual exact pair on a subfraction at least its reciprocal;
only path set is reduced. No constant separation claimed.
If D_w noninteger bound use ceil. If B=0 there is at most
one feasible split (overcount harmless). Joint tensor
pigeonhole handles ALL zero-degree components at once,
not one arbitrarily selected coordinate.

## 4. Explicit short-direction restoration and scale compensation

Source major-refinement first restricts K' to retained long
directions, with W subset K', then extends sharpened slow
and rational terms separately, leaving residual vanishing on
K'. Let extra sheet indices I. Their z_i raw coordinates
are integer lattice linear forms, zero on W and K'. Each
row on ambient real deviation has norm <=C_dim K_i where
K_i=max(1,ceil||v_i||^-1) (source chart lemma). Since
k_i=max(1,ceil K_i v_j) >= K_i v_j and z_i(A_j(u))=0,

    z_i / (k_i zeta^j)
      = (v_j/k_i) z_i( (b_j-A_j(u))/(v_j zeta^j) )

has coefficient norm <=C_dim, with absolutely no 1/v_j.
This exact identity is the cancellation mechanism.

Expand residual in extra formal sheet coordinates using a
linear section:
    sum_{|alpha|>=a} z^alpha D_alpha(u,b'),
where a>=1 least surviving extra-sheet total degree,
b' in K'. At least degree the coefficient tensor is
intrinsic under changing section, because a section change
adds a linear function of z to b', raising extra-sheet degree
in every changed term. Choose one dedicated product block for
each relevant extra coordinate, set all other dedicated blocks
and extra coefficient-one linear columns of these coordinates
to zero. Each z_i equals one degree-j coefficient-one product
of its chosen dedicated raw integer parameters. In a monomial
at least extra degree a, total selected-parameter degree is
>=ja: terms of larger extra degree exceed it; any dependence
of other output coordinates in D_alpha on selected parameters
adds positive degree and also exceeds it. Extract the exact
coefficient of product over all selected block variables
with exponent alpha_i. It is D_alpha on retained pure-free/
long outputs, no factorial division or rational division.
Source j>=1; term has smaller weighted degree r-ja.

Original normalized parameter slow coefficient extraction has
a bound B_current times
    C_dim^r prod_i (k_i zeta^j)^(-alpha_i)
because selected raw sides each comparable to k_i^(1/j)
in source dimension-controlled factors. Rescaling each by
zeta gives effective product comparable to k_i zeta^j.
Raw rational denominator is unchanged by extracting a raw
coefficient (the scale factors are only for slow norm).
Apply smaller weighted-degree sharpened refinement to tensor
components simultaneously. Suppose degree r-ja real inflation
C_{r-ja}, logarithmic denominator inflation polynomial F_{r-ja}.
Extend S orthogonally in deviation variables, R primitively
in lattice variables. Orthogonal projection norm<=1 in l2;
coordinate polynomial coefficient norm inflates by at most
fixed-degree monomial count times powers of dimension
(e.g. row l1<=sqrt(d)). Rational lattice K' primitive in K,
so independent extension in complementary integral basis
preserves denominator, with no numerator height charge.

Multiplying recovered coefficient by z^alpha costs at most
C_dim^r prod_i (k_i zeta^j)^alpha_i in normalized deviation
coordinates, cancelling exactly the extraction factors.
Rational multiplication by integer linear coordinates
does not create denominator. For full tensor sum, number of
alpha terms polynomial in dimension at fixed r, concatenate
real norms and use common rational denominator product if
necessary. Thus one restoration stage increases slow residual
norm by at most factor 1+poly_dim C_{r-ja} and log denominator
by at most sum of polynomially many F_{r-ja} bounds.
There are <=floor(r/j) extra-degree stages, recursion descends
weighted degree by at least j each time, hence depth<=r.
By induction all resulting inflation logs polynomial in
structural dimensions and original log rho, log D0, not H
or Q_j. Real inflation B times dimension-controlled factor;
all zeta factors from extraction/multiplication cancel.
No dependence on height of separately chosen rational
extension in the real norm, since R never bounded in real norm.
This proves the restoration bookkeeping for the source sharp
refinement, conditional on its candidate/recovery and actual
coefficient-one designated columns. Arbitrary inactive
integer coefficients not exactly1 would obstruct preserving
denominators (new common divisor from extraction); not claimed.

## 5. Backward tuple loop: no multiplication of old local norm

After exact matching §2 or constant-pair selection §3, subtract
the global term S_alpha times the matching deviation monomial
from slow portion and R_alpha times RAW monomial from rational
portion. At local productive paths these terms agree EXACTLY
with the existing respective coefficient tensors, by the
matching step; in their own normalized deviation/raw coordinate
systems, subtraction simply deletes that coefficient block.
Thus residual local slow coefficient max norm never increases
from the subtraction or from arbitrary A_i shear. Residual
rational common denominator remains one of the prior local
common denominators (deleting coefficients). Global recovered
terms may have fresh denominators whose simultaneous product
over bounded tuple count increases log by a bounded
degree/horizon factor; the source next refinement receives
controlled bounds. Same result for coefficient l1 norm:
deleting terms cannot increase it. No raw polynomial norm
estimate is used on the residual expressed in other coordinates.
This is stronger than iterating a generic bound with huge
predictor coefficients.

Iterate lex tuples decreasing. Every subtraction is a formal
identity on permitted subspace/actual leading substitutions,
not an approximation. A removed tuple cannot reappear:
triangular shear terms only have strictly lower tuples.
Zero-degree pair choices each cost at most the finite factor
above; bounded tuple count => total selection logarithm
polynomial higher data, independent of raw tensor magnitude.
Positive-degree exact matching needs no path selection once
full-path warm threshold chosen. Source cold detection may
still select a path fraction to obtain each sharp polynomial,
but this selection does not multiply final width loss or
persistently restrict objective domain. Keep these distinctions.

Consequently, conditional on obtaining the actual sharp
refinement polynomials by source analytic detection and
simultaneous denominator-good path law, the backward polynomial
tensor loop uses a warm (higher-data only) separation minimum
at node j and produces original input slow norm times
structural factors plus rational denominator bound independent
of current cold Q_j and unrestricted numerators. This removes
the otherwise dangerous same-layer width factor from this
algebraic step. It does not establish the source analytic
candidate-major existence, chosen sampler path probability,
rank test retesting or complete C8 theorem.

verify.py binds source objects and runs exact triangular
polynomial expansion with huge integer predictors, coefficient
deletion, rational separation/shifted lattice count, inactive
degree extraction and normalization cancellation controls.
Finite tests are not a general Lean proof.
