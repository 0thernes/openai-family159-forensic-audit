from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import hashlib,json,subprocess,sys,math,random
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
seal='fb7dce96c8b183d25b54aa5e131450d71b5809c3b35a5d321183636784cdcb75'
import argparse
pa=argparse.ArgumentParser();pa.add_argument('--upstream');args=pa.parse_args()
pins=json.loads((P/'source-pins.json').read_bytes())
cmd=[sys.executable,str(P/'verify-primary.py'),'--compare']
if args.upstream:cmd+=['--upstream',args.upstream]
original=json.loads(subprocess.check_output(cmd))
expected=json.loads((P/'original-result.json').read_bytes());expected['source_pin_checked']=bool(args.upstream)
assert original==expected
if args.upstream:
 key=pins['commit']+':'+pins['source'];raw=subprocess.check_output(['git','-C',args.upstream,'show',key]);assert H(raw)==pins['sha256'];assert subprocess.check_output(['git','-C',args.upstream,'rev-parse',key]).decode().strip()==pins['blob']
# Alternative constrained polynomial law, three output coords, signed
# coefficients, shared inactive z. Direct enumeration of actual allowed
# parameters modulo N, adaptive LCM M, individual q_j.
def residues(n,D,r):
 return [x for x in range(n)if (x-r)%math.gcd(D,n)==0]
def law(n,D,r,z):
 X,Y=residues(n,D,r),residues(n,D,2*r-z)
 c=Counter(((x*x+z*y-x*y)%n,(x+z*z*y+y*y)%n,(x*y+z*x-3*y)%n)for x in X for y in Y)
 return {a:Q(v,len(X)*len(Y))for a,v in c.items()}
def project(d,q):
 a=Counter()
 for x,w in d.items():a[tuple(i%q for i in x)]+=w
 return dict(a)
def val(x,q,z,j):return Q(((x[0]+(j+1)*x[1]-x[2]+z)%q)-q//2,q)
scenarios=proj=atoms=signed=joint=0
for N,qs,D,z,r in product((12,20,30,36,45,60),((1,),(2,3),(3,5),(4,6),(2,3,5),(12,5),(9,5)),(1,4,6,15),(-2,0,3),(0,1)):
 if any(N%q for q in qs):continue
 M=math.lcm(*qs);larger,smaller=law(N,D,r,z),law(M,D,r,z)
 assert project(larger,M)==smaller;proj+=len(smaller)
 for j,q in enumerate(qs):
  true=law(q,D,r,z)
  assert project(larger,q)==project(smaller,q)==true;proj+=len(true)
  def integral(d):return sum(w*val(tuple(t%q for t in x),q,z,j)for x,w in d.items())
  assert integral(larger)==integral(smaller)==integral(true);atoms+=1
 weights=[Q((-1)**j*(2+j),7)for j in range(len(qs))]
 def score(x):
  return sum(c*val(tuple(t%q for t in x),q,z,j)for j,(c,q)in enumerate(zip(weights,qs)))
 assert sum(w*score(x)for x,w in larger.items())==sum(w*score(x)for x,w in smaller.items());signed+=1
 # Actual density conditional CRT: cross-prime samples are independent
 # conditioned on same z; split M into its largest prime powers.
 pp=[]
 for p in (2,3,5):
  t=M;v=1
  while t%p==0:t//=p;v*=p
  if v>1:pp.append(v)
 for x,w in smaller.items():
  assert w==math.prod(law(q,D,r,z).get(tuple(t%q for t in x),0)for q in pp);joint+=1
 scenarios+=1
# Adaptive cutoffs: exact restrictions of arbitrary tested bad-depth sets.
# If old good event bounds product of largest bad depths, every adaptive
# subset/depth restriction is dominated, even if actual truncated maxima
# are smaller than min(b_p,A_p).
rng=random.Random(159);tests=0;strict=0;saturated=0
for _ in range(6000):
 pp=(2,3,5,7);A=[rng.randrange(0,9)for p in pp]
 bad=[{a for a in range(1,v+1)if rng.randrange(3)==0}for v in A]
 b=[max(t,default=0)for t in bad]
 atom_exponents=[[rng.randrange(v+1)for v in A]for _ in range(rng.randrange(0,8))]
 aa=[max((row[i]for row in atom_exponents),default=0)for i in range(len(pp))]
 bb=[max((v for v in t if v<=a),default=0)for t,a in zip(bad,aa)]
 assert all(x<=min(y,z)for x,y,z in zip(bb,b,aa))
 oldcharge=math.prod(p**v for p,v in zip(pp,b))
 charge=math.prod(p**v for p,v in zip(pp,bb))
 upper=math.prod(p**min(x,y)for p,x,y in zip(pp,b,aa))
 assert charge<=upper<=oldcharge
 N=math.prod(p**v for p,v in zip(pp,A)); M=math.prod(p**v for p,v in zip(pp,aa))
 moduli=[math.prod(p**v for p,v in zip(pp,row))for row in atom_exponents]
 assert math.lcm(*moduli)==M and N%M==0 and M<=math.prod(moduli)
 strict+=M<N;saturated+=M==N;tests+=1
# Conditional versus unconditional product: shared inactive bit z maps
# deterministically to both residues. Product holds for each z; averaging
# separately would introduce spurious diagonal and off-diagonal masses.
actual=Counter({(0,0):Q(1,2),(1,1):Q(1,2)})
wrong={(x,y):Q(1,4)for x,y in product((0,1),repeat=2)}
assert actual[(0,1)]==0<wrong[(0,1)] and actual[(0,0)]>wrong[(0,0)]
# Score arithmetic with exact source budgets, including conductor and
# smooth-freezing reserve. Independent adversarial signs attain errors.
score=0
for rho,tau,M0,delta in product((Q(1,100),Q(1,3),Q(1)),(Q(1,10),Q(1,2),Q(1)),(Q(0),Q(1),Q(7,2),Q(200)),(Q(0),Q(1,16),Q(1,2))):
 eta=rho*tau/32;e=M0*rho/(8*(1+M0))
 S=rho-rho/8-e-eta;assert S>=rho/2
 S0=(rho/2)/(1+delta);s0=min(S0,Q(1))
 assert S0-s0/2>=S0/2 and S0-s0/2-S0/4>=S0/4
 score+=1
out={'source_manifest':seal,'source_blob':pins['blob'],'source_sha256':pins['sha256'],'original_replay':original,'independent_polynomial_cases':scenarios,'independent_projected_mass_points':proj,'independent_atom_expectations':atoms,'independent_signed_mixture_checks':signed,'independent_conditional_crt_points':joint,'adaptive_bad_depth_controls':tests,'strict_adaptive_support_controls':strict,'saturated_adaptive_support_controls':saturated,'source_score_budget_controls':score,'scope':'Independent adaptive support and source-conditioned transfer review; no integrated theorem.'}
expected=json.loads((P/'independent-result.json').read_bytes());expected['original_replay']['source_pin_checked']=bool(args.upstream);assert out==expected
print(json.dumps(out,sort_keys=True,indent=2))
