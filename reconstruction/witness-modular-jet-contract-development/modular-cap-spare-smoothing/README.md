# Family159: complementary modular cap and one-site spare-block smoothing

Immutable source 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/06-transfer.tex cube:modular-decay and cube:modular-exceptions
(lines 191–465); sections/02-paths.tex kernel, dedicated product and
pure-free columns; sections/04-return.tex scalar:measure.
This independently derives the two precise inputs to
witness-depth-direct. The modular rank law requires the source
individual finite-residue comparison for the actual tilted ensemble;
the proof does not assert exact independence of actual coefficients.
The smoothing argument applies to the q=0 principal real output
density with fixed path coefficients, even conditional actual t_I.
It is not the full q>0 product-block Fourier or normalized cube theorem.

## 1. Modular decay on every complementary prime set

Let integer output polynomial F_h(t;z) have tag h, degree <=h,
top homogeneous form H_h independent of z (actual t_I or translated
origins). There are m_h coordinates per tag, m=sum m_h.
At prime p, depth a, rank condition says that for every primitive
row lambda in tag h modulo p^a the probability the linear
coefficient array after h-1 independent differences of lambda H_h
vanishes mod p^a is <=p^-Ca. A depth threshold b_p bounds exceptional
depths; condition holds at every tested a>b_p. Stride D imposes
one coordinatewise residue mod p^min(e_p,A_p), e_p=v_p D.

Set gamma=1/(2^s s!), P=C gamma/2^s, K=4s/gamma, P1=PK.
For a nontrivial output character of order p^a, let a_h be tag
depths, max a_h=a. Start at maximal depth, move to larger tag j
if a_j>=a_i/(2i). Stops at h with a_h>=gamma a and all larger
depths <a_h/(2h), since product of losses <=2^(s-1)(s-1)!.
Suppose a>K(b_p+e_p). Set k=max(e_p, larger tag depths);
then k<a_h/(2h), B=a_h-hk>a_h/2>=gamma a/2>b_p.
Partition original stride class into classes mod p^k. This is
permitted since k<a<=A_p. In one write t=r+p^k x, uniform x
mod p^(a-k); originally sampled higher digits may be discarded
because the character depends only on t mod p^a.
Higher-tag phase terms are constant by integer congruence;
remaining polynomial has degree<=h and top lambda H_h(x)/p^B
with lambda primitive mod p^B. Lower degrees arbitrary.

Apply finite-group differencing CS h-1 times: if the initial
phase mean is alpha, abs(alpha)^(2^(h-1)) is bounded by the
expected absolute mean of linear phase after h-1 differences.
That linear mean vanishes unless its coefficient is zero in
the character group. The coefficient has denominator p^B,
and B<=a-k (because a_h<=a and h>=1), so equivalently zero
mod p^B. Difference variables project to uniform residues
mod p^B, and lower-degree terms do not affect this final linear
coefficient. Thus abs(alpha)<=p^(-CB/2^(h-1))<=p^-Pa.
For h=1 no differencing, direct linear sum. For
a<=K(b_p+e_p), use trivial bound 1 <=p^(P1(b_p+e_p)-Pa).
This includes all conditioned stride classes and all z.

CRT multiplies these independent local character means
conditional on the SAME fixed z, not conditional on site incidence.
For any subset S' of original primes let N' product full powers.
Then
    |dhat(chi)| <= (D0 D)^P1 q^-P,
D0=prod p^b_p over original S (using full D overestimates subset),
q=order chi. Counting at most q^m characters of order q,
    sum_{order>T}|dhat| <=(D0D)^P1 T^-(P-m-1)/(P-m-1)
for P>m+1 and integer T>=1 by monotone integral. In particular
pointwise density cap
    d <= 1 + (D0D)^P1/(P-m-1)
