# Step drop for symbols: independent derivation of the actual induction

Original manuscript: OpenAI, Quasipolynomial Bounds for Arithmetic
Progressions, immutable commit 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/02-symbols.tex (prelim:step-drop at 666, proof after
prelim:lattice). This supplements the independent lattice extraction,
denominator recovery and real-major recovery packets. It reconstructs
the entire symbol step-drop induction, subject to the standard
finite-dimensional rational nilgroup/lattice/metric coordinate
conventions and polynomial map calculus explicitly used in the
manuscript. It is not a full proof of the 198-page manuscript, nor
a statement that the source Lean lacks these constructions.

## 1. Target and quantitative conventions

A degree-s filtered niltest has bounded complexity at parameter p,
at most p input variables t_i on an integer box of sides T_i,
top vertical character eta of bounded rational height, and
|E F(g(t)Gamma)|>=exp(-p). Its associated graded Lie algebra
n=⊕ n_j has graded brackets [n_i,n_j]⊆n_{i+j}. Symbol X has
(log X)_j homogeneous parameter degree j. Slow symbols have
coefficient bound exp(poly(p)) T^{-alpha}; rational symbols have
common denominator exp(poly(p)), no numerator-size bound.
Desired decomposition X=E P R with E slow, R rational, middle
log P in a graded rational Lie subalgebra W of exp(poly(p)) height
and eta annihilating W_s. T_min may exceed an exp(poly(p)) cutoff
forecast in advance; exponents depend only on s.

All complexity estimates below use fixed s, dimensions and number of
degree<=s monomials polynomial in p. Rational sections and quotient
maps have polynomial logarithmic heights by clearing denominators,
bounding minors and using Cramer's rule. BCH terms at fixed step are
bounded-degree rational polynomials, so fixed-depth compositions
preserve slow normalized coefficients and common denominator bounds.
The number of rational graded subspaces with these bounds is at most
exp(poly(p)): encode a basis by polynomially many rational coordinates
of bounded numerator and denominator. No polynomial orbit coefficient
size is imposed.

## 2. Base case and enough biased overlapping squares

If eta=0 take W=n and E=R=1. For s=1, vector group verticality gives
F(x)=c e(eta(x)), |c|<=exp(p). The product of normalized geometric sums
along coordinates has magnitude >=exp(-2p), so each factor does too.
For nearest integer q_i,
 |eta(a_i)-q_i| <= exp(2p)/(2T_i)
by |sin pi theta|>=2||theta||. Choose rational v of controlled height
with eta(v)=1. Split each symbol coefficient a_i into
(eta(a_i)-q_i)v (slow), q_i v (rational), remaining in ker eta.
This proves s=1 including arbitrary unequal lengths.

For s>1, rescale F to cap one at admissible loss and put rho=|E f|>0,
f(t)=F(g(t)Gamma). For Q_h=Q∩(Q-h) and c_h=E_{Q_h} f(t)overline(f(t+h)),
the exact unweighted mean-square identity is
 rho²=Σ_h |Q_h|/|Q|² c_h.
There are <=2^n |Q| shifts, total weights one. Overlap volume
<tau |Q|, tau=2^{-n-2}rho², contributes at most rho²/4
in absolute value. Discarding |c_h|<rho²/4 costs at most another
rho²/4. Thus >=rho²|Q|/2 distinct shifts remain (each weight<=1/|Q|),
each with |c_h|>=rho²/4 and every side of Q_h >=tau T_i, since all
other side ratios <=1. The shifts satisfy |h_i|<=T_i.
This establishes actual biased square inputs with an exp(-poly(p))
fraction and side losses. The induction budget enlarged to poly(p)
covers their correlations and the shortened lengths.

## 3. Normalized square and exact differential symbol

The horizontal difference g(t+h)g(t)^-1 modulo G_2 is constant:
its degree-1 polynomial dependence cancels. Reduce it modulo the
projected lattice using gamma_h∈Gamma, with controlled rational-grid
horizontal logarithm m_h and a bounded real lift epsilon_h of
the residual horizontal logarithm e_h. Higher coordinates of
gamma_h may be large but do not enter the first-order symbol.
Set d_h(t)=epsilon_h^-1 g(t+h) gamma_h^-1 g(t)^-1.
The pair (normalized shifted path,g(t)) equals (d_h,1)(g,g).
In Lie layer j, relative log d_h has parameter degree <=j-1.
The square filtration is G_j^diag (G_{j+1}×G_{j+1}).
This degree assertion and polynomiality follow from the next
formal dilation argument, rather than a bound on gamma_h coefficients.

