import itertools,json
from fractions import Fraction as F
counts=dict(marking=0,ordered_kernel=0,reset=0,bracket_degree=0,period=0)
# integer Heisenberg group, central projection forgetting z
mul=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2]+a[0]*b[1])
inv=lambda a:(-a[0],-a[1],-a[2]+a[0]*a[1])
G=list(itertools.product(range(-1,2),repeat=3))
for a,b in itertools.product(G,repeat=2):
 assert mul(mul(a,inv(b)),b)==a
 counts['marking']+=1
 for e in G:
  assert mul(mul(inv(mul(a,b)),mul(a,e)),inv(e))==inv(b)
  p=(1,2,3);d=(-2,1,4)
  ep=mul(e,a);pp=mul(mul(inv(a),p),inv(b));dp=mul(b,d)
  assert mul(mul(ep,pp),dp)==mul(mul(e,p),d)
  counts['ordered_kernel']+=1;counts['reset']+=1
for C in range(1,6):
 for i,h in itertools.product(range(1,8),repeat=2):
  assert C*i+C*h==C*(i+h)
  counts['bracket_degree']+=1
for q,D,c,t in itertools.product(range(1,8),range(1,6),range(-3,4),range(-3,4)):
 # denominator D, period qD ensures polynomial label difference multiple of q
 for k in range(5):
  assert (F(c*((t+q*D)**k-t**k),D)/q).denominator==1
  counts['period']+=1
# correction on wrong side fails in nonabelian group
A=(1,0,0);B=(0,1,0);G0=(0,1,1)
assert mul(mul(A,inv(B)),G0)!=mul(G0,mul(A,inv(B)))
for t in range(-3,4):
 assert sum((t+w)%2==0 for w in range(2))==sum((t+1+w)%2==0 for w in range(2))==1
 assert ((t+0)%2==0)!=((t+1+0)%2==0)
print(json.dumps({'status':'PASS','counts':counts,'negative_controls':2},indent=2))
