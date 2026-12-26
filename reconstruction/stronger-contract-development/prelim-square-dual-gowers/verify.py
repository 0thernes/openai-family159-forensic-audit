from fractions import Fraction as F
from itertools import product
import json
C=dict(radix=0,cube=0,cyclic=0,square=0,separation=0)
for T,U in product(range(1,4),repeat=2):
 Q=list(product(range(T),range(U))); phi=lambda x:1+x[0]+4*T*x[1]
 for a,b,c,d in product(Q,repeat=4):
  assert (phi(a)+phi(b)==phi(c)+phi(d))==all(a[i]+b[i]==c[i]+d[i] for i in range(2))
  C['radix']+=1
# integer U2 cube sum split by shift
for T in range(1,6):
 for f in product([-1,0,1],repeat=T):
  sm=0;by=0
  for h in range(-T+1,T):
   G=[f[x+h]*f[x] for x in range(T) if 0<=x+h<T]
   by+=sum(G)**2
   for x,k in product(range(T),range(-T+1,T)):
    if all(0<=z<T for z in [x,x+h,x+k,x+h+k]):sm+=f[x]*f[x+h]*f[x+k]*f[x+h+k]
  assert sm==by
  C['cube']+=1
for N in range(3,12):
 for T in range(1,(N+2)//3):
  for f in product([-1,1],repeat=T):
   g=list(f)+[0]*(N-T)
   grp=sum(g[x]*g[(x+a)%N]*g[(x+b)%N]*g[(x+a+b)%N] for x,a,b in product(range(N),repeat=3))
   box=sum(f[x]*f[x+a]*f[x+b]*f[x+a+b] for x,a,b in product(range(T),range(-T+1,T),range(-T+1,T)) if all(0<=z<T for z in (x+a,x+b,x+a+b)))
   assert grp==box; C['cyclic']+=1
for a,b,c,h,t in product(range(-2,3),repeat=5):
 g=lambda n:a*n*n+b*n+c
 assert g(t+h)-g(t)==2*a*h*t+a*h*h+b*h
 C['square']+=1
for d,D,a,b in product(range(1,8),range(1,8),range(-2,3),range(-2,3)):
 v=F(a,d)-F(b,D)
 assert v==0 or abs(v)>=F(1,d*D)
 C['separation']+=1
print(json.dumps({'status':'PASS','checks':C},indent=2))