(without approximating by full N'). On an uncharged prime
(b=e=0), local nonconstant mass <=p^{m-P}/(1-p^{m-P})
<=2p^-2 if P>=m+2. Hence the cap is uniform over ALL complementary
prime sets, not merely removal of a particular witness. A union
of disjoint stride classes is a convex mixture of these laws,
so the same cap holds; normalized slice mass charged separately.
Do not multiply by number of stride classes where averaging is
already normalized.

## 2. Independent monomials imply exceptional-product tail

For a multilinear polynomial of degree r>=1 with a unit
coefficient on one degree-r squarefree monomial, over Z/p^a:
    Pr(f=0 mod p^a) <= r p^(-a/2^(r-1)).
Proof induction. r=1 condition on variable with unit coefficient.
For r>1 write f=xg+h using selected variable; g has the
degree-(r-1) unit monomial. Split v_p(g)>=ceil(a/2) vs not.
On latter, scalar equation xg=-h mod p^a has probability at
most p^(ceil(a/2)-1-a)<=p^-a/2. On former apply induction
at ceil(a/2), since variables uniform on this quotient.
The bounds sum to at most r p^(-a/2^(r-1)).
This counts solutions even when no solution (then probability zero).

For tag h primitive row choose a unit component; its J
designated squarefree disjoint monomials have independent uniform
coefficients, independent of all other coefficients. Choose
one linear variable per monomial. After h-1 differences its
coefficient from that designated monomial equals the original
coefficient times the permanent of the (h-1)-square shift matrix
on the other variables. Reason: to produce that surviving
linear variable each other distinct variable must be hit in a
different difference, summing over all permutations. Each
permanent has a squarefree highest monomial of coefficient 1.
Other designated blocks do not contribute to that chosen
linear variable. Conditional on all shift entries and all
nondesignated coefficients, simultaneous selected linear
equations therefore have probability at most product
p^-a gcd(p^a,perm). For h>=2, split valuation at ceil(a/2);
the expected factor <= p^-a/2 + (h-1)p^(-a/2^(h-1))
<=h p^(-a/2^(h-1)). h=1 gives exactly p^-a since multiplier1.
Shift coordinates are disjoint across these J permanents,
so expectations multiply. This independence is of the uniform
shift coordinates and the original designated coefficient
variables; no claim all linear coefficients are independent.

For c_s=2^(1-s), rank failure of a fixed primitive row has
probability <=p^(Ca)[s(p^a)^(-c_s)]^J by Markov.
Union over <=s(p^a)^m rows/tags yields
s^(J+1)(p^a)^(C+m-c_sJ). If
J>=ceil(2(C+m+10)/c_s), Q_s=max(2,s^(4/c_s)),
then at p^a>=Q_s this <=(p^a)^-10. Explicitly the
s^(J+1) factor is <=(p^a)^(c_s(J+1)/4); the chosen J gives
exponent <=-10 (s=1 trivial). Small depths all charged to
fixed integer B_s=prod_p p^largest{a:p^a<Q_s}, with 0 if empty.

Distinct-prime coefficient arrays independent in the
reference model, hence joint bad witness modulus d (prime
power factors from different primes, each >=Q_s) mass <=d^-10.
If prod_p p^b_p>B_s R, product of those whole factors
>=Q_s exceeds R (do not subtract small exponents from bad
depths). Either one factor>R or first crossing subproduct
of factors<=R in (R,R²]. Union <=2/(9 R^9).
In actual tilted law, individual witness coefficient total
variation <=eta adds at most (Z+R²)eta for cutoff Z on all
tested prime powers. This is the actual probability under the
unrestricted ensemble, not an arbitrary productive restriction.
Choose R before Z from desired warm discard fraction; then
eta after Z from individual witness count. Thus D0<=B_s R
has warm bound independent Z, before selecting modelling
strides. C can be chosen so P>=m+2+suitable fixed tail
exponent, with J structural polynomial in m for fixed s.

### Actual reference coefficient law

Source pure-free columns disjoint from kernel and dedicated
principal blocks supply designated squarefree monomials.
Spatial tag-1 rows use disjoint free columns; spatial integer
entry bumps can be made nearly uniform at each prescribed
individual modulus by choosing parent sides late. Deck
coefficients at each monomial in W/Q Lambda are independent
uniform deck variables conditional on chart lifts in abstract
Haar comparison; active sheet coefficients on moderate or
enormous axes have broad independent smooth integer ranges.
For each smooth bump law weight g((k-a)/S), supported in
[-1,1], the residue-class probability differs from 1/M
by O_g(1/S) uniformly per residue, for S>=C_g M.
Proof compare sum at each residue with step M/S Riemann
integral, absolute error O_g(1) using bounded support and
Lipschitz norm; denominator S integral g+O_g(1) >=c_g S.
TV <=O_g(M/S). Product independent variables gives TV
sum (coupling or telescoping). Moderate pure-free widths
k_i sigma/T^nu >=sigma A^j times fixed structural factors;
choose A late to make those ranges broad at each prescribed
individual modulus. Enormous ranges are larger still. Integer
linear change to (z,wdeck) is unimodular, so reducing residue
coefficients mod M incurs no basis-height cost. These reference
facts are exactly what source finite-residues compares with
actual tilted ensemble; it must supply prescribed TV after
normalization, not exact conditional product laws. This
transition is still the audited source finite-residue theorem,
not inferred from bump count alone.

## 3. Direct q=0 spare spatial smoothing

Fix path coefficients, actual t_I, and ideal principal map only
as source comparison does. The normalized real parallel variables
are independent uniform on [0,1] or on product slice intervals
of relative lengths >=delta. Distinct spatial kernel blocks
are invertible n-by-n matrices M_l with uniformly bounded
inverse and norm at warm scale, source 02-paths.
On one block the pushforward of the independent normalized
coordinates is constant density g_l=1/vol(P_l) on a
parallelepiped P_l (translation immaterial). In absolute
terms ||g_l||inf<=|det M_l|^-1 delta^-n and
    ||g_l(.+h)-g_l||1 <=2 sum_i |(M_l^-1 h)_i|/ell_i
where ell_i>=delta. This follows by pullback and telescoping
one-coordinate uniform interval shifts, even if shift exceeds
interval (bound still upper). If two blocks independent,
g1*g2 has cap <=||g2||inf and Lipschitz bound
||g2||inf * 2n ||M1^-1||/delta (safe norm constants).
For a C^1 version, use third independent block:
g2*g3 is bounded continuous (translation L1 bound),
and distributional derivatives of parallelepiped g1
are finite signed surface measures with total variation
bounded by same translation derivative constant. Their
convolution with continuous compactly supported g2*g3
is continuous bounded, giving continuous first derivatives.
Convolve any remaining independent output with this
density to preserve cap and regularity. These statements
also hold n=0 with no spatial density factor.
No randomness of path matrices is required once in buffered
invertible neighborhoods. Arbitrary rectangular side slices
pre relative suffice, not arbitrary joint label masks.

## 4. Direct independent scalar-product smoothing at one site

Each continuous or active lift axis has dedicated disjoint
blocks of j normalized real variables (source principal
monomials), with fixed coefficient c of magnitude >=a0>0
and product interval lengths >=delta, all supported in [0,1].
For one product Z=c X_1...X_j and real frequency xi,
condition on X_2,...,X_j. The uniform interval integral
for X_1 has modulus <=min(1,1/(pi |xi|a0 delta prod_{2..j}|X_i|)).
For 0<t<=1, bad event some |X_i|<t has probability at most
(j-1)t/delta (safe 2(j-1)t/delta even if intervals cross zero).
Outside it product>=t^(j-1). Choose t=|xi|^-1/j for |xi|>=1.
Hence
    |E exp(2pi i xi Z)| <= C0 |xi|^-1/j,
    C0=2(j-1)/delta+1/(a0 delta)+1.
For j=1 the product over other variables is empty and the
same bound follows directly. For all xi use min(1,...) with
trivial 1 near zero. Fixed path amplitude upper bounds ensure
compact normalized support. For J independent disjoint blocks,
characteristic functions multiply, so decay <=C0^J |xi|^-J/j.
If J/j>r+1, Fourier inversion with weighted integrable
frequency gives bounded C^r density of the sum. Explicitly,
    sup |f^{(r)}| <= 2(2pi)^r [1/(r+1)+C0^J/(J/j-r-1)],
using low frequencies 0..1 and tail >=1; same formula
with r replaced by lower derivative orders works.
This uses classical elementary Fourier inversion for an
integrable characteristic function and differentiation
under absolutely integrable Fourier transform. Structural
J can be chosen before requested accuracy. Rectangular
interval restrictions just change delta and C0, not J.
Unnormalized restrictions multiply by their mass; no
coefficient distribution changes since path fixed.

Distinct lift axes and spatial kernel variables are disjoint
in the source IDEAL real map, so the product of scalar densities
and spatial convolution is the full smooth normalized output
density f_tI. Its mass is 1 independent of the fixed t_I and
path shifts (or <=1 for retained unnormalized restrictions).
Its Lipschitz and cap bounds are dimension-controlled products
of above constants. Actual nonprincipal terms and nonkernel
spatial displacements are omitted only in this real comparison
density, never in the integer congruence map. This does not
claim independence of actual FULL polynomial outputs.

If a pivot exceptional event depends only on a selected
pivot group (small determinant or pivot-coordinate boundary
strip BEFORE solving, as source uses), condition on that
group, and use independent spare groups to provide full
output density cap B_spare. The nonnegative restricted
output measure then has density <=B_spare times probability
of exceptional pivot event, pointwise via convolution.
If a boundary strip is on the solved pivot at a fixed output,
it may be expressed as the parameter strip event in the
pushforward, with the same independence from spare group
if it involves only those selected pivot inputs. Arbitrary
output-dependent events involving the spare inputs are not
covered by this argument. Uniform cap and Lipschitz of spare
groups also ensure a continuous version for the full site law.

These results supply precisely the two remaining inputs
used in witness-depth-direct: full complementary modular
cap and one-site principal real density, including small
pivot group disposal. They do not replace the higher-cube
product-block Fourier model or the other source C1–C8
analytic contracts. No claim of an independently closed
stronger theorem, no formal Lean.

## 5. Controls

verify.py binds exact source files and checks modular tag
gap inequalities, stride/character depth, sublevel estimates
on small prime powers, permanent difference identity, explicit
complementary cap counts, smooth scalar Fourier tail integrability
conditions, and exact spatial box translation cuts. Controls
test finite algebra, not substitute for analytic proof.
