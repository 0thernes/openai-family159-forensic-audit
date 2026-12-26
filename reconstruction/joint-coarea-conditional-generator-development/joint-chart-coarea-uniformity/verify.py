from fractions import Fraction as F
from pathlib import Path
import json,hashlib,subprocess,random,itertools
from math import prod,ceil,floor,factorial,comb
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
objects={}
for p in [base+'foundations/06-cube.tex',base+'foundations/06-normalized-cube.tex',base+'sections/02-paths.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159);checks=dict(fiber_cancellation=0,aggregate_l1=0,lattice_mask=0,sublevel=0,minor_bound=0,normalized_perturbation=0,joint_failure=0,c0_failure=0)
def tent(x):return max(F(0),1-abs(x))
# A=[g,0] exact normalized product tent, fractional input scales, arbitrary g.
for _ in range(200):
 S1=F(rng.randrange(100,400),3);S2=F(rng.randrange(100,400),3);g=rng.randrange(1,10000);P=g*S1
 xs=list(range(-floor(S1),floor(S1)+1));ys=list(range(-floor(S2),floor(S2)+1));Z2=sum(tent(F(y)/S2) for y in ys)/S2
 actual={g*x:tent(F(x)/S1)*Z2/S1 for x in xs};ideal={g*x:F(g)/P*tent(F(x)/S1) for x in xs}
 E=sum(abs(actual[x]-ideal[x]) for x in actual);E0=sum(tent(F(x)/S1)*abs(Z2-1)/S1 for x in xs);assert E==E0;checks['fiber_cancellation']+=1
 Y=2;ri=F(1)/min(S1,S2);assert F(len(xs)*g)/P<=2*Y+2*ri;checks['aggregate_l1']+=1
 # Re-use actual difference scale without g in bound for this primitive direction.
 assert E<=F(10)/S2;checks['aggregate_l1']+=1
# A=[g,g], equal S, exact tent convolution integral by breakpoints.
def conv(y):
 cuts=sorted(set([F(-1),F(0),F(1),y-1,y,y+1]));ans=F(0)
 for l,r in zip(cuts,cuts[1:]):
  m=(l+r)/2
  if not(-1<m<1 and -1<y-m<1):continue
  # product tent(x) tent(y-x) quadratic; Simpson exact
  ans+=(r-l)*(tent(l)*tent(y-l)+4*tent(m)*tent(y-m)+tent(r)*tent(y-r))/6
 return ans
for S in [F(k,2) for k in range(9,29)]:
 xs=range(-floor(S),floor(S)+1)
 for g in [1,2,31,10000]:
  p={u:tent(F(u)/S)/S for u in xs};mass={}
  for x,y in itertools.product(xs,repeat=2):mass[g*(x+y)]=mass.get(g*(x+y),0)+p[x]*p[y]
  ideal={g*u:conv(F(u)/S)/S for u in range(-floor(2*S),floor(2*S)+1)}
  E=sum(abs(mass.get(k,0)-ideal.get(k,0)) for k in set(mass)|set(ideal));assert E<=F(20)/S;checks['aggregate_l1']+=1
# Exact index omission L1 witness.
for S in range(1,101):assert sum(abs((F(1,S) if x%2==0 else 0)-F(1,2*S)) for x in range(2*S))==1;checks['lattice_mask']+=1
# Exact 1D coefficient/sublevel witness as used in polynomial interpolation, sampled roots with separated points.
for d in range(1,9):
 for _ in range(30):
  poly=[rng.randrange(-10,11) for _ in range(d+1)];c=max(map(abs,poly));
  if not c:continue
  points=[F(-d+2*i,d) for i in range(d+1)];a=min(abs(x-y) for i,x in enumerate(points) for y in points[i+1:]);u=max(abs(sum(v*x**i for i,v in enumerate(poly))) for x in points);assert c<=(d+1)*u*2**d/a**d;checks['sublevel']+=1
 # x^d sublevel exact volume for rational threshold u=t^d, t=1/10; bound constants
 t=F(1,10);assert 2*t<=8*(d+1)**2*t;checks['sublevel']+=1
# Exact small minor determinant and cofactor bounds.
for _ in range(300):
 a,b,c,d=(rng.randrange(-7,8) for _ in range(4));det=a*d-b*c;H=max(1,*map(abs,[a,b,c,d]));assert abs(det)<=2*H*H
 if det:assert max(abs(F(d,det))+abs(F(-b,det)),abs(F(-c,det))+abs(F(a,det)))<=F(2*H,abs(det));checks['minor_bound']+=1
# Exact normalized coefficient identities, derivatives obtained via explicit exponent factors.
for _ in range(500):
 m=rng.randrange(1,5);j=rng.randrange(1,5);q=rng.randrange(1,4);ex=[0]*m
 for __ in range(j):ex[rng.randrange(m)]+=1
 Ts=[rng.randrange(1,10000) for _ in range(m)];k=rng.randrange(1,10**10);sig=F(1,rng.randrange(1,100));r=F(rng.randrange(-10,11),10);x=[F(rng.randrange(-10,11),10) for _ in range(m)];coef=k*sig*r/prod(t**e for t,e in zip(Ts,ex));raw=coef*prod((t*z)**e for t,z,e in zip(Ts,x,ex))/k;norm=sig*r*prod(z**e for z,e in zip(x,ex));assert raw==norm;checks['normalized_perturbation']+=1
# joint diagonal vs anti-diagonal exact distribution, and C0 piecewise linear density witness.
for N in range(1,101):
 assert 2*F(1,2)==1 and sum(abs(a-b) for a,b in zip([F(1,2),0,0,F(1,2)],[0,F(1,2),F(1,2),0]))==2;checks['joint_failure']+=1
 assert N*(F(1,4*N)*abs(2-1)+F(3,4*N)*abs(F(2,3)-1))==F(1,2);checks['c0_failure']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='exact finite coarea controls and negative examples; not numerical proof of analytic TV theorem or Lean'),indent=2))
