# Family159 recurrence gap: retained triangular geometry versus ordinary AP reset

Independent source-linked comparison, sharp scoped reset obstruction and conditional outer-arithmetic refinement. Not a new proof of Erdős #3, not a refutation of the manuscript, not a complete new Lean quantitative bound, and not Erdős #160. The selected #3 reciprocal-divergence theorem and upstream Lean proof are separate from this packet.

All named edges read from immutable OpenAI commit 3344da59991ed94f9ba711217b29c1d760badfa6. Exact Git blob and SHA256 pins for 12 relevant sources in result.json. No upstream files modified. Prior independent manuscript map and reciprocal-sum bridge credited.

## 1. Manuscript recurrence (audit of the OUTER implication)

Theorem ap:increment in sections/01-setup.tex assumes AP-free input plus two-box density certificate E(f Bminus)>a E(Bplus), and returns certificate with threshold (1+eta)a, retaining determining equations through exact integer reparameterizations. Fixed weights D, dimension rule d_i'=d_i+at most d0+P_i(p,d_{>i}), width log rule Q_i'=Q_i+at most P'_i(p,all dimension forecasts,Q_{>i}); crucial exclusion of Q_i and lower Q's from additive width loss. Root slice cost and side cutoff polynomial in p, dimensions and all Q's. Section08 ap:iteration:dimensions proves within-round bound H_D=d_D, H_i=d_i+H_(i+1)^2 with at most H_i cuts and exports H_i², then output d_i'<=d_i+d0+H_(i+1)^2 (higher exports still triangular if relabeled). Root compression retains exact old determining variables, not a plain one-dimensional AP reset.

Let T=ceil((p+1)/ln(1+eta)) rounds, density a>=exp(-p). Given fixed D and nondecreasing dominating polynomials, define downward B_D=d_D(0)+T P_D(p), B_i=d_i(0)+T P_i(p,B_{>i}), where d0 absorbed. Downward induction bounds all d_i(t) for t<=T: each addition <= fixed P_i(p,B_{>i}), sum at most T times. Every B_i polynomial in p since D fixed. Choose one polynomial d_* bound on dimensions and within-round counts before precision. Similarly V_D=Q_D(0)+T R_D(p,d_*), V_i=Q_i(0)+T R_i(p,d_*,V_{>i}) bound all Q_i(t); polynomial for fixed D. Given root slice loss S(p,d_*,V) and required root-side log cutoff C(p,d_*,V), both polynomial, initial log side >=C+T S is enough for every round. Each update retains >= required log side by subtracting at most S. Density threshold after T increments exceeds1, incompatible with f Bminus<=Bplus and strict certificate.

