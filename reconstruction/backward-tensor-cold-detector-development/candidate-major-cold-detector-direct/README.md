# Family159: direct cold polynomial-phase detector into candidate-major

Source pin 3344da59991ed94f9ba711217b29c1d760badfa6,
foundations/07-lifting.tex lifting:candidate-major and lifting:major-gap
(59–429); foundations/06-cube.tex cube:comparison; sections/03-major.tex
ap:major:refinement. This provides an explicit source-specific detector
for the actual polynomial phase used in candidate-major, not a
generic local niltest converse or a claimed full source theorem.
It uses the actual constrained cube mixture contract and bounded
ambient inverse theorem. The latter is the cited LSS inverse through
the earlier interval/product-box transfer, not a new inverse theorem.

## 1. Local top split gives a fixed slice phase witness

Let D(u,b) weighted homogeneous degree d>=1. On each productive
path psi, beta have exact filtered polynomial lift identity;
P(t)=D(psi(t),beta(psi(t))) has degree<=d. Subtract integer parts
of D coefficients (integer u,b give integer phase shift; top
substitution changes by integer polynomial). Work with reduced D
coefficients in [0,1), restore exact integer polynomial at end.

Fix retained axes and short labels as source permits. In remaining
variables the pure degree-d part of P is E(t)+R(t), slow normalized
coefficient norm <=B (in t_i/(zeta T_i) if radius zeta<=1 was
used) and rational term with common denominator m<=rho. For all
nonzero multiindices alpha of degree d,
    |E_alpha| <=B/(prod (zeta T_i)^alpha_i).
Let Nmon=binom(n_t+d-1,d), and K>=100(1+Nmon B) integer. Then on
0<=t_i<=zeta T_i/K, |E(t)|<=Nmon B K^-d<=1/100.
An integer box near origin is sufficient; no mesh search among
exponentially many oscillatory phases. If translated initial slice
rather than origin, translate independently first; top homogeneous
terms unchanged and all lower translation terms absorbed below.
Restrict to one residue class modulo m in each axis; R(t) mod1
constant exactly because mR integer polynomial and integer
arguments in same residue. On each axis T_i long enough (e.g.
zeta T_i>=16 K rho), choose a common residue (0 if origin-centered)
with at least zeta T_i/(2Km) points, and not beyond zeta T_i/K.
Thus the new slice relative size costs at most product
2K rho/zeta, pre (cold in current chart allowed). If a variable
too short for this bound, fix actual integer label, costing
log length at most log(16K rho/zeta); positive d top in
surviving axes is independent fixed labels. Parallel axes have
later length beyond pre threshold; at least one retained long
axis in the source. This is the same admissible slice operation
used by source. No unbounded polynomial coefficient enters
the slice count.

P=E+R+P_low after restriction, P_low degree<=d-1.
Local g(t)=chi(psi(t)) e(D(psi(t),beta(psi(t)))) where chart
buffer chi=1 on actual support. Multiplying by
e(-P_low-const_R) gives local mean of e(E(t)), real part
>=cos(2pi/100)>.9. Local cancelling phase has degree<=d-1
with arbitrary coefficients on circle, no complexity depending
on coefficient size. Reindex residue slice as ordinary integer
box, preserves degree. Sign conventions conjugating g irrelevant
to absolute correlation.

For fixed prepared ensemble, lengths and long threshold known;
short label choices number at most pre product. Common denominator
m ranges 1..rho. One may choose deterministic first admissible
subbox per m and short label, yielding <=rho times short-label
count possibilities independent of L. If an original slice had
other choices, use prior endpoint mesh (and its full mass cost)
to make a finite pre family. Thus a fixed slice B_* supports
these local witnesses on probability at least e^-p/N_slice
in the original ensemble; path-specific lower-degree phase may vary.
This choice changes productive paths, NOT the objective score
of any subsequent active return. Candidate-major itself uses
only existence of a positive fraction.

## 2. Direct local Gowers lower bound without a local niltest converse

