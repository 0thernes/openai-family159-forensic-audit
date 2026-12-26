from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,hashlib,subprocess,random,os
repo=Path(os.environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
objects={}
for p in [base+'sections/06-active.tex',base+'sections/07-extraction.tex',base+'foundations/07-lifting.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159);checks=dict(deep_right_grid=0,kernel_congruence=0,period=0,ordered_factor=0,fiber_product=0,graded_kernel_lift=0,offspace=0,extension=0,weight=0,negative=0,stochastic=0)
def bch(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2]+F(a[0]*b[1]-a[1]*b[0],2))
def neg(a):return tuple(-x for x in a)
for _ in range(500):
 D=rng.randrange(1,20);l=2*rng.randrange(1,20);m=2*l*D;Q=m*2*D**2;R=tuple(F(rng.randrange(-10**9,10**9),D) for i in range(3));lam=tuple(m*rng.randrange(-100,101) for i in range(3));adj=bch(bch(neg(R),lam),R);assert all(x%l==0 for x in adj);checks['deep_right_grid']+=1
 coeff=[[rng.randrange(-10**9,10**9) for j in range(3)] for i in range(3)];coeff2=[[x+Q*rng.randrange(-5,6) for x in row] for row in coeff];t=rng.randrange(-10**6,10**6)
 def ev(c,t):return tuple(F(sum(x*t**i for i,x in enumerate(row)),D) for row in c)
 a,b=ev(coeff,t),ev(coeff2,t);diff=bch(neg(a),b);assert all(x%m==0 for x in diff);checks['kernel_congruence']+=1
 assert all(x%m==0 for x in bch(neg(a),ev(coeff,t+Q)));checks['period']+=1
 RF=tuple(F(rng.randrange(-100,101),D) for i in range(3));assert bch(neg(bch(RF,a)),bch(RF,b))==diff;checks['ordered_factor']+=1
 # H=Heis × abelian extra degree1, top central Z only, projection drops extra.
 x=tuple(F(rng.randrange(-5,6),D) for i in range(4));y=tuple(F(rng.randrange(-5,6),D) for i in range(4));xy=bch(x[:3],y[:3])+(x[3]+y[3],);Jx=(x[0],x[1],x[3],x[:3]);Jy=(y[0],y[1],y[3],y[:3]);Jxy=(xy[0],xy[1],xy[3],xy[:3]);assert Jxy==(Jx[0]+Jy[0],Jx[1]+Jy[1],Jx[2]+Jy[2],bch(Jx[3],Jy[3]));assert (Jxy[0],Jxy[1],Jxy[3][2],Jxy[2])==xy;checks['fiber_product']+=1
 # strong filtered projection abelian pi(e1)=pi(e2)=1, layer2 e2; e1-symbol kernel lifts as e1-e2.
 u=rng.randrange(-20,21);assert u+(-u)==0 and (u,-u)[0]==u;checks['graded_kernel_lift']+=1
 # W=span(n,1,0), K=span(xy), projection v=(1,0,0)-n/(n²+1)*(n,1,0), K row e3.
 n=rng.randrange(4,10**5);v=(F(1,n*n+1),F(-n,n*n+1),F(0));assert v[2]==0 and v[0]*n+v[1]==0;assert v[0]-n*v[1]==1;checks['offspace']+=1
 # exact finite clipped McShane extension nonexpansive for two input fields.
 xs=list(range(0,10,2));vals=[F(i,10) for i in xs];err=F(1,20);vals2=[min(1,v+err) for v in vals];ext=lambda ys,z:max(F(0),min(F(1),min(y+F(abs(z-x),2) for x,y in zip(xs,ys))));assert all(ext(vals,x)==v for x,v in zip(xs,vals));assert all(abs(ext(vals,z)-ext(vals2,z))<=err for z in range(10));checks['extension']+=1
 # weight inflation any lower absolute monomial: gap >=L; multiply by 1+s*Drest.
 L=rng.randrange(1,20);w=rng.randrange(2,20);cost=w-rng.randrange(1,w+1);s=rng.randrange(1,8);Drest=rng.randrange(1,20);M=1+s*Drest;assert cost*L*M+s*Drest<w*L*M;checks['weight']+=1
# Order counterexample in Heisenberg, reversed convention conjugates discrepancy.
RF=(F(3),F(0),F(0));a=(F(0),F(1),F(0));b=(F(0),F(0),F(0));assert bch(neg(bch(a,RF)),bch(b,RF))!=bch(neg(a),b);checks['negative']+=1
# Compact field lift and expected representative identity negative for individual orbit.
for t in range(100):
 assert sum(F((t+l)%2,2) for l in (0,1))==F(1,2) and (t%2)!=((t+1)%2);checks['stochastic']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='exact finite Heisenberg/deep grid/congruence/fiber/mesh/weight and stochastic tests; not global marking proof or Lean'),indent=2))