Choose rational complements to the lower filtration layers. Let
delta_z act by z^j in layer j; the transported bracket
delta_z[delta_z^-1 x,delta_z^-1 y] is polynomial in z because original
brackets land in layers k>=i+j. At z=0 it is the graded bracket.
P_z(t)=delta_z log g(t/z) is polynomial in z with P_0=log X.
The scaled relative product is
 exp_z(-z e_h+O(z²)) exp_z(P_z(t+zh))
 exp_z(-z m_h+O(z²)) exp_z(-P_z(t)).
At z=0 it is identity. More strongly with shifts and insertions
zero the product is identity for every z. Therefore variations of
the bracket and subleading P_z cancel to first order. The coefficient
of z can be calculated in the graded group over dual numbers:
 exp(-eps e_h) X(t+eps h) exp(-eps m_h) X(t)^-1
 = exp(eps[Y_h(X)-e_h-Ad_X m_h]),
where Y_h(X)=(partial_h X)X^-1 is right logarithmic derivative.
This identity follows by inserting X^-1 X and conjugating the right
insertion; products of two eps terms vanish. It identifies exactly
the parameter degree-(j-1) relative component in original grade j.
The normalized square symbol is thus
 (X_{<=s-1},Y_h(X)-e_h-Ad_X m_h).

