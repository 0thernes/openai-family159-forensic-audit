# Elementary quantitative scalar step drop on anisotropic boxes

Independent analytic replacement for the *scalar* application of source `prelim:step-drop` (`foundations/02-symbols.tex`, pin 3344da59991ed94f9ba711217b29c1d760badfa6) to `sampling:analytic-removal`, `foundations/05-constrained.tex` lines 532–551. It proves that entire scalar B0 gate directly, with explicit (very nonoptimized) fixed-degree constants. It does not prove general nilpotent niltest step drop used elsewhere in C1, nor the stronger single-log result or a Lean theorem. All distances ||·|| below on scalars are to nearest integer. The only standard inequalities used are finite Cauchy-Schwarz and the geometric-series bound.

## 1. Dense multiples lemma

Let 0<τ≤1, Q=ceil(2/τ), integer U≥12Q/τ, 0≤ε≤τ/32. Suppose at least τ(2U+1) integers x in [-U,U] satisfy ||θ x||≤ε. Then some integer 1≤q≤Q satisfies

 ||q θ||≤12Q ε/(τ U).

Proof: number g of good integers obeys g−1≥τ U since τ U≥1, so two consecutive good integers have a positive gap q≤2U/(g−1)≤2/τ. Put β=||qθ||≤2ε, by triangle inequality. If β=0, done. Otherwise on each residue class mod q, unwrapped values θx form an arithmetic progression modulo integers with step +β or −β, length at most floor(2U/q)+1. The unwrapped range length ≤(2U/q)β. Its ε-neighborhood meets at most 2Uβ/q+3 integer centers (interval length plus one; ε≤1/32). Each such window contains at most 2ε/β+1 points. Sum over q residues gives g≤(2Uβ+3q)(2ε/β+1)≤8Uε+6qε/β+3q. The first and last terms each ≤τ U/4, using β≤2ε, ε≤τ/32 and U≥12Q/τ. Since g≥τ U, obtain τ U/2≤6qε/β and β≤12qε/(τ U)≤12Qε/(τ U). No numerator or Diophantine premise. If ε=0 the first selected gap already gives β=0.

## 2. Dense products lemma

For d≥1, τ_0=τ in (0,1], define for i=0,...,d−1:

 Q_i=ceil(4/τ_i), E_i=24Q_i/τ_i, τ_(i+1)=τ_i/(2Q_i).

Suppose integer sides U_i≥E_(i−1) (i=1,...,d), ε≤τ_(d−1)/64, and at least τ fraction of tuples uniform in ∏[-U_i,U_i] satisfy ||θ∏x_i||≤ε. Then some integer q with 1≤q≤∏Q_i satisfies

 ||q θ|| ≤ ε ∏ E_i / ∏U_i.

Proof: fiber over all but first coordinate. At least τ_i/2 fraction of remaining tuples have good-fiber density ≥τ_i/2 (else overall average <τ_i). Apply §1 with density τ_i/2 and U_(i+1); obtain per-fiber q≤Q_i and shrunk error factor E_i/U_(i+1). Pigeonhole q fixed on ≥τ_i/(2Q_i)=τ_(i+1) fraction of remaining tuples. Multiply θ by that common q. Iterate, with current ε nonincreasing because U_(i+1)≥E_i, hence remains ≤τ_(d−1)/64≤τ_i/64. Last stage has no remaining variables; positive density forces its unique empty tuple good. Thus accumulated q product satisfies asserted estimate. The q may vary between stages but is fixed for the retained subfamily each time. Negative x and x=0 allowed; density hypothesis + large widths make zero fibers harmless. For d=0 use q=1 and empty products, provided the single scalar inequality itself holds.

## 3. Scalar polynomial top-coefficient theorem, all sides tracked

Let integer h≥1 fixed, n≥1, δ∈(0,1], actual integer sides T_j≥1, and real polynomial P∈R[x_1,...,x_n] of total degree ≤h. Suppose

 |E_(x∈∏[0,T_j−1]) e(P(x))|≥δ, e(y)=exp(2πiy).

Write P^top=∑_(|α|=h) a_α x^α. We prove an exact split P^top=E+R into homogeneous real E with |coeff E_α|≤B/T^α and homogeneous rational R with a *common* denominator ≤B, given all T_j≥B, for explicit B below. No ratio of side lengths occurs; lower-degree coefficients unrestricted. All α treated independently then denominators multiplied once.

For h=1 the mean factors into geometric sums. Each has modulus ≥δ, and geometric-series bound |E_(x<T) e(cx)|≤min(1,(2T||c||)^−1) gives ||a_j||≤1/(2δ T_j). Use integer nearest numerators for R (denominator1), B=ceil(1/δ)+1.

For h≥2 define d=h−1, β=(δ/2)^(2^d), τ=β/(2·3^d); Q_i,E_i,τ_i as §2 from this τ and d. Let Emax=max_i E_i, Qprod=∏Q_i, Eprod=∏E_i. Put M=binom(n+h−1,h),

 B_side=max(ceil(16h Emax/δ), ceil(64/(β τ_(d−1))), 2),
 B_err=ceil(β^-1 Eprod (16h/δ)^d),
 B_den=(h! Qprod)^M,
 B=max(B_side,B_err,B_den).

