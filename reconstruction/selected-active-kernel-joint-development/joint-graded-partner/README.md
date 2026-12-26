# Family159: exact joint graded partner algebra and slice reconciliation

Immutable source 3344da59991ed94f9ba711217b29c1d760badfa6,
sections/06-active.tex lines 206–368 and foundations/02-symbols.tex
prelim:symbol-splitting. This packet closes the algebraic join of
already-detected individual pivot partners. It is conditional on the
actual source-provided positive pathwise pivot tests and step-drop
splittings, not an independent proof that these occur with the required
probability. It adds no separate full theorem claim.

## 1. Setup and rational family space

Let g^0 be a rational filtered Lie algebra of fixed step r, y its
strong marked quotient; split rationally into grades 1,...,r.
The short variable formal family F(g^0) has each grade i a polynomial
coefficient space of degree <=Ci. The bracket grade i+h has degree
<=C(i+h), so this is a finite-dimensional rational filtered algebra.
Evaluation at an integral short label z is a strong filtered
surjection onto g^0: constants give a filtered linear section, not
just a section at the ungraded level. The coefficientwise marked
projection is also strong by the original compatible rational
sections. If projection mixes higher split layers, use a splitting
compatible with pi as specified in the source; arbitrary unrelated
splittings are not a replacement.

Take a fixed finite list of locally obtained partners Q_b of degree r,
pointwise evaluation labels z_b, top frequency rows eta_b on g^0_r
and xi_b on the partner top. Full joint algebra before central quotient:

    A = F(g^0) x product_b g_b
    F = F(y) x product_b g_b
    p = (F(pi), identities).

On the associated graded algebras let R_b be the map evaluating the
family at z_b and selecting only partner b. R_b is surjective in each
grade; its filtered linear section takes a constant family and zero
coordinates of other partners. On the top marking kernel K=ker(p_r),
R_b's family frequency is the linear row l_b=eta_b ev_z_b.
A finite family of significant rows spans a rational linear space on K.
Choose a rational basis of actual rows, and define L0 as their common
kernel inside K. This equals the kernel of all significant rows,
irrespective of which basis is selected. Since degree r is central,
L0 is a rational graded central ideal.

## 2. Bringing pair decompositions to one symbol without common slices

Write S_i(v) for the original degree-i homogeneous logarithmic symbol
of the family and all partners in the retained common long variables.
An affine change v=A w+b replaces the degree-i homogeneous part by
S_i(Aw); b drops out exactly. Specializing an additional variable
removes every monomial containing it from pure degree i in the
remaining variables. Thus *disjoint translated pivot slices* can be
brought to the common long coordinate directions after further
specialization, provided the local slices have the stated axis-aligned
nonzero residue strides. On each retained axis, w=(v-b)/a with
integer nonzero stride a: substitution into its homogeneous part
uses v/a; rational denominators enlarge by at most the product of
strides to power i (a common product over the retained axes suffices),
and normalization of slow coefficients is preserved with the
pre-relative side-size ratio and stride. A bounded number of
coefficient operations per monomial suffices. This does not justify
jointly conditioning the score on all pivot slices; only pure symbol
identities are used. Arbitrary differently oriented slices without
common surviving directions are not covered by this observation.

Let U_b be the actual controlled rational fast graded subalgebra of
the evaluated pair, and suppose the local symbol splitting after
the above coordinate reconciliation is

    R_b(S) = E_b P_b D_b,  P_b in exp(U_b),

with E_b slow, D_b rational and controlled. Use the rational
grade-by-grade linear section of R_b on logarithmic coefficients,
assigning all missing coordinates zero, and exponentiate. Evaluation
and coordinate restriction commute with Lie products because R_b is
a Lie homomorphism. Thus the lifted E_b and D_b give
Etilde_b^-1 S Dtilde_b^-1 in exp(R_b^-1(U_b)). Slow and rational
costs inflate only by fixed rational coordinate matrices; no
homomorphism property of the linear section is required.
Each R_b^-1(U_b) is a rational graded Lie subalgebra.

