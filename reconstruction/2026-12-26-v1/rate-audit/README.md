# Family 159 / Erdős #3: mathematical reconstruction of the two rate engines

26 December 2026 UTC. Independent rate-forensic lane. Exact source pin: OpenAI math commit 3344da59991ed94f9ba711217b29c1d760badfa6, verified using committed Git blob bytes (not the dirty sparse working checkout). source-receipt.json binds 25 files to SHA256, independently recomputed Git blob IDs, first statement anchors, and comparison against prior audit pin adc7f1241b42e322a6451854ab7e4b4c146bf78a: all 25 are byte-identical. The source locator is the pinned path, with file-specific line anchors in that JSON. This is a mathematical reconstruction of the actual outer inference chain; NOT a fresh full external proof kernel replay or full audit of all inner paper lemmas, and not a disproof of the manuscript. New proposed refinements below are explicitly distinct from the original formal statements.

## 1. Three different statements, not interchangeable

(1) Selected Family 159 scope document lean/docs/159.md says its comparator concerns the reciprocal-sum implication. ComparatorChallenges/ErdosReciprocal.lean is a specification with intentional placeholder on the selected theorem; it is NOT the actual proof module.

(2) Actual Lean source OAI/Combinatorics/Progressions/Model.lean defines extremalNumber k N as largest AP-free subset of Finset.Icc 1 N and has QuantitativeDensityBound(k):
  exists C,c,eta>0, forall natural N>=3,
  r_k(N)<= C N exp(-c(log(log N))^(1+eta)).
QuantitativeDensityTheorem quantifies all k>=3. Actual Results/Conclusions.lean declares manuscriptQuantitativeDensityTheorem : QuantitativeDensityTheorem and manuscriptReciprocalProgressionTheorem : ReciprocalProgressionTheorem, via a common actual proof. These statements on the face of source are genuine theorem targets distinct from the selected comparator; correctness here awaits the separate exact-pin kernel check, not inferred from names or scope note. No claim that their actual proof contains an admitted axiom based on comparator placeholder.

(3) Manuscript sections/00-introduction.tex, Theorem ap:main, states r_k(N)<=C_k N exp(-c_k(log N)^epsilon_k) for N>=2, fixed k>=3, positive epsilon_k. Equivalently sufficiently log N polynomial in 2+log(1/alpha) excludes alpha-density AP-free sets. Section08 gives an explicit outer closure with triangular cells. The selected comparator's scope explicitly excludes this quantitative manuscript rate. The actual Lean auxiliary quantitative theorem proves a weaker rate; the manuscript might be correct via its separate proof. No asserted unique cause of a source/paper strength difference.

The difference is mathematically strict as a comparison of envelopes: put L=log N. For every fixed gamma>1 and epsilon>0, (log L)^gamma/L^epsilon ->0, so exp(-c(log L)^gamma) cannot itself be bounded by C' exp(-c' L^epsilon) for any fixed positive c',epsilon. Example normalized function f(N)=exp(-c(loglog N)^gamma) obeys the weaker estimate with equality and not the stronger one. This is an example of functions, NOT an AP-free construction or manuscript counterexample.

## 2. Actual proof DAG (all cited files pinned in source-receipt)