These explicit bounds depend on n,h,δ but not on P or anisotropy.

Fix α with |α|=h. Pick j with α_j≥1. List d axes r_i so each coordinate k appears α_k−1_(k=j) times. Put U_i=floor(δ T_(r_i)/(8h)), which is ≥δ T_(r_i)/(16h) and ≥E_(i−1) whenever T≥B_side. Take independent integer shifts w_i uniform in [0,U_i−1] along axes r_i. The unweighted uniform box law changes in L1 by ≤2∑w_i/T_(r_i)≤δ d/(4h)<δ/4 under every shift sum: for one coordinate uniform interval shift, L1=2 min(1,shift/T); telescope, including repeated axes. Hence average over x,w of e(P(x+∑w_i e_(r_i))) has modulus ≥δ−δ/4≥δ/2.

Apply Cauchy–Schwarz d times, retaining x as part of the outer probability space and duplicating one independent w_i at each step. Precisely after step i the averaged product consists of the multiplicative 2^i difference of phase for paired w_1,w'_1,...,w_i,w'_i, with remaining w_{i+1},...,w_d single. Square its expectation, CS in all variables except w_{i+1}, then expand independent pair. Each resulting expectation is real nonnegative (conditional square). Induction yields final phase average ≥β. The d-fold ordinary polynomial difference, degree≤1 in x, has coefficient of x_j precisely θ∏(w_i−w'_i), θ=α! a_α. Indeed degree<h contributes only constant or zero; for degree h, top linear coefficient via one derivative per r_i can hit x_j only when original multiindex α equals e_j+multiset(r_i). The multinomial factor is α!=∏α_k!, including repeated axes. Other linear coefficients and constant may depend on pairs; no estimate needed. Bound the absolute mean in x by min(1,1/(2T_j||θ∏u_i||)) by product geometric sums, u_i=w_i−w'_i. Therefore under independent differences at least β/2 probability has ||θ∏u_i||≤1/(β T_j): otherwise the mean bound ≤β/2, and positive β forces event probability ≥β/2 (since cap1). Every u_i distribution supported on [−U_i,U_i] has point mass≤1/U_i, which is ≤3/(2U_i+1) times uniform integer mass. Product domination gives at least τ fraction of uniform independent u_i∈[-U_i,U_i] satisfy that modular condition.

We have ε=1/(β T_j)≤τ_(d−1)/64 from B_side, and every U_i≥E_(i−1). Apply §2: integer q_α≤Qprod with

 ||q_α α! a_α|| ≤ (β T_j)^−1 Eprod / ∏U_i ≤ β^-1 Eprod (16h/δ)^d / T^α.

Let rational R_α be nearest numerator divided by q_α α!, then |a_α−R_α|≤B_err/T^α (we dropped denominator≥1), and each denominator ≤h!Qprod. Common lcm divides product of M denominators ≤B_den. This proves exact homogeneous split.

Fixed degree logarithmic resource: log(1/τ)=O_h(1+log1/δ); Q_i≤5/τ_i and τ_(i+1)≥τ_i²/10, so by fixed d steps each log(1/τ_i), log Q_i, log E_i = O_h(1+log1/δ). Consequently log B≤O_h((1+n)^h (1+log1/δ)), or bound directly by formulas. No unbounded sequence of polynomial budget changes; M enters only as multiplicative log denominator. In particular for n≤p and δ≥e^-p, B≤exp(poly_h(p)), precisely required source scalar version of B0.

## 4. Application to source high-rank removal

The phase at lines 523–545 of `sampling:analytic-removal` is scalar polynomial in 2hn variables on the actual product box of paired shifts, homogeneous degree h and bias ≥(δ/2)^(2^h). In source they apply general `prelim:step-drop` with ambient G=R, Γ=Z, filtration G_1=...=G_h=R and nonzero unit-frequency character, fast algebra necessarily zero. The elementary theorem above directly replaces that invocation: take n'=2hn, δ'=(δ/2)^(2^h), T' repeated U_j, B0=max formulas with n',h,δ'. Then restricted identity z'_i=0 and z_i=z restores anisotropic slow coefficient and denominator via the exact integer row constants in `fourier-removal-explicit` (B0 no longer an imported full niltest step-drop here). Also handles its no-site scalar character and any real ordinary polynomial phase of fixed degree and positive box bias. Arbitrary nilsequence test F not equal to a scalar exponential is not covered; nonabelian step-drop, vertical character on central torus with nonabelian base, detection inverse theorem and full stronger theorem still separate. This is a genuine independently written proof of the complete scalar B0 sub-contract, not a proof of the general upstream lemma.

## 5. Exact replay and evidence status

`verify.py` reads exact immutable manuscript blobs, then carries out 1,383 exact integer/Fraction controls: 400 dense-multiple instances, 340 nonzero-perturbation progression-window counts, a negative control dropping density, 12 dense-product modular counts with growing sides (analytic parity count), 30 schedule checks, 300 arbitrary competing-coefficient anisotropic mixed differences and 300 width restoration inequalities. This is not a numerical test of all polynomial exponential sums nor a Lean proof; the analytic argument in §§1–4 establishes that scope. Independent written review requested. No canonical source edits or heavy builds.