Right lattice translation leaves original F coset unchanged.
The new test is F(epsilon_h x)overline(F(y)); left translation by
bounded epsilon_h has controlled Lipschitz norm. It descends modulo
central G_s^diag because vertical characters cancel there; quotient
has step s-1. Relative top copy n_s retains character eta
(the first input's vertical frequency).
Associated graded square is semidirect product of diagonal n_{<=s-1}
with relative copy n_{j+1} in square layer j. Relative bracket vanishes
in that grade because [G_{i+1},G_{j+1}] lands in G_{i+j+2};
diagonal acts by ordinary graded adjoint.

Quantitative rational-coordinate operations here are precisely the
controlled subgroup/quotient and grid constructions of the preliminary
niltest conventions: diagonal, rational lattice intersection, and
central quotient require polynomial-size rational basis computations
at fixed step. The group law uses BCH of bounded degree; the only
potentially large quantities are orbit coefficients, not test metric
or lattice height. We do not silently substitute bounds on orbit
coefficients. For vertical Fourier extraction, central torus convolution
by product Fejer approximate identities gives arbitrary uniform accuracy
exp(-poly(p)): one-dimensional Fejer tail at distance a is O(1/(Ma)),
and choosing cutoff polynomial in d*Lip/error suffices by splitting
near/far; tensor product error bounded by summing d coordinate
errors. At polynomial dimension d this has exp(poly(p)) many modes,
bounded heights. A specified character on a subtorus is preserved
by Fourier projection since central translations commute.
Thus one top mode of the biased square keeps correlation
exp(-poly(p)) and restricts to eta on relative n_s.

## 4. Common fast subgroup and exact derivative comparison

Apply the step-(s-1) induction hypothesis to that mode for each
retained shift. Pigeonhole a common graded rational fast subgroup
tilde U among the exp(poly(p)) possibilities; still exp(-poly(p))
fraction of shifts. Let U its diagonal projection extended by
U_s=n_s, V_j its relative kernel in original layer j (V_1=0).
Then eta(V_s)=0 and [U_i,V_j]⊂V_{i+j}, because the semidirect
kernel is abelian and normal in the subgroup; brackets with any
chosen diagonal lift give this action. Both spaces rational controlled.

Fix diagonal outside factors A,D from one shift, writing other
diagonal splittings X=A_h B_h D_h through s-1. Compatible splitting
puts A^-1 A_h and D_h D^-1 into U: indeed log of
E^-1 E' (slow) and R'R^-1 (rational) in first layer have sum in U,
hence both belong to U by positive-degree coefficient separation.
Induct upward: all lower BCH brackets already in U, so current
slow+rational coefficients separately belong to U. This works because
the symbol coefficients in layer j have parameter degree j>=1,
never an unseparable constant. Use controlled rational graded
sections of tilde U→U to lift the required relative corrections.
Concretely if L lifts A_h^-1 A and R lifts D D_h^-1, replace the
three square factors by A_h^sq L, L^-1 B_h^sq R^-1, R D_h^sq.
They retain slow, fast and rational classes; middle diagonal is
B=A^-1 X D^-1 for every shift. Extend A,D by zero top logarithmic
coordinates to original group; B∈U including the whole top layer.

In relative-then-diagonal coordinates (y,X), multiplication is
(y+Ad_X z,XZ). Two fast relative coordinates with same B differ
in kernel V, so write their common class Z_B. With relative outside
coordinates u_h,v_h, square comparison yields
 Y_h(X)-e_h-Ad_X m_h = u_h+Ad_A Z_B+Ad_AB v_h mod V.
Substitute exact product rule
 Y_h(ABD)=Y_h(A)+Ad_A Y_h(B)+Ad_AB Y_h(D).
Multiplication by Ad_A^-1 gives exactly
 Y_h(B)=s_h+Ad_B r_h+Z_B mod V,
 s_h=Ad_A^-1(e_h+u_h-Y_h(A)),
 r_h=v_h+Ad_D m_h-Y_h(D).
Slow s_h coefficient in grade j, degree j-1, is bounded by
exp(poly(p))T^-alpha: differentiate A and multiply by h_i<=T_i,
offsetting the extra inverse T_i. Conjugation by slow normalized
coefficients preserves this bound. Rational r_h denominators are
controlled since h integral, all rational factors common denominator
bounded, and BCH degree fixed. Pigeonhole one common denominator
(l <=exp(poly(p))), subtract one retained shift from all others.
Z_B cancels, distinct h differences remain many and bounded by 2T_i.

## 5. Use of lattice extraction: hypotheses explicitly matched

Let Mspace be direct sum of coefficient spaces for original grade j,
parameter degree j-1, in quotient n_j/V_j. Its dimension polynomial
at fixed s. Ad_B gives real linear operator M on coefficient arrays,
block lower unitriangular by Lie layer, identity horizontal first
block (conjugation only adds higher brackets). It is well-defined
mod V because B∈U and [U,V]⊂V. No magnitude bound on M.
Y:h↦Y_h(B) is linear. L_T multiplies coefficient t^alpha by T^alpha;
horizontal scales one, all others >=T_min. The subtracted equalities
give exactly the bounded lattice vectors (D_T^-1 h,L_T(Yh-Mr)).
Our independently proved lattice lemma applies with all hypothesis
matches, choosing T_min beyond the explicit polynomial-log threshold.
Obtain K⊂n_1 rational, and S,R on K, coordinate derivative system:
 S=Ad_B R mod V, S(k)_1=R(k)_1=k,
 ||L_T S(k)||<=C|k|,
 Y_i(B)=s_i+Ad_B r_i+S(k_i) mod V,
 ||L_T s_i||<=C/T_i,
 R on controlled basis and r_i have bounded common denominator.
k_i need not be rational. This completes the transfer from many
biased shifted derivatives to every coordinate derivative at actual
unequal lengths. No generic inverse-norm assumption.

## 6. Final stripping induction, exact transformed system

Define target W_1={v∈K∩U_1 : [v,K]⊂V_2};
W_j=U_j∩V_j for j>=2. It is rational graded Lie subalgebra:
[W1,W1] in U2∩V2 by definition; other brackets by [U,V].
eta(W_s)=0.

If B=a B' b with a slow and b rational, both in U, product rule
and direct cancellation give transformed system
 S'=Ad_(a^-1) S, R'=Ad_b R,
 s'_i=Ad_(a^-1)(s_i-Y_i(a)),
 r'_i=Ad_b r_i-Y_i(b).
Then S'=Ad_B' R' and the derivative identity holds with unchanged k_i.
Horizontal identities and bounds persist by graded algebra and
normalized coefficient multiplication. Absorption
 s_i←s_i-S(k_s), r_i←r_i-R(k_r), k_i←k_i+k_s+k_r
is exact because Ad_B R=S. Bounds persist if k_s is slow at
scale 1/T_i and k_r has bounded denominator.

First write P1=(log B)_1, whose t_i coefficient lies in U1 and equals
s_i,1+r_i,1+k_i. Separate the slow and rational parts modulo U1+K
(at scale T_i) and use controlled rational sections to split each
into U1 and K components. Absorb K components and remove U1
components via layer-one slow/rational exponentials. Then P1∈U1∩K
and s_i,1=r_i,1=0; all in quotient by V (V1=0).

Process j=2..s. At stage start assume
 P_d∈U_d∩V_d for 2<=d<j,
 [P_d,K]⊂V_{d+1} for 1<=d<=j-2,
 S_d=R_d=0 mod V_d for 2<=d<j,
 s_i,d=r_i,d=0 mod V_d for 1<=d<j.
Expand S=exp(ad P)R in grade j. Lower relative R components
vanish modulo V, and nested brackets whose innermost bracket with K
uses P_d for d<=j-2 lie in V by induction, all outer brackets
preserve V. Thus exactly
 [P_{j-1},k]=S_j(k)-R_j(k) mod V_j.
On controlled rational basis k_b of K define
 Q_j:E→⊕ n_j/V_j by v↦([v,k_b])_b,
 E=U_{j-1}∩V_{j-1} or U1∩K if j=2.
Coefficient arrays of degree j-1 are positive-degree and their
slow and rational differences belong to image Q_j(E). Separation
modulo this rational image places both individually in it.
Lift them jointly by a controlled rational section:
 Q_j(a_{j-1})=S_j, Q_j(b_{j-1})=-R_j.
Remove exp(a_{j-1}) left and exp(b_{j-1}) right. In grade j,
 S'_j=S_j-[a_{j-1},k]=0,
 R'_j=R_j+[b_{j-1},k]=0, and
 P'_{j-1}=P_{j-1}-a_{j-1}-b_{j-1} so [P'_{j-1},K]⊂V_j.
