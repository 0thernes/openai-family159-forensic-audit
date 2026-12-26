import json,hashlib,subprocess,itertools,random
from fractions import Fraction as F
from pathlib import Path
from math import prod,factorial,comb
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/'
objects={}
for p in [base+'02-symbols.tex',base+'05-constrained.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159);checks=dict(fejer=0,cube=0,stride=0,difference=0,rank_restoration=0,normalizer=0,negative=0)
for k in range(1,65):
 c={j:F(k-abs(j),k) for j in range(1-k,k)};I=sum(v*v for v in c.values());assert I==F(2*k*k+1,3*k)
 d={j:sum(v*c.get(j-i,0) for i,v in c.items())/I for j in range(2-2*k,2*k-1)};assert d[0]==1 and all(0<=x<=1 for x in d.values()) and len(d)==4*k-3;assert F(17,16)/I <=F(51,32*k)<F(2,k);checks['fejer']+=len(d)+3
# q=2 affine cube with nonzero determinant, random integer transforms and shifts.
for _ in range(200):
 m=4;q=2;t0=[rng.randrange(-4,5) for i in range(m)];E=[[rng.randrange(-4,5) for _ in range(q)] for i in range(m)];D=E[0][0]*E[1][1]-E[0][1]*E[1][0]
 if not D:continue
 sites=[tuple(t0[i]+sum(E[i][j]*w[j] for j in range(q)) for i in range(m)) for w in itertools.product(range(2),repeat=q)];L=max(1,max(abs(x) for t in sites for x in t));bound=(m+q+2)**2*factorial(q)*(2*L+1)**(q+2)
 A1=(-E[1][1]*t0[0]+E[0][1]*t0[1],E[1][1],-E[0][1],0,0);A2=(E[1][0]*t0[0]-E[0][0]*t0[1],-E[1][0],E[0][0],0,0)
 for i in (2,3):
  Z=tuple(D*((-t0[i]) if j==0 else int(j==i+1))-E[i][0]*A1[j]-E[i][1]*A2[j] for j in range(m+1));assert max(abs(x) for x in Z)<=bound
  for t in sites:assert sum(x*y for x,y in zip(Z,(1,)+t))==0;checks['cube']+=1
 for t in sites:
  for A in (A1,A2):
   v=sum(x*y for x,y in zip(A,(1,)+t));assert v*(v-D)==0;checks['cube']+=1
# Exact discrete tent bump with Lip=1, b=1/2 and interval length1.
for _ in range(500):
 Q=rng.randrange(1,8);S=rng.randrange(2*Q,20*Q);r=rng.randrange(Q);a=F(rng.randrange(-10,11),3);u=Q*rng.randrange(-S//Q+1,S//Q+1)
 if abs(u)>S:continue
 z=range(-3*S-20,3*S+21);w={x:max(F(0),1-abs(F(x)-a)/S) for x in z if x%Q==r};N=sum(w.values());assert N>=F(S,4*Q)
 err=sum(abs(w.get(x,0)-w.get(x-u,0)) for x in z)/N;assert err<=20*F(abs(u),S);checks['stride']+=1
# Multidifference exactly isolates degree h in arbitrary univariate polynomial along h independent shifts.
for _ in range(500):
 h=rng.randrange(1,6);x=rng.randrange(-10,11);a=[rng.randrange(-4,5) for j in range(h+1)];w=[rng.randrange(-5,6) for j in range(h)];wp=[rng.randrange(-5,6) for j in range(h)];Q=rng.randrange(1,6)
 v=0
 for signs in itertools.product(range(2),repeat=h):
  y=x+Q*sum(w[j] if signs[j] else wp[j] for j in range(h));v+=(-1)**(h-sum(signs))*sum(a[k]*y**k for k in range(h+1))
 assert v==a[h]*factorial(h)*Q**h*prod(w[j]-wp[j] for j in range(h));checks['difference']+=1
 D=rng.randrange(1,12);H=[rng.randrange(2*D*Q,100*D*Q) for j in range(3)];U=[x//(D*Q) for x in H];nu=[0]*3
 for j in range(h):nu[rng.randrange(3)]+=1
 assert F(1,prod(U[i]**nu[i] for i in range(3)))<=F((2*D*Q)**h,prod(H[i]**nu[i] for i in range(3)));checks['rank_restoration']+=1
for K in range(1,100):
 eta=F(1,K+1);eps=eta/(16*K);assert 6*K*eps/(1-3*K*eps)<=F(6,13)*eta;checks['normalizer']+=1
# real site factoring is not enough on original torus: x=0,1/2 same doubled image, opposite char.
assert (2*F(0))%1==(2*F(1,2))%1 and F(0)%1!=F(1,2)%1;checks['negative']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='finite coefficient algebra, tent translate bounds, difference and rank arithmetic; not analytic step-drop or Lean verification'),indent=2))