For slice side lengths L_i>=1, embed reindexed box into
H=prod_i Z/(4L_i). Extend g by zero outside box, multiply
inside by e(-P_low-const) and extend zero similarly.
If every vertex of a group d-cube lies in the box, ordinary
face identities follow because each face discrepancy has
absolute magnitude <2L_i in each coordinate, and is zero mod4L_i.
Choose ordinary root and increments from vertices e_i; by
face identities all group cube vertices then match their
ordinary affine formula. Thus alternating d-fold polynomial
difference of P_low vanishes EXACTLY (degree<=d-1).
Cube products of g with/without phase coincide on supported
cubes; outside both products zero. In particular their group
U^d powers agree. Standard finite Gowers-CS gives
    ||g||_{U^d(H)} >= |E_H g e(-P_low-const)|
                   >= .9 *4^-n_t.
The normalized box cube power is group cube power divided
by probability all cube vertices lie in physical box,
so at least (.9*4^-n_t)^(2^d). This works also d=1.
No general local niltest converse and no inverse theorem on
sparse cap m_j^-1 used for this polynomial-phase witness.

Average local box cube powers over ORIGINAL path law on fixed
slice B_*; all are nonnegative. Therefore averaged cube
functional with P_omega=g or conjugate g has value >=
    a0=(e^-p/N_slice) (.9*4^-n_t)^(2^d).
Here n_t structural, pre. Request actual source cold cube
mixture error <=a0/4 on that slice. It applies to arbitrary
bounded site insertions, exactly g and conjugates here.
If mixture sum of coefficient moduli <=M, site twist cap<=B0,
there is one ambient twisted cube correlation modulus >=
a0/(2M). Normalize individual factors by B0>=1; with m=2^d
vertices correlation lower >=a0/(2M B0^m).
This requires actual constrained cube-comparison contract with
same ensemble and pre uniformity; principal product-block
law alone does not establish it. Earlier kernel/jet/perturbation,
cover/mask and ambient absolute-difference packets address
its internal hypotheses individually. This is cold case for
arbitrary d even when d>chart layer j.

## 3. Bounded ambient dual inverse, retaining detector vertex

Embed ambient parent U in H'=prod_i Z/(4H_i), zero-extend
normalized vertex factors. Ordinary box cube probability in
H' bounded below by c_d^n: choose root in middle quarter and
increments absolute <=H_i/(8d) for sufficiently large H_i,
small sides use zero increments. Thus the same mixed group
cube has correlation modulus >=a=c_d^n a0/(2M B0^m).
All factors now cap1. Fix one detector vertex s, whose
factor F_s remains g or conjugate g times fixed bounded
site twist, and zero outside U.

For any other vertex i, condition genuine group cube on
its site x_i (uniform); let D_i(x_i) be conditional mean
of product of ALL other vertex factors. This is cap1 because
all factors bounded, no warm sparse weight enters. If current
mixed cube modulus>=a, then E|D_i|²>=a² by Cauchy–Schwarz.
Replace i factor by conjugate D_i to get cube value E|D_i|².
Gowers-CS, absorbing conjugations into factors if needed,
gives ||D_i||_{U^d}>=a², all other U^d norms<=1.
For d>1 apply genuine bounded ambient U^d inverse on product
group (via source LSS interval transfer), yielding degree-(d-1)
ordinary niltest N of controlled complexity and
|E D_i N|>=kappa_d(a²,n)>0 after appropriate conjugation,
with inverse log polynomial in n+log(a^-1) at fixed d.
Normalize cap1 and replace factor i by N. New cube correlation
>=kappa_d(a²,n); repeat at most 2^d-1 times. All inputs of
inverse bounded by ONE; all inverse log costs pre, fixed number
of iterations. For d=1 the two group vertices independent,
so initial twisted cube implies detector mean modulus>=a
directly and partner constant.

After replacements, fix group increments by triangle inequality:
one choice retains absolute correlation at least final a'.
Other site factors become translated ordinary niltests.
Because tests may be defined on group representatives rather
than mathematically periodic orbit, partition parent box at
their wrap thresholds (<=2^d-1 per coordinate); at most
(2^d)^n product cells, pick one retaining correlation in full
parent mass >=a'/(2^d)^n (including harmless embedding factors).
On cell every translation uses fixed period correction, so
product is one degree-(d-1) niltest on ordinary parent
coordinates, cap1, controlled complexity. Smooth cell indicator
inside seams by spatial cutoffs. Ordinary unweighted strip
count <=C_d n (delta+1/H_min); choose delta pre small compared
retained full-mass correlation. This cold argument uses g
bounded by1, not a normalized sparse chart weight. Absorb
cutoff into permitted site twist, extending translated
polynomial maps with unrestricted coefficients across U.
Result: ambient correlation of pre inverse size with
g times fixed site twist times degree-(d-1) niltest
(after conjugating if needed). This is the precise input of
source candidate-major translation-group phase step.

