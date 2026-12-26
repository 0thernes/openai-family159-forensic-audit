# Family159 step-drop: independent lattice-extraction theorem audit

Original OpenAI manuscript, pin 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/02-symbols.tex, prelim:lattice (lines 714–850 approximately).
This is one central independent geometric-number-theory bridge in the
proof of step drop for symbols. It is not an independent proof of the
whole step-drop induction or full Family159 theorem.

## 1. Precise statement and explicit constants

Let T_i>=1 (i=1..n), n,m>=1, T_*=min T_i, R>=1, integer l>=1,
0<delta<=1. Let D_T=diag(T_i), L positive diagonal m×m with first
a entries 1 and remaining entries >=T_*. M lower unitriangular with
identity in its first a×a block. Y an arbitrary real m×n matrix.
No magnitude bound on M or Y. Define the full-rank lattice
 Lambda={(D_T^-1 h,L(Yh-Mr)): h∈Z^n,r∈l^-1 Z^m}.
Suppose >=delta prod T_i bounded lattice vectors of norm <=R
have distinct h-coordinates. Set dmax=n+m and
 C_*=delta^-1[(dmax+2)R]^dmax.
It suffices that
 T_*>max((3R)^(n-1)/delta, C_* l^m).
Then there is a rational subspace K⊂R^a, rational basis of controlled
height, maps S,Rmap:K→R^m with S=M Rmap and horizontal coordinate
identity, ||LS||<=C_*l^k (k=dim K), rational coefficient matrix Rmap
on that basis of common denominator <=C_*l^k (numerators not bounded).
There are k_i∈K, s_i∈R^m, r_i∈Q^m such that
 Ye_i=s_i+M r_i+S(k_i), ||Ls_i||<=C_* l^k/T_i,
and all r_i have common denominator <=l C_*l^k.
Here coefficient heights and common denominators can be rounded upward.
These explicit constants imply the manuscript's exp(poly(p)) bounds
when dimensions and logarithms of inputs have its stated resource bounds.

## 2. Proof: volume and full horizontal rank

Lambda is a lattice because its defining map is an invertible block
triangular real-linear transformation of Z^n×l^-1Z^m. Let Z be the
real span of its norm<=R lattice vectors and Lambda_Z=Lambda∩Z.
Choose d=dim Z independent such vectors; they span a full sublattice
of Lambda_Z and their centered fundamental parallelepiped lies in
ball radius dR/2 by the triangle inequality. Hence covering radius
of Lambda_Z is <=dR/2. If the h-projection lay in a proper hyperplane,
one integer coordinate would be determined by the others, giving
at most (3R)^(n-1) prod T_i/T_* possibilities (since T_i>=1,R>=1).
This contradicts the chosen T_*. Hence Z projects onto R^n.

The Voronoi cell of Lambda_Z has radius <=dR/2. Translate by the
given distinct bounded vectors; cells disjoint up to measure-zero
boundaries, all inside the d-dimensional ball radius (1+d/2)R.
That ball has volume <=[(d+2)R]^d by containment in an orthonormal
cube. Therefore covol(Lambda_Z)<=C_*/prod T_i.

## 3. Exact orthogonal graph identity

Let V=Z∩({0}×R^m), vertical kernel. H, the projection of Lambda_Z
in unscaled h-coordinates, is full-rank subgroup of Z^n of index I.
The kernel lattice Lambda_V=Lambda∩V has rank dim V: represent
projection on an integral basis of Lambda_Z, an integer rank-n matrix,
whose real kernel has a rational and hence integral spanning set.
A basis of H lifts to Lambda_Z; together with a kernel basis these
give a lattice basis by the exact sequence of free abelian groups.

In V-perpendicular vertical coordinates, Z is graph of A:R^n→V^perp
on scaled horizontal coordinates. Basis volume calculation splits
orthogonally into vertical kernel lattice covolume and graph image of
D_T^-1 H (subtract the V component of every lifted basis column;
exterior product unchanged). Exact formula:
 covol(Lambda_Z)=covol(Lambda_V)*(I/prod T_i)*E_A,
 E_A=sqrt(det(Id+A^* A)).
Every graph singular value >=1, hence both ||(Id,A)||<=E_A and E_A>=1.
Consequently
 covol(Lambda_V) I E_A <= C_*.

## 4. Greedy pivot rigidity despite unbounded M

Write a vertical lattice basis as columns L M R_b, where
R_b∈l^-1 Z^{m×k}, k=dim V. Signs do not matter. Scan rows of R_b
in order, keeping a row iff it raises rank; let J be k pivot rows.
Every earlier nonpivot row is in span of prior pivot rows. Since M is
lower unitriangular, each transformed pivot row equals original plus
linear combination of *earlier* pivot rows. This is a unitriangular
operation on the selected rows, irrespective of coefficient size:
 det(MR_b)_J=det(R_b)_J.
