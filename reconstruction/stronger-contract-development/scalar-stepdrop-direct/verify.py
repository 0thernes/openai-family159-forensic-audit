from fractions import Fraction as F
from pathlib import Path
import json,hashlib,subprocess,random,itertools
from math import factorial,comb,ceil,prod
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/'
objects={}
for p in [base+'02-symbols.tex',base+'05-constrained.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159)
def dist(t):
 f=t%1;return min(f,1-f)
def schedule(t,d):
 Q=[];E=[];T=[]
 for _ in range(d):
  T.append(t);q=ceil(4/t);Q.append(q);E.append(24*q/t);t=t/(2*q)
 return Q,E,T
checks=dict(dense_multiples=0,dense_perturbed=0,negative_controls=0,dense_product=0,product_schedule=0,anisotropic_differences=0,anisotropic_widths=0)
for _ in range(400):
 q0=rng.randrange(1,6);tau=F(1,2*q0);Q=ceil(2/tau);U=ceil(12*Q/tau)+rng.randrange(0,30);eps=tau/32;theta=F(rng.randrange(1,20),q0)+F(rng.randrange(-2,3),4)*eps/U
 g=[x for x in range(-U,U+1) if dist(theta*x)<=eps];assert len(g)>=tau*(2*U+1)
 q=min(b-a for a,b in zip(g,g[1:]));assert q<=Q;beta=dist(q*theta)
 if beta:assert len(g)<= (2*U*beta+3*q)*(2*eps/beta+1) and beta<=12*Q*eps/(tau*U);checks['dense_perturbed']+=1
 assert any(dist(j*theta)<=12*Q*eps/(tau*U) for j in range(1,Q+1));checks['dense_multiples']+=1
# Drop density: large-denominator sharp negative for conclusion if density hypothesis omitted.
tau=F(1,2);Q=ceil(2/tau);U=100;eps=F(1,1000);theta=F(1,101);g=sum(dist(x*theta)<=eps for x in range(-U,U+1));assert g<tau*(2*U+1) and all(dist(j*theta)>12*Q*eps/(tau*U) for j in range(1,Q+1));checks['negative_controls']+=1
# Nontrivial dense products without enumerating enormous grids: exact modular parity count.
for d,tau in itertools.product(range(1,5),[F(1,4),F(1,3),F(1,2)]):
 Q,E,T=schedule(tau,d);U=[ceil(e) for e in E];eps=T[-1]/64;theta=F(1,2)+eps/(2*prod(U));odd=[2*((u+1)//2) for u in U];oddonly=prod(F(o,2*u+1) for o,u in zip(odd,U));assert 1-oddonly>=tau and dist(theta*2)<=eps*prod(E)/prod(U);checks['dense_product']+=1
 for i in range(d):assert eps<=T[i]/64 and U[i]>=E[i] and Q[i]<=5/T[i];checks['product_schedule']+=1
# Exact mixed differences, multivariate polynomial with arbitrary competing degree <=h terms.
for _ in range(300):
 n=rng.randrange(1,4);h=rng.randrange(2,5);j=rng.randrange(n);axes=[rng.randrange(n) for _ in range(h-1)];alpha=[axes.count(k)+int(k==j) for k in range(n)];x=[rng.randrange(-3,4) for k in range(n)];w=[rng.randrange(-3,4) for k in axes];wp=[rng.randrange(-3,4) for k in axes]
 polys={a:rng.randrange(-3,4) for a in itertools.product(range(h+1),repeat=n) if sum(a)<=h}
 def P(x):return sum(c*prod(y**e for y,e in zip(x,a)) for a,c in polys.items())
 def diff(x):
  acc=0
  for S in itertools.product(range(2),repeat=len(axes)):
   y=x.copy()
   for i,r in enumerate(axes):y[r]+=w[i] if S[i] else wp[i]
   acc+=(-1)**(h-1-sum(S))*P(y)
  return acc
 y=x.copy();y[j]+=1;assert diff(y)-diff(x)==prod(factorial(a) for a in alpha)*polys[tuple(alpha)]*prod(a-b for a,b in zip(w,wp));checks['anisotropic_differences']+=1
 delta=F(rng.randrange(1,10),10);Ts=[rng.randrange(ceil(16*h/delta),ceil(16*h/delta)+10000) for k in range(n)];Us=[int(delta*Ts[r]/(8*h)) for r in axes];assert all(u>=delta*Ts[r]/(16*h) for r,u in zip(axes,Us));assert F(1,Ts[j]*prod(Us))<=F((16*h/delta)**(h-1),prod(T**a for T,a in zip(Ts,alpha)));checks['anisotropic_widths']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='exact finite dense-multiple controls, modular product controls, difference/scale algebra; not Lean proof'),indent=2))