Thus, conditional on actual triangular increment hypotheses, ordinary interval start yields log N <= polynomial(p) for nonempty progression-free set, hence alpha<=constant exp(-c(log N)^epsilon). This is sound outer recurrence; it does NOT independently verify deep analytic increment, warm/cold dependency claims or preparation/ascent/compression prerequisites. A polynomial bound on all current Q_i, where current Q_i feeds itself, would not suffice (e.g. x'=x+x² starting x>=2 iterates squaring). Strictly triangular additive dependence is essential.

## 2. Exact Lean reset chain: different invariant

Pinned source:
- Polynomial/PolynomialPatchDensityIncrement.lean: polynomial_patch_density_increment: patch rank d, degree s, target T with T^((2p)^s(d+1)^(2s²))<=N, appropriate Lip/score cost. Returns ordinary AP with length>=T and elevated mean. Here source p is fixed structural exponent, not densityParameter p.
- Polynomial/PolynomialProductReset.lean: quantitative_polynomial_patch_reset: writes Q=P(d+1)^(2s²), requires T^Q<=N and C(d+1)(Lip+1)<=sigma T.
- Polynomial/SlicedPolynomialPatchReset.lean: logarithmic_polynomial_patch_reset takes T roughly exp(log N/(2Q)); sliced variant composes initial slice log M>=log N-U paying half room, yields len>=exp(log N/(4Q)).
- Dynamics/ResourceControlledPatchReset.lean: resource_controlled_patch_reset expresses loss as loglog len>=loglog N−[log(4P)+2s² R], R>=log(d+1).
- Sampling/ScoredPatchDensityStep.lean gains density and decreases densityParameter p=max(2,ln(2/alpha)) by at least log gain subject to room.
- Estimates/UniformRelativePatchSource.lean: subquadratic_patch_descent, SubquadraticPatchSource, quantitative_density_of_patch_source, and actual uniform relative lifting specialization q=1. They work with invariant A p^beta+C<=loglog N, beta=1−(nu−mu)/2, mu=levelCoefficient(K)*ln q, nu=levelCoefficient(K)*ln2, levelCoefficient(K)=1/(4 ln K). Actual source q=1 hence mu=0. Resource log d bound O(p^mu log(2+p)), resource log U O(p^(1/4) log(2+p)), p'<=p−c p^nu, p'+1<=p.
- Probability/DensityBoundFromInvariant.lean converts no-invariant to named double-log QuantitativeDensityBound with eta=1/beta−1>0.

A lower bound len>=N^(1/(4Q)) only implies log len>=log N/(4Q), NOT log len>=log N−poly(p,d,U). Even fixed Q>1 allows multiplicative loss proportion of arbitrarily large log N. Repeated resets can require exponential initial log length. Lean deliberately controls loglog length instead and obtains weaker named rate sufficient for reciprocal summability; this is not itself a logical flaw. It discards old polynomial constraints to restart on plain AP, unlike manuscript retained-cell route.

## 3. Exact obstruction to an additive ordinary reset

Rank1 degree1 linear patch with constant resources: for any prime M>=17, N=M², n=0,...,N−1,
 A(n)=max(0,1−8||n/M||), f(n)=1_{||n/M||<=1/8}.
Here || || distance to nearest integer. As PolynomialPatch use slot target n/M and real cutoff max(0,1−8|t|), supported in [-1/8,1/8] (inside required support). Kernel Lipschitz8, values [0,1], rank1. No triangle dependency. Whenever A>0, f=1, so score at b=1/2 equals (1/2) E A. At residues distance<=1/16, A>=1/2; at least 2 floor(M/16)+1>=M/16 such residues, hence score>=1/64 uniformly. Support a=2 floor(M/8)+1<=M/4+1<=M/3 for M>=17. Density a/M constant-scale, coefficient 1/M even bounded.

If AP step q not divisible prime M, residues cycle through every class. For length ell=tM+r, 0<=r<M, positive f count <=t a+min(a,r). If ell>=M then t>=1. Since 2min(a,r)−r<=a and 3a<=M, we have
 2(t a+min(a,r))−ell <=t(2a−M)+a<=0.
Thus no length>=M AP with q not divisible M has mean strictly>1/2. If q divisible M, range N=M² gives length<=M. An AP of length M and step M at a support residue exists, mean1, so MAXIMUM elevated AP length exactly M=sqrt(N). Covers all possible start/step choices.

Hence no uniform lower bound len>=N exp(−F(rank,degree,Lip,score,density parameter)) with finite F depending only on those fixed resources can hold for arbitrary scored linear patches: as M->infinity, log loss>=ln M diverges although all listed resources bounded. This is mathematical obstruction, not only numerical recurrence countermodel. Lean reset interface allows arbitrary bounded f (no AP-free premise), so example is within patch/score assumptions; it does not contradict actual reset guarantee. Manuscript additionally assumes AP-free input, retains polynomial cells, and makes no universal additive plain-AP reset claim. Example does NOT refute manuscript or show specialized AP-free route impossible.

Rank d version with fixed d: choose distinct primes p_i between M and 2^d M (Bertrand iteratively), Q=prod p_i, N=QM. Independent linear targets n/p_i, product kernel prod max(0,1−8|t_i|), Lipschitz<=8d in max norm, f intersection supports. CRT uniform over Q residue tuples makes score at b=1/2 at least (1/2)(1/32)^d, constant for fixed d. If step misses p_i, f bounded by individual mask, above-half AP length<p_i by same argument. If all divide q, q>=Q,length<=M. Thus every elevated AP length O_d(M)=O_d(N^(1/(d+1))). This is rank-d degree1 independent patches, not all triangular patches.

## 4. Matching independent linear reset (limited constructive sharpening)

For independent linear torus patch A(n)=Phi(alpha*n+beta mod1) with Phi:torus^d->[0,1] L-Lipschitz in max circle metric, f in[0,1], target b in[0,1], score E(f-b)A>=sigma>0. Necessarily sigma<=1. For desired positive integer T, let Q0=ceil(4(L+1)T/sigma)<=5(L+1)T/sigma. Simultaneous Dirichlet by pigeonhole Q0^d+1 points in Q0^d equal torus cells supplies 1<=q<=Q0^d with max_i ||q alpha_i||<=1/Q0. Every q-step block of length T has patch variation <=L(T−1)/Q0<=sigma/4. Partition [0,N) by residues mod q into full T-blocks, leaving fewer than qT leftovers. If qT<=sigma N/4 and all full blocks mean f<=b, on each block subtract patch value at first point: constant part contributes <=0, residual<=sigma T/4, all leftover contribution<=sigma N/4. Total score<=sigma/2, contradiction. Thus some full T-block elevated.

Take T=floor[(sigma N/(4(5(L+1)/sigma)^d))^(1/(d+1))], when T>=1. This ensures qT<=sigma N/4. For fixed d,L,sigma positive, yields length Omega(N^(1/(d+1))), matching scoped independent-linear obstruction exponent. It does not prove same for triangular dependent slots or degree>1, does not remove multiplicative log shrink.

## 5. Conditional sharpening of the double-log iteration budget

Selected Lean source q=1, mu=0, 0<nu<=1/4. Actual source proof builds patch with log rank O(p^mu log(2+p)), log resource O(p^(1/4) log(2+p)); source room/reset require invariant at least fixed multiple of these costs. Reset loses at most L0+C p^mu log(2+p) in loglog length and yields p'<=p−c p^nu and p'+1<=p. Published Lean proposition hardcodes beta=1−(nu−mu)/2. Without changing analytic patch/reset resource/drop inequalities, outer arithmetic can sharpen IF same source existence lemmas are rethreaded at new sufficient cutoff (not direct consequence of hardcoded source interface).

For 0<=mu<nu<=1/4 let a*=1+mu−nu, in [3/4,1). Any beta in (a*,1) pays loss, since p'<=p−c p^nu and concavity give p^beta−p'^beta >= beta c p^(beta+nu−1), exponent >mu. Also p^beta dominates p^mu log p and p^(1/4) log p. Existing beta in this interval but need not midpoint.

Tighter potential F(p)=A p^a* log(2+p) pays even at critical exponent with logarithm. For large p, p−c p^nu>=p/2. On [p−c p^nu,p], derivative
 F'(t)>=A a* t^(a*−1) log(2+t)
       >= (A a*/2) p^(a*−1) log(2+p).
Hence F(p)−F(p') >=(A a* c/2) p^mu log(2+p); choose A to dominate fixed loss constant and L0. Since a*>max(mu,1/4), F also dominates resource cutoff. With invariant F(p)+C<=loglog N and fixed-density terminal bound as in Lean's fixed_density_terminal, preserve invariant until p<=terminal threshold (decreases >=1), contradiction by terminal reserve C. Therefore conditional on availability of same source patch/drop interface at this sufficient cutoff, densityParameter p satisfies loglog N<F(p)+C. For large L=loglog N, inversion gives p>=c'(L/log(2+L))^(1/a*), by substitution and choosing c' small; alpha<=exp(2-p). Hence conditional bound
 alpha<=C' exp(-c' (loglog N / logloglog N)^(1/(1+mu-nu))).
In particular actual mu=0 allows any eta<nu/(1-nu) in pure loglog-power corollary, versus eta=nu/(2-nu) under midpoint beta. This is potential outer-budget improvement, NOT named upstream theorem or independently re-formalized analytic density theorem, and fundamentally double-log. Source existence and terminal lemmas must be rethreaded/compiled under new invariant before formal claim. It does not bridge single-log manuscript rate.

## 6. Reproduction and evidence scope

verify.py binds exact 12 source blobs and performs: 5,839,855 literal finite AP counts across M17,19,23,31, each maximum elevated length exactly M; 3 CRT rank product averages; 120 exact rational simultaneous-Dirichlet pigeonhole controls; 168 triangular recurrence round controls. All PASS. ResetPrimitives.lean (Std only, Lean4.35.0) proves four arithmetic primitives including periodic excess and no constant fraction for square-root maximum, three standard axioms only / one axiom-free. Finite tests and primitive Lean proofs do not replace analytic arguments or certify entire upstream proof. Prior Family159 reconstruction/reciprocal bridge and redteam arithmetic audit retain separate scopes.