Results/Conclusions.lean:
  manuscriptQuantitativeDensityTheorem / manuscriptReciprocalProgressionTheorem
  <- manuscript_main_theorems
  <- manuscript_targets_of_uniform_relative_lifting
  <- quantitative_density_bound_of_uniform_relative_lifting
  <- exists_subquadratic_patch_source_of_uniform_relative_lifting
     uses exists_manuscriptRelativePatchPower (Conclusions), base exists_relativePatch_scalarBase_fin_power (RelativePatchScalarBaseFin), positive successor exists_preparedRelativePatchPowerPassage (PreparedRelativePositivePassage)
     and LowDensityRelativeAbsoluteRule.iterate (RelativePatchAmplificationIteration).
  <- subquadratic_patch_source_of_relative_family
     constructs SubquadraticPatchSource using chosen amplification resource, rank, gain and APFreeInterval.patch_of_relative_absolute.
  -> quantitative_density_of_patch_source:
     subquadratic_patch_descent (all of these in Estimates/UniformRelativePatchSource)
     -> scored_patch_density_step (Sampling/ScoredPatchDensityStep)
     -> resource_controlled_patch_reset (Dynamics/ResourceControlledPatchReset)
     -> sliced_polynomial_patch_reset / logarithmic_polynomial_patch_reset (Polynomial/SlicedPolynomialPatchReset)
     -> quantitative_polynomial_patch_reset (Polynomial/PolynomialProductReset)
     -> polynomial_patch_density_increment and lower source machinery.
     subquadratic rank/payment and density_invariant_with_general_loss (Linear/SubquadraticRankPayment), patch budgets (Dynamics/PatchIterationBudget).
     no_interval_invariant_of_descent (Probability/RelativeSourceDensityParameter).
  <- quantitative_density_of_no_invariant (Probability/DensityBoundFromInvariant)
     -> quantitativeDensityBound_of_eventually (finite initial constant enlargement).
  -> reciprocalProgressionTheorem_of_quantitativeDensityTheorem, via eventual/logarithmic and summable dyadic lemmas (UniformRelativePatchSource).

This is a reconstruction of statement/usage dependencies, not a declaration-by-declaration transitive axiom/kernel audit. Exact source locators are indexed; no inferred proof correctness.

## 3. Exact elementary amplification/resource calculation

For fixed k, set s=k-2. Relative patch power rule has constant E>=2 (existential), C>=1 initial rank exponent. Final actual construction has K=E+1>=3, q=1 in the subquadratic parameterization (this q denotes rank exponent base, NOT a residue modulus or M03 band). The source defines
 j=floor(log p/(4 log K)), nu=log 2/(4 log K),
 H_0>0, kappa>0 with kappa H_0>1,
 G_0=H_0, G_(j+1)=kappa G_j^2,
 so G_j=kappa^(-1)(kappa H_0)^(2^j).
For p>=large, p^nu/2<=2^j<=p^nu. Actual density gain target in the interval step is kappa G_j/2. Its logarithm is 2^j log(kappa H_0)-log2, hence >=c p^nu for some c>0 eventually. This amplified gain replaces the manuscript's fixed factor per root round.

Rank is d<=(s+1)^j floor((p+2)^C), so log(d+1)=O(log p). More general source parameters allow log(d+1)<=B0 p^mu log(2+p), mu=log q/(4 log K), 1<=q<2 gives mu<nu. Actual q=1 implies mu=0.

Resource R_j is chosen, not merely estimated:
 R_0=(2+p)^D0, D0=C+1;
 R_(j+1)=(2+R_j)^K;
 U=(2+R_j)^E.
Induction gives lower R_j >=(2+p)^(D0 K^j); the source proves upper log R_j <= K^j(D0 log(2+p)+2 log2). Since p^(1/4)/K<=K^j<=p^(1/4), both combine to log U = Theta(p^(1/4) log p) with fixed positive constants for this selected U. In particular U grows faster than EVERY fixed power of p. This is actual chosen upper-resource bookkeeping; it is NOT a theorem that the optimal possible patch intrinsically needs such cost.

UniformRelativePatchSource's source construction requires exp(U)<= interval length N (explicit hN). Thus log N>=U for this choice; merely a polynomial in p for log N cannot pay that selected source cost. The implemented room is expressed as log U <=D p^(1/4) log(2+p) and loglog N>=A p^beta+C0. The latter dominates the former because beta>1/4. This is one genuine nested-log dependency before the final theorem.

## 4. Separate reset-length bottleneck

The sliced polynomial reset theorem explicitly guarantees len >= exp(log N/(4Q)), with Q=P(d+1)^(2s^2), integer P>0 fixed by s. This is a multiplicative loss in LOG LENGTH: log len >= log N/(4Q), NOT log len>=log N-poly(p). Taking logs gives
 L' >= L - [log(4P)+2s^2 log(d+1)], with L=loglog N.
Its budget source cutoff also contains Q*(log(2C)+log(d+1)+2U) <= log N /4. Thus it accounts for both cost U and reset exponent Q.

