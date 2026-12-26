# Family159 — independent kernel-column real-minor cutoff

Scope: original source commit 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/06-cube.tex, kernel-covers (lines 611–695) and scalar cube
parameter law (coordinatewise slices and residue restrictions). This is
a direct improvement of the *proof estimate* for the real-minor event,
not a new density bound or a completed manuscript theorem. The integer
cokernel and later normalization/return gates remain separate.

## 1. Independent columns, not independent entries

Fix q>=1; let V_1,...,V_q be independent real q-vectors, possibly with
different distributions, supported in [-R,R]^q, R>=1, with Lebesgue
densities <=K>=1. No coordinate independence is assumed. This is the
appropriate hypothesis for the cube source: each column's difference
vector shares one root coordinate and the scalar cube domain is a
coupled polytope. The difference marginal density is bounded by its
joint root/difference density times the length of the containing root
interval. Independence across kernel axes is explicitly part of the
source law before full-rank or subsequent event selection. Restricting
to coordinatewise slices and residues of bounded inverse mass preserves
it. Arbitrary joint restrictions need not.

For every deterministic (j-1)-dimensional linear subspace W, the volume
of the intersection of [-R,R]^q with distance-to-W <=t is at most
(2 sqrt(q) R)^(j-1) (2t)^(q-j+1): rotate orthogonal coordinates and
contain the parallel and perpendicular components by rectangular boxes.
Choose C=K (2qR)^q 2^q, enlarging R to an integer if desired. Then for
0<t<=1 and D_j=distance(V_j,span(V_1,...,V_{j-1})), conditionally on
any independent previously revealed full-rank columns,

    Pr(D_j<=t | previous) <= C t^(q-j+1).

Rank deficiency has probability zero, inductively. The same upper
bound C t in the final row holds for t>=1 by trivial probability <=1.

For j<q, layer cake gives
    E(D_j^-1 | previous) <= 1+C/(q-j).
Indeed integrate Pr(D_j^-1>s) for s>=1 and use the trivial bound 1
below 1. Successive conditional expectation bounds the expected product
of the first q-1 inverse distances by P=product_{k=1}^{q-1}(1+C/k).
Gram-Schmidt gives |det(V_1,...,V_q)|=product D_j. Conditioning on the
first q-1 columns and using the final-row linear tube estimate therefore
proves the explicit linear small-ball bound

    Pr(|det|<=eps) <= C P eps <= C(1+C)^(q-1) eps.

This proof includes q=1 by the empty product convention. Crucially,
using E(D_q^-1) would be invalid (the last codimension is one); instead
condition on that final row. The bound is uniform in heterogeneous
column laws, as long as their support/density budgets are uniform.

## 2. Exact discrete conditional law without a continuum limit theorem

For each independent grid column Z_j in Z^q, suppose Z_j/L is supported
in [-R,R]^q and max atom mass <=K_0 L^-q. This follows from a scalar
cube root/difference atom bound <=K' L^-(q+1) by counting at most
(2R+1)L integer root positions; on a prescribed residue grid the
bounded modulus and inverse slice mass are absorbed in K'. The source
count is applicable to retained pre-relative slices, not arbitrarily
tiny slices. A sufficient explicit count is that the scalar cube
grid domain contains a coordinate box of side at least delta L,
with each coordinate restricted to a specified residue modulo M;
for L>=4M/delta this guarantees >=(delta L/(2M))^(q+1) points,
hence K' <= (2M/delta)^(q+1) for its uniform law. A smooth weighted
law with bounded weight / positive mass is handled by the same ratio.
General pre-bounded-density source grid laws follow by their actual
point mass bound; no claim that arbitrary coupled cutoffs have such a
box.

Independently jitter each normalized grid vector by U_j uniform on
[-1/(2L),1/(2L))^q. Distinct integer lattice cubes are disjoint, even
on the residue-restricted grid. Thus V_j=Z_j/L+U_j has density <=K_0,
support [-R-1,R+1]^q, and independent columns. No regularity of the
boundary or coordinatewise conditional law within one vector is used.

Telescoping determinants one column at a time and applying Hadamard,
    abs(det(V)-det(Z/L)) <= q*(sqrt(q)/(2L))*(sqrt(q)(R+1))^(q-1)
                          <= H/L,
    H=q^(q+1)*(R+1)^(q-1).
This includes q=1 and uses only norm bounds. Hence for the exact
discrete event, including the singular matrices,
    Pr(|det Z| <= eps L^q) <= C'(1+C')^(q-1)*(eps+H/L),
where C'=K_0(2q(R+1))^q 2^q.
This bound uses a coupling on the actual grid, not approximation by a
smooth surrogate. If the actual source denominator is M or a multiple,
it is already in K_0, not incorrectly in the independence assumption.

For J>=q independent columns, take floor(J/q) disjoint groups of size
q. The event that EVERY q-minor is <=eps L^q is contained in the
intersection that each selected group has small determinant. Hence its
probability is at most

    min(1,C'(1+C')^(q-1)*(eps+H/L))^floor(J/q).

Union with the source integer cokernel bad event as stated there; do
not apply independence after conditioning on full rank or denominator.
For desired real-minor failure <=eta, it suffices e.g. to choose
B>=2C'(1+C')^(q-1)/eta and L>=HB, so eps=B^-1. One can instead use the
disjoint-group power to lower cutoff; this is optional. All q fixed
and C',H pre-log bounded from the original bounded inverse cube mass
and modulus. q=0 uses empty minor 1 and no exceptional event.

The source pivot polynomial-sublevel argument elsewhere for product
blocks is a different problem: disjoint kernel-column linearity does
not establish a linear cutoff for those nonlinear determinants.
Neither does this estimate establish a quantitative improvement of
the total rate, since later inverse pivot costs, integer masks, and
all outer budgets still have to be joined.

## 3. Independent checks

verify.py binds the exact source blob and exhaustively checks integer
cube determinant counts and jitter determinant perturbation using
scaled integer coordinates; negative control shows full coordinate
marginals alone cannot guarantee a nonsingular matrix. Controls
illustrate the algebra, not substitute for the analytic proof.