## 4. Genuine obstruction to strengthening cold correlation to warm

Suppose chart support occupies parent fraction m, tending
to zero. For g=1_chart each retained path entirely inside chart
has local constant phase pairing1. But for every ambient
test N cap1, |E_U gN|<=m. Example finite parent U={0,..,M-1}
and chart {0}, constant local path into chart demonstrates
logical failure of warm absolute correlation from local score
alone. More generally ANY actual chart-confined path law and
g=1_chart has this obstruction, even if maps injective and
chart contains many points: choose |chart|/|U|=m small.
No claim this specific singleton path satisfies full source
rank/long-side law; it disproves a generic implication with
no chart mass assumption. In the actual rank-sufficient
source setting chart masses can be arbitrarily small in
physical units, so cap1 ambient pairing is necessarily
bounded by that mass. Warm normalized chart pairing is a
DIFFERENT quantity. Candidate-major source intentionally
uses cold detection, not warm output correlation. For d>j
the generic warm q<=j grid mechanism is also unavailable.
Thus do not attempt to force source absolute correlation
independent Q_j.

## 5. Exact detection-to-sharp rank recovery interface

Given §3 ambient correlation, the source candidate-major
translation group constructs equivariant phase with top
frequency1 on constant-polynomial direction; the partner
has degree<=d-1 so no top coordinate. The prior packet
candidate-major-connection proves algebraic potential and
fast-algebra projection using actual step-drop, including
high-tag scalar Fourier removal and original rank. Its
cold output K0,S0,R0 may depend on Q_j (bounded pre).
It is crucial that no candidate height/frequency depends
on later L, rank or W height; our local slice, cube-mixture
and inverse budgets above can be forecast before these.
Actual candidate S0/R0 existence still uses general
nonabelian step-drop for partner products, not scalar
stepdrop alone.

Then source ap:major:refinement temporarily deletes inactive
directions whose dedicated side too short for cold rational
separation, identifies K' subset K0 via integer annihilator
row and projected lattice vector, and compares original
normalized input split to candidate on pure-long substitution.
Strict denominator gap forces equality of positive-degree
slow and rational coefficients separately; fixed degree
zero uses exact constant split. Apply actual normalized
real inverse estimate (major-real-recovery) on u/(H a_j zeta),
(b-A(u))/(v_j zeta^j): disjoint principal ideal affine
section and small normalized coefficient perturbation give
slow norm <=original B times dimension-controlled factor.
No raw derivative of A and no 1/v_j factor. Apply uniform
denominator recovery (major-denominator-recovery) with
actual pure-free modular witness law: if input common
denominator rho, output divides rho D0, where D0 exceptional
product depends on upper prescribed fraction and dimensions,
not cold candidate height. Restore deleted inactive axes via
coefficient-one tensor extraction with exact normalized k_i
loss cancellation (backward-tensor-exact-budget); fixed
degree induction and primitive extension preserve polynomial
log budgets. Compare full restored tensors at warm T_min
only after sharp norm/denominator obtained; exact subtraction
in their own slow/deviation and rational/raw coordinates.
This is why candidate-major need not supply warm absolute
correlation and why its cold height does not itself imply
same-layer width inflation.

The above establishes the specific local polynomial phase
detector chain and its precise interface into the previously
proved sharp-recovery algebra. Remaining actual source gate
here is ONE uniform constrained cold cube mixture + actual
nonabelian step-drop under prescribed source order. These
are explicit earlier analytic contracts, not inferred
merely from principal product law or finite checks. No
stronger single-log theorem or Lean claim. Fresh gain
dimension-independent rank remains separately source
unconditioned sampler/globalization and absolute rule.

verify.py pins three source blobs and checks finite top-phase
denominator+scale witnesses, ordinary no-wrap cube lifting
and zero polynomial d-difference, exact local Gowers
normalization arithmetic and cold chart obstruction.
