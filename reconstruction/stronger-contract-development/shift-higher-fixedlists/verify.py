from fractions import Fraction as F
from itertools import product
import json
C=dict(anchor=0,partition=0,left=0,normal=0,derivative=0)
# Heisenberg integer group
mul=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1]); inv=lambda a:(-a[0],-a[1],-a[2]+a[0]*a[1]);I=(0,0,0)
G=list(product(range(-1,2),repeat=3))
for E,b,R,K in product(G[::3],repeat=4):
 # R = lattice lam times bounded rational rep z (here integer toy)
 lam=(1,-1,0);z=mul(inv(lam),R);Z=mul(mul(mul(E,b),R),K)
 candidate=mul(mul(mul(inv(E),Z),inv(K)),inv(z))
 assert candidate==mul(b,lam)
 C['left']+=1
for a in G:
 for q in range(1,6):
  for x in G:
   lam=tuple(q*t for t in x)
   assert all(k%q==0 for k in mul(mul(a,lam),inv(a)))
   C['normal']+=1
# common-anchor average inner product tensor via rational vectors
Vs=[(F(1),F(0)),(F(1,2),F(1,2)),(F(0),F(1))]
for V in product(Vs,repeat=3):
 for W in product(Vs,repeat=3):
  T=[tuple(a*b for a,b in product(v,w)) for v,w in zip(V,W)]
  inn=lambda a,b:sum(x*y for x,y in zip(a,b))/len(a)
  avg=sum(inn(x,y) for x,y in product(T,repeat=2))/len(T)**2
  mu=sum(sum(t)/len(t) for t in T)/len(T)
  assert avg>=mu*mu
  for v,w,x,y in zip(V,W,T,T):assert inn(x,y)==inn(v,v)*inn(w,w)
  C['anchor']+=1
for a,b,u,v in product([F(0),F(1,4),F(1,2),F(1)],repeat=4):
 vals=[u,v]; times=[a,1-a]
 if all(abs(x-b)<=F(1,4) for x in vals):
  assert abs(sum(w*x for w,x in zip(times,vals))-b)<=F(1,4)
  C['partition']+=1
# difference identity in finite group, simple Gowers U2^4
for f in product([-1,0,1],repeat=3):
 U2=F(sum(f[x]*f[(x+a)%3]*f[(x+b)%3]*f[(x+a+b)%3] for x,a,b in product(range(3),repeat=3)),3**3)
 means=F(sum(F(sum(f[x]*f[(x+h)%3] for x in range(3)),3)**2 for h in range(3)),3)
 assert U2==means
 C['derivative']+=1
# right vs left coset swap generally invalid
b=(0,1,0);z=(1,0,0);lam=(0,1,0)
assert mul(lam,z)!=mul(z,lam)
print(json.dumps({'status':'PASS','checks':C,'negative_controls':1},indent=2))
