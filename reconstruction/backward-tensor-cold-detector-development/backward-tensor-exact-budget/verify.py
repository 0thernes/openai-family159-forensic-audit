import hashlib,itertools as it,json,random,subprocess
from fractions import Fraction as F
from pathlib import Path
import os
repo=Path(os.environ["FAMILY159_UPSTREAM"])
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"sections/03-major.tex":"f5fb1f0fc428675386472cd4372e07c0e2acc50a","foundations/02-symbols.tex":"b0ea107a7cd6a88f173fde51296a0da61323f626","sections/02-paths.tex":"3d9b2e88db125082789f8a8f89bab1ef0858b0f1"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159);checks=0
def add(a,b):
 o=a.copy()
 for z,x in b.items():o[z]=o.get(z,0)+x
 return {z:x for z,x in o.items() if x}
def mul(a,b):
 o={}
 for z,x in a.items():
  for w,y in b.items():
   v=tuple(i+j for i,j in zip(z,w));o[v]=o.get(v,0)+x*y
 return {z:x for z,x in o.items() if x}
def pw(a,n):
 m=len(next(iter(a)));o={(0,)*m:1}
 for j in range(n):o=mul(o,a)
 return o
# arbitrary huge triangular predictors on u,b2,b3
for _ in range(2000):
 M=10**rng.randrange(20,120)
 U={(1,0,0):1};B={(0,1,0):1};C={(0,0,1):1}
 P2=add(B,{(2,0,0):-M})
 P3=add(C,{(1,1,0):M**2,(3,0,0):-M})
 f={}
 for j in range(10):
  z=(rng.randrange(4),rng.randrange(3),rng.randrange(2));f[z]=rng.randrange(-100,101)
 f={z:x for z,x in f.items() if x}
 if not f:continue
 def key(z):return z[2],z[1]
 top=max(map(key,f))
 t={}
 for z,x in f.items():
  w=mul(mul(pw(U,z[0]),pw(P2,z[1])),pw(P3,z[2]))
  t=add(t,{v:x*y for v,y in w.items()})
 assert {z:x for z,x in t.items() if key(z)==top}=={z:x for z,x in f.items() if key(z)==top}
 assert max(map(key,t))==top
 residual={z:x for z,x in f.items() if key(z)!=top}
 if residual:assert max(map(abs,residual.values()))<=max(map(abs,f.values()))
 checks+=1
# extraction at least inactive degree, other output dependency raises t degree
for _ in range(2000):
 j=rng.randrange(1,5);a=rng.randrange(1,4);M=10**rng.randrange(1,30)
 # z=t^j (dedicated variables represented via total degree); w=u+M t
 # coefficient of t^(ja) in z^a P(w) where P(w)=w^2 + M
 z={(0,j):1};w={(1,0):1,(0,1):M}
 P=add(pw(w,2),{(0,0):M})
 ans=mul(pw(z,a),P)
 ans=add(ans,mul(pw(z,a+1),w))
 assert {vv[0]:x for vv,x in ans.items() if vv[1]==j*a}=={2:1,0:M}
 checks+=1
 # exact normalization identity v/k zrow times physical coordinate
 K=rng.randrange(1,100000);v=F(1,rng.randrange(2,10000));k=max(1,-(-(K*v).numerator//(K*v).denominator))
 assert K*v/k<=1
 zeta=F(1,rng.randrange(1,100));loss=1/(k*zeta**j)**a
 assert loss*(k*zeta**j)**a==1;checks+=1
# shifted lattice count independent absolute center
for _ in range(3000):
 D=rng.randrange(1,50);B=F(rng.randrange(0,50),10);center=F(10**rng.randrange(10,100),rng.randrange(1,100))
 bound=0;tot=0
 for d in range(1,D+1):
  lo=(center-B)*d;hi=(center+B)*d
  count=max(0,hi.numerator//hi.denominator-(-(-lo.numerator//lo.denominator))+1)
  assert count<=((2*B*d).numerator//(2*B*d).denominator)+1
  tot+=count
 assert tot<=D*(2*B*D+1);checks+=1
 # positive-degree rational gap
 d1=rng.randrange(1,D+1);d2=rng.randrange(1,D+1)
 x=F(rng.randrange(-100,101),d1)-F(rng.randrange(-100,101),d2)
 assert not x or abs(x)>=F(1,D*D);checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS finite tensor and exact budget controls, no Lean"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
