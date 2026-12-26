from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import prod,ceil,log2
import json,hashlib,subprocess,random
# Immutable source object metadata; no source bytes replayed in offline mode.
pin='3344da59991ed94f9ba711217b29c1d760badfa6'
objects={'preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/04-scalar.tex': {'git_blob': '3c4adab00ccdb05915f1f2200ffa1901df5892b9', 'sha256': 'cb721b74e2b7ca1aa7ce7e8a252660cdac1fe6b002650dbefd3d93cc1eabfd13'}, 'preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/04-return.tex': {'git_blob': '65e37879077e4c16d9a3375ba80b56e28c2ad44d', 'sha256': 'bb35da0185cfc917de68f05843395771f3600624c0418b4a1926f3877a6ee76b'}, 'preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/07-extraction.tex': {'git_blob': '807467dbaf236244cf602f51e71a400a87790b7d', 'sha256': '95e6bec9676eed76af65259d41a56a8b4024c9db1713a92f4e711f813e41891e'}}
rng=random.Random(159);checks=dict(concentration=0,formal_jacobian=0,hensel=0,origin_bijection=0,mixed_center=0,proportional=0,forward=0,negative=0)
def ceil_log2(x):
 n=0
 while 2**n<x:n+=1
 return n
for _ in range(100):
 ell=rng.randrange(1,10);J=rng.randrange(1,20);D=rng.randrange(1,20);c=F(1,rng.randrange(4,50));N=max(3*ell,4*ell+2*J+28+ceil_log2(12*ell*c**-5),D+2*ell+24+ceil_log2(2*c**-3))
 for p in (2,3,5,7):
  eps=c/p**2;bad=6*ell*c**-2*F(p)**(4*ell-N+2*J+4)+F(p)**(D+2*ell-N);assert bad<=c**3*F(p)**-24;assert c*c*F(p)**-22+c**3*F(p)**-24/2<=c*F(p)**-10;checks['concentration']+=2
# b(x,r)=x1+x3+x1*x4+x2*x5 plus higher-digit perturbation to linear x1.
# V0=(e1,e2), ell=2, derivative columns from x3,x4,x5 give 1,s,h, Jacobian rank J=5.
# Formal coefficients for x+V(s,h), subtract b(x), subtract s.
def coeff(v,x,p,extra=0):
 a,b=v; y1,y2,y3,y4,y5=x;L=1+extra
 return tuple(z%p for z in [L*a[0]+a[2]+y1*a[3]+y4*a[0]+y2*a[4]+y5*a[1]-1,L*b[0]+b[2]+y1*b[3]+y4*b[0]+y2*b[4]+y5*b[1],a[0]*a[3]+a[1]*a[4],a[0]*b[3]+b[0]*a[3]+a[1]*b[4]+b[1]*a[4],b[0]*b[3]+b[1]*b[4]])
V0=((1,0,0,0,0),(0,1,0,0,0))
def rankmod(cols,p):
 A=[list(row) for row in zip(*cols)];r=0
 for j in range(len(cols)):
  i=next((i for i in range(r,len(A)) if A[i][j]%p),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r];inv=next(a for a in range(1,p) if a*A[r][j]%p==1);A[r]=[(a*inv)%p for a in A[r]]
  for i in range(len(A)):
   if i!=r:
    c=A[i][j];A[i]=[(a-c*b)%p for a,b in zip(A[i],A[r])]
  r+=1
  if r==len(A):break
 return r
for p in (2,3,5):
 for x1,x2 in product(range(p),repeat=2):
  x=(x1,x2,0,0,0);assert coeff(V0,x,p)==(0,)*5;cols=[]
  for i in range(10):
   # formal first derivative via finite p-adic lift difference over mod p²
   v=[list(a) for a in V0];v[i//5][i%5]+=p;c0=coeff(V0,x,p*p);c1=coeff(v,x,p*p);cols.append([(b-a)//p%p for a,b in zip(c0,c1)])
  assert rankmod(cols,p)==5;checks['formal_jacobian']+=1
# Enumerate all binary next digits for selected reduction, arbitrary compatible higher digits of basepoint/coefficient.
for _ in range(8):
 x=(rng.randrange(4),rng.randrange(4),2*rng.randrange(2),2*rng.randrange(2),2*rng.randrange(2));extra=2*rng.randrange(2);count=0
 for t in product(range(2),repeat=10):
  v=[tuple(a+2*b for a,b in zip(V0[k],t[5*k:5*(k+1)])) for k in range(2)]
  count+=coeff(v,x,4,extra)==(0,)*5
 assert count==2**(10-5);checks['hensel']+=1
# Exact arbitrary-origin selected section bijection for b(x,r)=x1+r in finite rings, V satisfying plane constraints (x2 free).
for M in (2,3,4,6,8,9):
 for B,r in product(range(M),repeat=2):
  # V rows first (1,-1); second arbitrary, no rank restriction needed in this test.
  for v1,v2 in product(range(M),repeat=2):
   for x2 in range(M):
    x=((B-r)%M,x2);a=((x[0]-B+r)%M,(x2-v1*B-v2*r)%M);assert a[0]==0 and ((a[0]+B-r)%M,(a[1]+v1*B+v2*r)%M)==x;checks['origin_bijection']+=1
# Exact mixed-center removes constant coefficient and permits arbitrary site insertion.
for p in range(2,11):
 for t in range(p):
  Fsite=[F(rng.randrange(0,10),10) for _ in range(p)];flag=[rng.randrange(2) for i in range(p)];lhs=sum(flag[z]*Fsite[(c+z*t)%p] for c,z in product(range(p),repeat=2))/p**2;rhs=F(sum(flag),p)*sum(Fsite)/p;assert lhs==rhs;checks['mixed_center']+=1
# Conditional slope flag can be 1 while overall tiny; arbitrary F without center mixing can correlate flag.
slopes=list(range(100));bad=[v for v in slopes if v==0];assert F(len(bad),len(slopes))==F(1,100) and F(sum(v==0 for v in bad),len(bad))==1;assert sum(F(x*x,2) for x in (0,1))==F(1,2)>F(1,2)*F(1,2);checks['negative']+=1
for _ in range(200):
 c=F(rng.randrange(1,4),20);a=F(rng.randrange(1,20),20);P,Q=F(rng.randrange(1,20),20),F(rng.randrange(0,20),20);W=1-2*c;Wp=1+2*c;apr=a*W/Wp;assert W*P-apr*Wp*Q==W*(P-a*Q);checks['proportional']+=1
 D=rng.randrange(1,10);eta=F(1,10);e=eta/(6*D);t=1-D*e
 for i in range(D):t=(1-e)*t-e
 s=a*t
 for i in range(D):s=(1-e)*s-e*a
 assert t>=1-3*D*e and s>=(1-5*D*e)*a>=(1-eta)*a;checks['forward']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='exact selected-plane constants, formal Jacobian/Hensel and finite-ring section controls, center mixing and forward recurrence; not full theorem or Lean'),indent=2))