Now apply source compatible symbol splitting to these pulled-back
subalgebras. For clarity the exact linear step is below; the source
BCH induction gives previous-grade reset ratios in each U_b.
At one grade and coefficient, use the common quotient matrix
Q: V -> direct_sum V/U_b. We have Q(v)=a+b with a slow, b rational.
Let N be an integer matrix annihilating im Q, with row space the
rational annihilator. Choose common denominator D for b.
Then N b=-N a belongs to (1/D) Z^m. At normalized scale T^alpha,
abs(Na) <= ||N||_1 A/T^alpha. If T^alpha>D ||N||_1 A, each component
is strictly smaller than 1/D and hence exactly zero. In positive
degree i every retained monomial has alpha!=0 and sufficiently large
sides; constant grades are not asserted. Therefore a,b each lie in
im Q. A controlled rational section of Q supplies common slow and
rational corrections. Lower-grade BCH reset terms lie in the pulled
back subalgebra by its bracket closure; induction through fixed r
yields single joint splitting with fast part in

    U = intersection_b R_b^-1(U_b).

No accumulation across exponentially many tests: only the basis
pivots are involved. No common detection slice or path-dependent
partner coefficient bound is needed in this linear step.

## 3. Exact top injectivity

Each pair fast top is killed by joint top frequency
eta_b ev_z_b + xi_b partner_b. On U_r intersect K all partner
coordinates vanish; hence every row l_b vanishes and U_r intersect
K subset L0. Conversely L0 is contained in K and annihilates the
rows, but need NOT be contained in U_r: an individual pair fast
algebra may impose further constraints. The proof does not require
this false converse.

Pass to A/L0; fast algebra is image of U (not U/L0 if L0 not
contained). Its marked map to F is well-defined because p(L0)=0.
If a top vector in image U maps to zero, represent by u in U_r:
p(u)=0, hence u in L0, and the class is zero. This proves injectivity
onto its image, exactly active lines 353–362. The quotient-image
kernel formula is ((U_r intersect K)+L0)/L0=0. For no pivots L0=K;
U=A and the same conclusion applies.

## 4. Quantitative control without enumerating all marked subsets

For rational matrices of at most m rows and n columns with numerators
and denominators bounded by H, clear denominators via product of at
most mn denominators, obtaining integer entries <= H^(mn+1).
A nonzero k-square pivot minor has absolute value >=1; determinants
are <= k! H^((mn+1)k). Cramer's rule supplies rational sections,
quotient matrices and nullspace bases with log height polynomial in
m,n,log H. Apply to a single simultaneous stacked matrix of all
pair constraints, so intersection does not use iterative repeated
height exponentiation per partner. Do likewise for annihilator,
L0 and quotient section; finitely many grade operations and source
fixed-degree BCH preserve polynomial log height. Row count,
coefficient dimension, number of grade monomials and pivots are
polynomial in initial dimensions for fixed degree. For N retained
significant row choices, a spanning basis list of length <=dim K
can be encoded by at most sum_{i<=dim K}N^i possibilities, not 2^N.
Labels and payoff choices are part of each row's code, with their
pre-bounded counts; this is exactly the source finite pigeonhole
bound. The pointwise significance *probability* and sampler
uniformity are source hypotheses, not proved here.

The full polynomial-projection correction, slow/rational actual
factors and the field-mesh restoration are separate and treated in
active-marking-field-mesh. The output here is only the top injection
needed to apply that reconstruction. The remaining cold/warm
source-specific return contracts and proper source-wide budget
join are not inferred from this algebraic identity.

## 5. Controls

verify.py checks the source blobs, exact kernel quotient identity in
small finite vector spaces using all ambient subspaces generated by
small samples, and negative controls for assuming L0 subset U or
unrelated pairwise pivot constraints suffice. Finite-field controls
test the universal linear identity; proof itself is over Q.