Even hypothetical polynomial U alone would NOT fix the second bottleneck. Abstract numerical countermodel: take p_0 large, p_(i+1)=p_i-ceil(p_i^(1/8)), sufficient decrease for nu=1/8 (K=4). Let abstract log side X_0=p_0^b and X_(i+1)=X_i/8. This length rule meets the abstract multiplicative guarantee at Q=2, independent of actual set existence. It reaches X<1 after O(log p_0) steps, while p_i still >p_0/2 for large p_0 (decrease at most O(log p_0)*O(p_0^(1/8))=o(p_0)). Hence a polynomial starting log side need not sustain the stated density decreases under this kind of reset. arithmetic-check.py exactly verifies parameter examples using rational X and integer roots. This is a countermodel to a proposed *deduction from the abstract inequalities*, not a counterexample to the original mathematical theorem or actual optimal reset. Existing proof may supply better actual slices in special cases; the present lower guarantee doesn't establish them.

By contrast manuscript sections/01-setup.tex and08-iteration.tex state a triangular increment preserving old polynomial determining equations, with fixed number D_k of weights, fixed gain factor, common p over T=O(p) outer rounds. Its dimension/precision forecasts are additive at each layer and depend only on higher-layer current budgets. Schematically Q_j(t+1)<=Q_j(t)+P_j(p,d_*,Q_{>j}(t)), with fixed P_j independent of same/lower-layer incoming width logs. By descending induction over fixed D_k, envelope V_D=Q_D(0)+T P_D, V_j=Q_j(0)+T P_j(p,d_*,V_{>j}) is polynomial in p once structural d_* is polynomial. Root slice logarithmic costs and side cutoff polynomial in these forecasts; sum over T still polynomial. This is a different rate engine: retain triangular structure while paying additive log losses, not repeated ordinary-progression reset. This audit checks the stated outer recurrences and elementary implication, not independently every claimed inner manuscript bound. Merely changing a final log or U cannot import this alternate argument.

## 5. Exact invariant descent and inversion

Density parameter p(alpha)=max(2,log(2/alpha)); alpha<=exp(2-p) for 0<alpha<=1. Actual beta=1-(nu-mu)/2 (source q=1 gives 1-nu/2), and invariant A0 p^beta+C0<=L where L=loglog N. Score step gives p'<=p-c p^nu, p'+1<=p. Concavity of t^beta, 0<beta<1, yields
 p^beta-p'^beta >= beta p^(beta-1)(p-p') >= beta c p^(beta+nu-1).
So loss ell0+C p^mu log p is payable for large p whenever beta+nu-1>mu. Source choice gives slack (nu-mu)/2 exactly, and beta>1/4. Hence A0 p'^beta+C0<=L' preserved. AP-freeness preserved by reindexing the positive-step AP slice. Unit decrease plus p>=2 eventually reaches fixed-density terminal range, contradicted by its large length bound (no_interval_invariant_of_descent).

Thus for any APFreeInterval L<A0 p^beta+C0. For large N where L>=max(0,2C0), p>=(L/(2A0))^(1/beta). Therefore alpha<=e^2 exp[-(1/(2A0))^(1/beta) L^(1/beta)]. Finite initial N handled by increasing C exactly as formal quantitativeDensityBound_of_eventually. Gamma=1/beta=1+eta, c=(1/(2A0))^(1/beta). Since actual A0=1 and q=1, K=E+1>=3 existential:
 beta=1-1/(8log2 K), eta=1/(8log2 K-1).
For k=4, s=2, scalarNativeDimension(s)=(s+1)(s+3)=15. Existence of E_4 remains unquantified; not permissible to assume K=3 actual. Optimistic minimal K=3 would yield eta≈.0856186, not manuscript epsilon. Exact examples K4,8,16,256 etc in arithmetic-replay.json. No numeric C or N0 extracted.

Proposed source refactor (NOT actual Lean theorem): abstract payment works for any fixed beta with
 max(1/4,mu,1+mu-nu)<beta<1.
