import hashlib,itertools as it,json,random,subprocess,math
from fractions import Fraction as F
from pathlib import Path
import os
repo=Path(os.environ["FAMILY159_UPSTREAM"])
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"foundations/06-cube.tex":"81c4c28d0812f30a334e8eb3df2563fb792aba24","sections/02-paths.tex":"3d9b2e88db125082789f8a8f89bab1ef0858b0f1"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159);checks=0
def prod(xs):
 n=1
 for x in xs:n*=x
 return n
def subsets(q,h):
 return [frozenset(a) for k in range(min(q,h)+1) for a in it.combinations(range(1,q+1),k)]
# independent direct vertex evaluations and Boolean Mobius transform
for h in range(1,5):
 for q in range(5):
  S=subsets(q,h)
  for _ in range(40):
   X=[[rng.randrange(-4,5) for a in range(q+1)] for l in range(h)]
   Y={s:0 for s in S}
   for a in it.product(range(q+1),repeat=h):
    Y[frozenset(j for j in a if j)]+=prod(X[l][j] for l,j in enumerate(a))
   for bits in it.product(range(2),repeat=q):
    w=frozenset(a+1 for a,b in enumerate(bits) if b)
    assert sum(v for s,v in Y.items() if s<=w)==prod(row[0]+sum(row[j] for j in w) for row in X)
    checks+=1
   # full selected scalar coefficient, via independent alternating differences.
   xi={s:rng.randrange(-10,11) for s in S}
   for s in S:
    a=list(sorted(s))+[0]*(h-len(s))
    val=0
    for bits in it.product(range(2),repeat=h):
     Z=[row[:] for row in X]
     for l,j in enumerate(a):Z[l][j]=bits[l]
     term=sum(xi[frozenset(j for j in aa if j)]*prod(Z[l][j] for l,j in enumerate(aa)) for aa in it.product(range(q+1),repeat=h))
     val+=(-1)**(h-sum(bits))*term
    assert val==xi[s];checks+=1
# Shifted major rational vector grid count 1D with modular wraps.
for K in range(1,30):
 for H in range(1,12):
  R=3;n=R*K
  for _ in range(8):
   d=rng.randrange(1,H+1);a=rng.randrange(d)
   actual=sum(min(abs(F(k,n)-F(a,d)),1-abs(F(k,n)-F(a,d)))<=F(H,K) for k in range(n))
   assert actual<=2*R*H+3;checks+=1
# Exact dyadic finite geometric tail
for _ in range(5000):
 E=rng.randrange(1,40); J=2*E+rng.randrange(1,20)
 l0=rng.randrange(0,6); last=l0+rng.randrange(0,12)
 terms=sum(F(1,2**(ell*(J-E))) for ell in range(l0,last+1))
 assert terms<=F(1,2**(l0*(J-E)))/(1-F(1,2**(J-E)));checks+=1
 # Exact cutoff model K=2^(P0 k), B'=2^b
 P0=rng.randrange(1,8);dim=rng.randrange(1,6);b=rng.randrange(0,4);k=rng.randrange(b+1,b+8)
 K=2**(P0*k);B=2**b; z=F(1,2**(k-b));J=2*P0*dim+1
 assert K**dim*z**J<=(2*B)**(P0*dim)*z**(J-P0*dim);checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS finite algebraic controls, no Lean"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
