import hashlib,itertools as it,json,random,subprocess,math
from fractions import Fraction as F
from pathlib import Path
import os
repo=Path(os.environ["FAMILY159_UPSTREAM"])
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"foundations/06-cube.tex":"81c4c28d0812f30a334e8eb3df2563fb792aba24","foundations/06-normalized-cube.tex":"6857985cae7fa0859a2148bfb1e30d5c9d793aa7"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159);checks=0
def prod(xs):
 n=1
 for x in xs:n*=x
 return n
for h in range(1,5):
 for q in range(4):
  subs=[frozenset(a) for k in range(min(h,q)+1) for a in it.combinations(range(1,q+1),k)]
  for _ in range(25):
   X=[[rng.randrange(-4,5) for a in range(q+1)] for l in range(h)]
   xi={s:rng.randrange(-10,11) for s in subs};c=rng.choice([-4,-2,1,3])
   for s in subs:
    if len(s)<h: a=[0]+sorted(s)+[0]*(h-1-len(s))
    else:a=sorted(s)
    # alternating derivative over every selected coordinate, with first
    # difference explicitly the derivative in selected first-factor input
    def deriv(Z):
     return c*sum(xi[frozenset(j for j in aa if j)]*prod(Z[l][j] for l,j in enumerate(aa) if l>0) for aa in it.product(range(q+1),repeat=h) if aa[0]==a[0])
    val=0
    for bits in it.product(range(2),repeat=h-1):
     Z=[row[:] for row in X]
     for l,j in enumerate(a[1:],start=1):Z[l][j]=bits[l-1]
     val+=(-1)**(h-1-sum(bits))*deriv(Z)
    assert val==c*xi[s];checks+=1
def trans(a):return [list(x) for x in zip(*a)]
def mul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def inv(a):
 n=len(a); m=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
 for j in range(n):
  k=next((i for i in range(j,n) if m[i][j]),None)
  if k is None:return None
  m[j],m[k]=m[k],m[j];p=m[j][j];m[j]=[x/p for x in m[j]]
  for i in range(n):
   if i!=j:
    p=m[i][j];m[i]=[x-p*y for x,y in zip(m[i],m[j])]
 return [row[n:] for row in m]
for _ in range(1500):
 m=rng.randrange(1,5);n=rng.randrange(m,m+5)
 A=[[F(rng.randrange(-5,6),rng.randrange(1,5)) for j in range(n)] for i in range(m)]
 Atr=trans(A);G=mul(A,Atr);Gi=inv(G)
 if Gi is None:continue
 R=mul(Atr,Gi)
 assert mul(A,R)==[[F(i==j) for j in range(m)] for i in range(m)];checks+=1
 # derivative inverse identity -G^-1 G' G^-1
 Ap=[[F(rng.randrange(-3,4)) for j in range(n)] for i in range(m)]
 def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
 Gp=add(mul(Ap,Atr),mul(A,trans(Ap)))
 Gip=[[-x for x in row] for row in mul(mul(Gi,Gp),Gi)]
 Rp=add(mul(trans(Ap),Gi),mul(Atr,Gip))
 assert add(mul(Ap,R),mul(A,Rp))==[[0]*m for i in range(m)];checks+=1
for _ in range(2000):
 h=rng.randrange(2,10);m=rng.randrange(1,50);E=rng.randrange(1,9)
 J=(h-1)*(m+E)
 assert F(J,h-1)-m==E;checks+=1
 k=F(1,rng.randrange(1,1000));M=rng.randrange(1,100)
 assert (1+2*M/k)**m <= ((1+2*M)/k)**m;checks+=1
# Conditional dependence negative control
support=[(x,y) for x,y in it.product(range(2),repeat=2) if x+y==1]
EX=F(sum(x for x,y in support),len(support)); EY=F(sum(y for x,y in support),len(support))
EXY=F(sum(x*y for x,y in support),len(support));assert EXY-EX*EY==F(-1,4);checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS finite tensor/right-inverse controls, no Lean"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