Source initial room fits since log U=O(p^(1/4)log p) and log rank=O(p^mu log p). In actual mu=0, choose beta=1-nu+epsilon for 0<epsilon<nu; this could improve the nested-log exponent toward 1/(1-nu), still strictly weaker than stretched-log. This requires proving a version of SubquadraticPatchSource and source availability at the new beta (current predicate hardcodes old beta), and updating subquadratic budgets/descent. The actual source construction of hfamily and U suggests the initial room only needs beta>1/4, but we have NOT rebuilt that modified Lean chain. Do not claim an already checked strengthened theorem by using the existing invariant at a weaker threshold.

For a real stretched-log reconstruction, new quantitative obligations are (i) outer resource cost polynomial in p (or a different fixed-gain relative iteration without the chosen superpolynomial amplified resource), (ii) additive polynomial LOG-side loss with preserved structured cells rather than multiplicative reset, (iii) formalize the descending triangular budgets and full closure. Under a new additive log-length descent p'<=p-c p^nu, loss O(p^mu log p), if beta_new>max(a,1+mu-nu) for a polynomial side-cutoff exponent a, concavity can be used similarly in log N; beta_new need not be <1 for output epsilon=1/beta_new (one can use a lower derivative bound at comparable p', or split large drops). No such improved geometric return proved here.

## 6. Selected reciprocal consequence and actual strength for M03

On dyadic scale N=2^m, the literal Lean bound gives normalized counts C exp[-c(log m+log log2)^gamma]. For gamma>1 this is eventually <=m^(-b) for every fixed b>0, since (log m+constant)^gamma/log m ->infinity. Thus ordinary reciprocal-sum convergence and even all fixed logarithmic power weights hold by dyadic summation. It also gives r_k(N)=o(N/log^b N) for each fixed b (after choosing exponent b+1). Neither this nor an exact 4a/b/c bound determines a literal asymptotic equivalent in Erdős #142. Strong manuscript weights such as exp(a(log N)^epsilon)/N are not implied by this comparison alone.

Specific source-parametric tail criterion for the existing M03 floor band task:
 Let nonempty 4AP-free A subset [N], N>=2, q=floor(N/|A|)>=1. Then density >1/(q+1) STRICT. The target floor(log2(floor(log2 N)))<=2(q+1) fails exactly when N>=T_q=2^(2^(2q+3)). (Independent integer controls q=1..5 check both sides.) At such N,
 loglog N >= (2q+3) log2 + log log2 >= q log2.
Suppose C,c>0 and gamma=1+eta>1 are the literal constants and r4(N)<= C N exp(-c(loglog N)^gamma) for all applicable N. Put b=max(0,log C), a=c(log2)^gamma>0. For every q>=1, log(q+1)<=sqrt(q): substitute u=sqrt(q), derivative of log(1+u^2) is 2u/(1+u^2)<=1. If q is at least
 max(1, (2b/a)^(1/gamma), (2/a)^(1/(gamma-1/2))),
then a q^gamma>=2b and >=2sqrt(q), hence >=b+log(q+1). For N>=T_q the source bound gives density<=1/(q+1), contradiction. If using eventual rather than already extended all-N source constants, also require T_q>=N0. This closes a source-parametric tail of q bands **assuming the actual formal rate**; without extracted C,c,gamma,N0 no explicit q0, no unconditional new numeric M03 band closure. It is stronger/more direct than using only one fixed logarithmic power after an unknown threshold, and complements existing finite q1 and q2 work.

Source-reconstruction opportunity for M03: actual k4 uses s=2,n0=15 and a relative patch/ordinary AP reset; local existing quadratic reset obstruction for arbitrary bounded f cautions against demanding additive log length loss under bare scored-patch hypotheses. A future proof bridge should retain quadratic-cell structure and use the AP-free indicator/relative mixing hypotheses, not merely rebrand the weaker loglog estimate or infer integer transfer from finite-field U3 model. The manuscript's triangular cell width strategy is structurally relevant; equivalence of its required invariants with current M03 finite-field/relative patches and the literal Lean framework remains to be demonstrated.

## Reproduction

bind-sources.py re-runs exact committed Git blob checks (25 same as prior pin), never reads local working files. arithmetic-check.py verifies integer floor amplification, explicit abstract reset losses, rational rate parameters and exact M03 floor thresholds. Analytical derivations above supply general proof; arithmetic controls are not external theorem kernel replay. No publication, no modification to upstream source.