Cauchy-Binet on the Gram determinant gives
 covol(Lambda_V)>=|det(LMR_b)_J|
   = prod_{j∈J} L_j * |det(R_b)_J|
   >= l^-k prod_{j∈J} L_j.
If any pivot is nonhorizontal, covol>=T_* l^-k>C_*,
contradiction. Hence all pivots among first a rows, horizontal
projection injective on V, and covol>=l^-k.
Together with previous product,
 I,E_A<=C_*l^k and covol(Lambda_V)<=C_*.

Let H_b be the horizontal rows of R_b; these are also horizontal
rows of LMR_b exactly (first a block of M is identity). K=image(H_b)
is rational, dimension k. Every maximal minor of H_b has absolute
value<=covol(Lambda_V)<=C_* and denominator divides l^k.
Choose nonzero minor rows J0. B_K=H_b(H_b)_{J0}^-1 is a basis
with controlled rational height by Cramer's rule (ratios of such
minors); no bound on individual original basis-column sizes is needed.

The unique graph lift from K to V has horizontal identity and
volume expansion covol(Lambda_V)/covol(H_b Z^k)<=C_*l^k.
All its singular values >=1 so operator norm <=C_*l^k.
Write graph lift as L S, and define
 Rmap(B_K u)=R_b (H_b)_{J0}^-1 u.
Then S=M Rmap, with first a coordinate identity. Its matrix on B_K
has common denominator dividing nonzero integer det(l(H_b)_{J0});
this is <=C_*l^k in absolute value, because l R_b is integral and
l(H_b)_{J0} inverse has adjugate numerator. Rational numerators may
be unbounded; that is permitted and essential.

Finally I Z^n⊆H (finite quotient of order I). Lift I e_i to
Lambda_Z, divide by I. The resulting lattice-rational vector has
first coordinate e_i/T_i and vertical L(Y e_i-Mr_i) with
r_i∈(lI)^-1 Z^m. Its orthogonal-to-V graph component has norm
<=E_A/T_i. The remaining vertical component lies in V, hence equals
LS(k_i). Denote vertical graph part by Ls_i. This gives the exact
decomposition and common denominator lI. For k=0 use empty bases
and covolume1. This proves the original lattice-extraction statement.

## 5. Exact countercontrols showing hypotheses matter

If the vertical weights are not large: n=m=1,a=0,l=1,L=M=1,
Y=alpha (fixed irrational). For every integer T, h=0..T and
r=nearest integer to alpha h give >=T bounded vectors, e.g. R=2,
delta=1. Since K=0, the claimed derivative conclusion would require
alpha=s+rational with denominator bounded independently of T and
|s|<=C/T. For any fixed denominator bound, the distance from fixed
irrational alpha to that finite-denominator rational set is positive
(only finitely many near alpha), contradiction as T→∞. Thus L_j>=T_*
is essential.

If lower-unitriangularity is relaxed even to invertibility:
n=m=1,a=0,l=1,L=T,M=1/T,Y=alpha/T. Same lattice coordinates and
same bounded h/r witnesses. Conclusion after multiplying by T would
again force alpha arbitrarily close to rationals of bounded
denominator, contradiction. The manuscript retains both hypotheses,
so these are falsifiers of weakened interfaces, not refutations of
its lemma.

Positive exact family with unbounded entries: n=1,m=2,a=1,l=1,
L=diag(1,T), M=[[1,0],[U,1]] with arbitrary integer U, and
Y=(theta,1/T²)^T. For h=0..T take r=(nearest integer theta h,
-U nearest integer theta h), giving residual (theta h-round,h/T²).
Scaled vectors have norm <=2; count T+1. Vertical pivot basis (1,-U)
gives K=R, Rmap(k)=(k,-Uk), LS(k)=(k,0), rational denominator1
although numerator U can be arbitrarily large. Coordinate derivative
s=(0,1/T²), r=0, k=theta gives ||Ls||=1/T. This realizes the
claimed independence from matrix coefficients directly.

## 6. Exact source consequence and boundary

This is the quantitative coordinate-derivative recovery ingredient in
prelim:step-drop (02-symbols.tex:666 ff.). The source subsequently
applies it to the adjoint matrix of a common graded fast subgroup,
where the lower unitriangular structure comes from nilpotent grading.
The extraction theorem above is independently valid under its exact
hypotheses. It neither proves that the particular shifts produce
all required lattice witnesses in that step-drop argument nor proves
the subsequent grade-by-grade stripping and top annihilation.

Combined with the earlier weighted translation potential and
normalized major recovery packets, this closes another concrete
analytic-algebraic interface needed for the manuscript's
width-independent major increment. Full single-log theorem still
requires the actual niltest square normalization, common fast
subgroup induction, sampler/detection, active/passive replacement
and macro extraction. No Lean build performed, no full theorem claim.

Exact finite controls verify greedy pivot invariance under large
lower-unitriangular entries, Gram determinant covolume identity,
denominator bounds for normalized rational bases, and positive
anisotropic lattice witnesses.