Lower conditions unchanged. For j=2 the new horizontal s,r
derivative terms lie in K and can be absorbed; S_j,R_j already
zero so this does not change their vanishing. For j>2 the new
lower-layer terms lie in V_{j-1}, hence vanish in quotient.

Right log derivative Y_i(B) is finite sum of nested brackets
of P and partial_iP, with first term partial_iP. In grade j every
nonleading term whose derivative lies in lower grade>=2 vanishes
mod V (partial_iP_d in V_d). For derivative in grade1 it lies in
K and innermost bracket has P_d with d<=j-1, now bracket-annihilated
mod V. Outer brackets preserve V. Therefore
 Y_i(B)_j=partial_i P_j mod V_j.
Similarly Ad_B r_i has no other grade-j terms because all lower
r_i grades vanish modulo V. As S_j=0 the derivative identity
reduces to partial_iP_j=s_i,j+r_i,j mod V_j.

For each degree-j monomial t^beta choose i with beta_i>0.
Divide corresponding derivative coefficient by beta_i (integer<=s).
Its slow bound C T^{-(beta-e_i)}/T_i=C T^-beta, rational
denominator increases by at most fixed s. Separate modulo U_j+V_j
and lift both coefficient arrays to U_j by bounded rational section.
Remove their layer-j exponential factors, yielding P_j∈U_j∩V_j.
The reduced derivative identity then s_i,j+r_i,j=0 in quotient;
separation at positive scale T_i T^alpha yields their individual
vanishing. (Here j>=2, but even degree-zero derivative t^alpha
would retain the extra T_i scale.) This completes stage j.
The final P lies in W, including [P1,K]⊂V2 established at j=2.
Only s stages, fixed-degree BCH operations and joint rational
linear sections are used. Outside slow/rational factors combine
with initial A,D under bounded-depth product closure.

This reconstructs the actual step-drop induction from the original
TeX, not merely its theorem statement. There is no identified
algebraic/covolume error in these steps. The quantitative nilgroup
coordinate conventions and quotient Lipschitz/height assertions
are the precise external structural prerequisites used above;
the later sampler and chart major-refinement conclusions are not
automatic from step drop alone. In particular this does not close
passive/active replacement or extraction and does not establish the
full single-log density theorem.

Finite exact symbolic controls test the differential square identity
over dual numbers, product-rule transformation, two-layer stripping
signs and residual potential, and exact mean-square overlap identity.
These are controls of the written analytic argument, not an
end-to-end Lean proof. Original source object identity is pinned.
