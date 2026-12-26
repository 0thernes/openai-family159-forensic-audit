from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations
from math import factorial,prod
import random,hashlib,json,subprocess,argparse
P=Path(__file__).resolve().parent
arg=argparse.ArgumentParser();arg.add_argument('--upstream');o=arg.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
seal='0dc18e89288125e30b805bca99f7963931848e406e5f8b714a979763c6b798a6'
nm=0
res=json.loads((P/'original-result.json').read_bytes())
commit=res['source_commit'];prefix='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/'
if o.upstream:
 for n,r in res['source_blobs'].items():
  obj=commit+':'+prefix+n
  b=subprocess.check_output(['git','-C',o.upstream,'show',obj]);assert sha(b)==r['sha256']
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()==r['blob']
  lines=b.decode().splitlines()
  if n=='07-lifting.tex':
   assert 'rational kernel map' in lines[688] and 'conjugate lattices' in lines[712] and 'rational left' in lines[714] and 'right-lattice residues' in lines[761]
  if n=='02-symbols.tex': assert 'ordered rational basis' in lines[127] and 'their denominators' in lines[460]
  if n=='03-shift.tex': assert 'shift:left-class-formula' in lines[1157] and 'same right factors' in lines[1179]
# Check word denominator budgets by enumerating grade compositions, not Cartesian r tuples.
def comps(cap):
 yield ()
 for g in range(1,cap+1):
  for tail in comps(cap-g):yield (g,)+tail
rng=random.Random(198159);counts=dict(floors=0,graded=0,uniform=0,ut_mixed=0,ut_sharp=0)
for s in range(1,9):
 for _ in range(10):
  C=rng.randrange(1,7);L=rng.randrange(1,9);B=factorial(s)**3
  qs=[rng.randrange(1,11)for _ in range(s)]
  for uniform in (False,True):
   q=qs[0];Q=lambda h:q**h if uniform else prod(qs[j-1]**(h//j)for j in range(1,s+1))
   D=lambda i:L*(B*C*L)**(s-i)*Q(s-i);M=L**s*B**s*C**(s-1)*Q(s)
   for i in range(1,s+1):
    for k in range(i,s+1):
     for j in range(1,s+1):
      assert (s-i)//j-(s-k)//j >= (k-i)//j;counts['floors']+=1
     for js in comps(k-i):
      r=len(js)
      den=prod((q if uniform else qs[j-1])for j in js)
      assert D(i)%(D(k)*factorial(r)*C**r*den)==0
      assert D(i)%(D(k)*factorial(r)*(C*L)**r)==0
      counts['uniform' if uniform else 'graded']+=2
   for k in range(1,s+1):
    assert M%(D(k)*B*C**(k-1)*Q(k))==0
    for js in comps(k):
     r=len(js)
     if r:assert M%(D(k)*B*C**(r-1)*prod((q if uniform else qs[j-1])for j in js))==0
     if r>=2:assert prod(D(j)for j in js)%(D(k)*B*C**(r-1))==0
     counts['uniform' if uniform else 'graded']+=1
# Independent row/column elementary update implements conjugation by inverse moves directly.
for s in range(1,8):
 n=s+1
 assert sum((s-(j-i))for i,j in combinations(range(n),2))==s*(s*s-1)//3
 for q in (1,2,4,6,9):
  for i,j in combinations(range(n),2):
   A=[[F(rng.randrange(-9,10)) if a<b else F(0) for b in range(n)]for a in range(n)]
   r=i+s-j;agg=F(0)
   for bits in product((0,1),repeat=r):
    W=[row.copy()for row in A]
    # Left ascending product acts on matrix in descending order.
    for a in reversed(range(i)):
     z=F(bits[a],q)
     W[a]=[x+z*y for x,y in zip(W[a],W[a+1])]
    # Right ascending product adds column a to a+1 sequentially.
    for a in range(j,s):
     z=F(bits[i+a-j],q)
     for row in W:row[a+1]+=z*row[a]
    agg+=(-1)**(r-sum(bits))*W[0][-1]
   assert agg==A[i][j]/q**r;counts['ut_mixed']+=1
  for m in {1,q**s,max(1,q**s-1),2*q**s}:
   assert ((F(m,q)/q**(s-1)).denominator==1)==(m%q**s==0);counts['ut_sharp']+=1
result={'status':'PASS','primary':seal,'primary_members':nm,'sources':res['source_blobs'],'controls':counts,'scope':'Independent exact arithmetic and mathematical review; no Lean, no full sampler or stronger theorem.'}
expected=json.loads((P/'independent-result.json').read_bytes());expected['primary_members']=0
assert result==expected
result['source_verified']=bool(o.upstream)
print(json.dumps(result,sort_keys=True))
