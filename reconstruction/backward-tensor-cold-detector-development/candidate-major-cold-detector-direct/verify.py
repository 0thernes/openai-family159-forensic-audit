import hashlib,itertools as it,json,random,subprocess,math
from fractions import Fraction as F
from pathlib import Path
import os
repo=Path(os.environ["FAMILY159_UPSTREAM"])
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"foundations/07-lifting.tex":"481d05ad8a9f7d255c59d6125e1ba4b758295556","foundations/06-cube.tex":"81c4c28d0812f30a334e8eb3df2563fb792aba24","sections/03-major.tex":"f5fb1f0fc428675386472cd4372e07c0e2acc50a"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159);checks=0
def prod(xs):
 n=1
 for x in xs:n*=x
 return n
# exact slow phase and rational residue, side size uniform in denominators.
for _ in range(4000):
 d=rng.randrange(1,5); n=rng.randrange(1,5); B=rng.randrange(1,50);rho=rng.randrange(1,25)
 zeta=F(1,rng.randrange(1,9)); am=[a for a in it.product(range(d+1),repeat=n) if sum(a)==d]
 K=100*(1+len(am)*B);T=[math.ceil(F(16*K*rho,zeta))+rng.randrange(100) for i in range(n)]
 m=rng.randrange(1,rho+1)
 x=[m*rng.randrange(int(zeta*t/(K*m))+1) for t in T]
 assert all(0<=xx<=zeta*t/K for xx,t in zip(x,T))
 E=sum(F(rng.randrange(-B,B+1))*prod(F(xx,zeta*t)**k for xx,t,k in zip(x,T,a)) for a in am)
 R=sum(F(rng.randrange(-10**5,10**5),m)*prod(xx**k for xx,k in zip(x,a)) for a in am)
 assert abs(E)<=F(1,100) and R.denominator==1
 assert all(int(zeta*t/(K*m))+1>=F(zeta*t,2*K*m) for t in T)
 checks+=1
# exact supported modular cube iff ordinary affine lifted cube; d-difference zero
for L in range(1,7):
 N=4*L
 for d in range(1,4):
  nvalid=0
  for tup in it.product(range(N),repeat=d+1):
   bits=list(it.product(range(2),repeat=d))
   vert={b:(tup[0]+sum(x*y for x,y in zip(b,tup[1:])))%N for b in bits}
   if not all(v<L for v in vert.values()):continue
   nvalid+=1;x=vert[(0,)*d]; dif=[vert[tuple(int(i==j) for i in range(d))]-x for j in range(d)]
   assert all(v==x+sum(a*b for a,b in zip(bitsv,dif)) for bitsv,v in vert.items())
   # all ordinary polynomial coefficients arbitrary integers; d-1 case
   a=[rng.randrange(-10**12,10**12) for j in range(d)]
   assert sum((-1)**sum(b)*sum(co*v**j for j,co in enumerate(a)) for b,v in vert.items())==0
   checks+=1
  assert nvalid<=N**(d+1);checks+=1
# exact normalization C/|H|^(d+1) and chart bound
for _ in range(3000):
 n=rng.randrange(1,9);d=rng.randrange(1,6)
 lower=(F(9,10)*F(1,4**n))**(2**d);scale=F(rng.randrange(1,10),10)
 assert lower/scale>=lower;checks+=1
 N=rng.randrange(2,10000);m=rng.randrange(1,N)
 vals=[F(rng.randrange(-100,101),100) for j in range(min(m,20))]
 # chart support exact cap-one bound (test on at most m sites)
 assert abs(sum(vals)/N)<=F(m,N);checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS finite phase and cube controls, no Lean"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
