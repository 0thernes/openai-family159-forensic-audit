from fractions import Fraction as F
from pathlib import Path
from math import prod,ceil,gcd
from itertools import product,combinations
import random,json,hashlib,subprocess
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
objects={}
for p in [base+'foundations/06-cube.tex',base+'foundations/06-normalized-cube.tex',base+'sections/02-paths.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159);checks=dict(restricted_projection=0,finite_kernel=0,box_domination=0,ambient_error=0,boolean_derivative=0,boolean_inversion=0,warm_volume=0,relative_cap=0,negative=0)
# E=[a,b] scalar jet; vector W span v=(1,k), ambient rows differing off W may factor.
for _ in range(500):
 a=rng.randrange(1,10);b=rng.randrange(-9,10);k=rng.randrange(-100,101);m=rng.randrange(1,10);t=rng.randrange(-20,21);u=rng.randrange(-20,21);x=F(rng.randrange(-20,21),m);y=F(rng.randrange(-20,21),m)
 # ambient lambda1/lambda2 restrictions equal t*a and t*b (per m)
 l1=(F(t*a-k*u,m),F(u,m));v2=rng.randrange(-20,21);l2=(F(t*b-k*v2,m),F(v2,m));mu=(l1[0]/a,l1[1]/a)
 actual=(l1[0]+k*l1[1])*x+(l2[0]+k*l2[1])*y;proj=(mu[0]+k*mu[1])*(a*x+b*y);assert actual==proj;assert all((v*m*a).denominator==1 for v in mu);checks['restricted_projection']+=1
 # ambient row may not annihilate arbitrary real kernel off W but equality only W.
# Finite cyclic torus projection surrogate via exact phase residues, no trig.
for a in range(2,9):
 for m in range(1,7):
  # represent R/(m*a) by integer grid of denominator a (total m*a*a points), x↦a*x mod cover
  N=m*a*a
  for out in range(0,N,a):
   pre=[x for x in range(N) if a*x%N==out];assert len(pre)==a
   phases={(F(x,a*m)%1) for x in pre};assert len(phases)==1 and next(iter(phases))==F(out,a*a*m)%1;checks['finite_kernel']+=1
# Domination mass product bump using exact piecewise linear cutoff (plateau, enough for estimate).
for H in range(1,100):
 p={x:max(0,min(F(1),2-abs(F(x,H)))) for x in range(-2*H,2*H+1)};Z=sum(p.values());assert Z<=5*H and all(p[x]/Z>=F(1,5*H) for x in range(-H,H+1));checks['box_domination']+=1
# Majorant absolute-difference triangle surrogate bound exactly.
for _ in range(200):
 D=F(rng.randrange(0,100),10);I=F(rng.randrange(0,100),10);err=F(rng.randrange(1,5),100);P=D+err*F(rng.randrange(-2,3),2);A=abs(P-I)+err;assert abs(D-I)<=A<=abs(D-I)+2*err;checks['ambient_error']+=1
# Jacobian column specialization both top degree and lower cardinalities.
for h in range(1,6):
 for q in range(0,6):
  for n in range(min(h,q)+1):
   for S in combinations(range(q),n):
    for w in product((0,1),repeat=q):
     if n<h: derivative=1; factors=list(S)
     else: derivative=w[S[0]];factors=list(S[1:]);assert n==h
     val=derivative*prod(w[r] for r in factors);assert val==prod(w[r] for r in S);checks['boolean_derivative']+=1
for q in range(0,7):
 N=2**q;jet=[rng.randrange(-10,11) for _ in range(N)];sites=[sum(jet[s] for s in range(N) if s&t==s) for t in range(N)];rec=[sum((-1)**(bin(t).count("1")-bin(s).count("1"))*sites[s] for s in range(N) if s&t==s) for t in range(N)];assert rec==jet;checks['boolean_inversion']+=N
for _ in range(300):
 ks=[rng.randrange(1,1000000) for i in range(rng.randrange(1,5))];R=F(rng.randrange(1,8),2);assert prod(2*int(R*k)+1 for k in ks)<=prod((2*R+1)*k for k in ks);checks['warm_volume']+=1
 # Relative cap excess: path supports χ=1, chart barχ, pointwise compare weighted μ to U.
 m=F(1,rng.randrange(2,100));B=F(rng.randrange(1,5));Cw=F(rng.randrange(1,5));bar=m*Cw;path=F(rng.randrange(0,500),10);cap=B*Cw;lhs=max(0,bar*path-cap)/bar;rhs=max(0,path-B/m);assert lhs==rhs;checks['relative_cap']+=1
# If arbitrary site functions inserted into Haar eq, can distinguish exact character/factor.
assert sum(F((-1)**x,2) for x in (0,1))==0 and sum(F((-1)**x*(-1)**x,2) for x in (0,1))==1;checks['negative']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='exact finite Fourier factoring, majorant algebra, Boolean minor and relative cap controls; not proof of full integrated source or Lean'),indent=2))
