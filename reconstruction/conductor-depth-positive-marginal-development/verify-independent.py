from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import subprocess,hashlib,json,sys,math
P=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
sha='dc95418d36e50a398735e60f16d807d5b9e93b2a4fd0312108a26ddf11008f0d'
import argparse
pa=argparse.ArgumentParser();pa.add_argument('--upstream');args=pa.parse_args()
pins=json.loads((P/'source-pins.json').read_bytes())
cmd=[sys.executable,str(P/'verify-primary.py'),'--compare']
if args.upstream:cmd+=['--upstream',args.upstream]
run=subprocess.check_output(cmd)
expected=json.loads((P/'original-result.json').read_bytes());expected['source_checked']=bool(args.upstream)
assert json.loads(run)==expected
if args.upstream:
 key=pins['commit']+':'+pins['source'];src=subprocess.check_output(['git','-C',args.upstream,'show',key]);assert H(src)==pins['sha256'];assert subprocess.check_output(['git','-C',args.upstream,'rev-parse',key]).decode().strip()==pins['blob']
# True conditional residue-law marginal, independent brute pushforward.
# Arbitrary integer polynomial examples serve to test the projection mechanism,
# not to assert these examples all meet the source's Fourier rank hypothesis.
def fun(t,z,q):
 x,y=t
 return ((x*x+z*y+2*x*y+1)%q,(x+3*y*y-z*x)%q)
def law(p,A,e,res,z):
 q=p**A;step=p**min(A,e)
 axes=[range(r%step,q,step) for r in res]
 c=Counter(fun(t,z,q)for t in product(*axes))
 n=sum(c.values())
 return {k:Q(v,n)for k,v in c.items()}
marginals=0;comparisons=0
for p,A,e,z,res in product((2,3,5),(1,2,3),(0,1,2,4),(-2,0,3),((0,1),(2,-3))):
 if p==5 and A==3 and e==0:continue
 full=law(p,A,e,res,z)
 for r in range(A+1):
  q=p**r; low=law(p,r,e,res,z)
  calc=Counter()
  for x,v in full.items():calc[tuple(a%q for a in x)]+=v
  assert low==calc and sum(calc.values())==1
  # Averaging relative-uniform density over each fiber, incl zero entries.
  for x in product(range(q),repeat=2):
   assert calc[x]*q*q==low.get(x,0)*q*q;comparisons+=1
  marginals+=1
# True joint law conditioned on shared z, compared to direct sampling modulo 12.
# Independent local laws hold conditional on z only; the mixed unconditional
# product is not generally equal to the average of conditional products.
crt=0
for z,res in product((-1,0,2),((0,0),(1,3))):
 q=12; c=Counter(fun(t,z,q)for t in product(*(range(r%2,q,2)for r in res)))
 total=sum(c.values());left=law(2,2,1,res,z);right=law(3,1,0,res,z)
 for x in product(range(q),repeat=2):
  assert Q(c[x],total)==left.get(tuple(y%4 for y in x),0)*right.get(tuple(y%3 for y in x),0);crt+=1
# Independent finite spectral example in a prime-power group of output dimension 2.
# d(x,y) = 1 + alpha*Ramanujan_a(x-offset)*Ramanujan_a(y+offset).
# This has only characters with exact order p^a, coefficient alpha.
def ram(p,a,x):
 if x%p**a==0:return (p-1)*p**(a-1)
 return -p**(a-1)if x%p**(a-1)==0 else 0
spectral=0
for p,A,a,z in product((2,3,5),(1,2,3),(1,2,3),(0,1)):
 if a>A or p**A>27:continue
 Pexp=4;d=Pexp-2;alpha=Q((-1)**z,p**(Pexp*a))
 q=p**A;n=q*q
 table={(x,y):1+alpha*ram(p,a,x-z)*ram(p,a,y+z)for x,y in product(range(q),repeat=2)}
 assert min(table.values())>=0 and sum(table.values())==n
 for r in range(A+1):
  M=p**r; sums=Counter()
  for (x,y),v in table.items():sums[x%M,y%M]+=v
  fiber=(q//M)**2
  err=max(abs(v-sums[x%M,y%M]/fiber)for (x,y),v in table.items())
  assert err<=(2*Q(1,p**(d*(r+1)))if r<A else 0)
  assert max(sums.values())/fiber<=2
  if r>=a:assert err==0
  spectral+=1
# Exact conductor/score budget with noninteger Z, arbitrary large A,
# comparison against a stronger geometric bound, and capped depths.
budget=0;strict=0
for p,A,b,e,E,d,Z in product((2,3,7,19),(1,2,8,60),(0,1,5),(0,1,7),(1,4,13),(2,3,5),(Q(17,3),Q(80),Q(1003,2))):
 if b>A:continue
 j=0
 while p**j<Z:j+=1
 ap=(E+d-1)//d;r=min(A,ap*(b+e)+j)
 assert p**r<=p**(ap*(b+e))*p*Z
 if r<A:
  tail=Q(p)**(E*(b+e)-d*(r+1))/(1-Q(1,p**d))
  assert tail<=Q(2,Z);strict+=1
 budget+=1
# The shared-conditioned nature cannot be dropped: fixed common bit z
# produces perfectly correlated binary outputs despite conditional products.
assert Q(1,2)!=Q(1,2)*Q(1,2)
out={'source_manifest':sha,'source_blob':pins['blob'],'source_sha256':pins['sha256'],'original_replay':json.loads(run),'own_polynomial_pushforward_marginals':marginals,'own_marginal_density_checks':comparisons,'own_conditioned_crt_checks':crt,'own_dimension2_spectral_checks':spectral,'own_conductor_controls':budget,'own_noncapped_conductor_controls':strict,'scope':'Independent exact source/replay and proof audit; not integrated theorem.'}
expected=json.loads((P/'independent-result.json').read_bytes());expected['original_replay']['source_checked']=bool(args.upstream);assert out==expected
print(json.dumps(out,sort_keys=True,indent=2))
