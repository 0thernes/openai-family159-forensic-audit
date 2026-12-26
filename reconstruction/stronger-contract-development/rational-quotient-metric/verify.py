import json,hashlib,subprocess,itertools,random
from fractions import Fraction as F
from pathlib import Path
from math import prod,factorial
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM'])
pin='3344da59991ed94f9ba711217b29c1d760badfa6'
p='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/02-symbols.tex'
s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b
rng=random.Random(159)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mat(A,x):return tuple(dot(row,x) for row in A)
def bch(a,b):return (a[0]+b[0],a[1]+b[1],a[2]+b[2]+F(a[0]*b[1]-a[1]*b[0],2))
def neg(a):return tuple(-x for x in a)
# Heisenberg, layer1 x,y and layer2 z. Source section has rational denominator,
# target subgroup J={y=0}. Deep grid m multiple of 2, l_L, l_H, D_S.
count=dict(grid=0,representative=0,separation=0,section=0,negative=0,pivot=0)
for _ in range(500):
 lH,lL,D=rng.randrange(1,7),rng.randrange(1,7),rng.randrange(1,7);m=2*lH*lL*D
 a,b=(tuple(m*rng.randrange(-10,11) for _ in range(3)) for j in range(2));c=bch(a,b)
 assert all(x%m==0 for x in c);count['grid']+=1
 # full adapted grid right-representative recurrence, preserving earlier coordinates.
 z=tuple(F(rng.randrange(-100,101),rng.randrange(1,9)) for _ in range(3));w=z
 for i in range(3):
  v=[0,0,0];v[i]=-m*(w[i]//m);w2=bch(w,v);assert w2[:i]==w[:i] and 0<=w2[i]<m;w=w2
 count['representative']+=3
 # J embedded via A(x,z)=(D*x,0,z); source section (x/D,z)
 j=(m*rng.randrange(-10,11),0,m*rng.randrange(-10,11));lift=(F(j[0],D),F(j[2]));assert all(x%lH==0 for x in lift);assert (D*lift[0],0,lift[1])==j;count['section']+=1
 # Exact lattice separation: U=-log b, W=-log u, Z=log a; off-image y cannot be tiny.
 a=(rng.randrange(-10,11),0,rng.randrange(-10,11));b=(rng.randrange(-10,11),0,rng.randrange(-10,11));g=tuple(m*rng.randrange(-3,4) for _ in range(3));u=bch(a,neg(bch(b,g)));recon=bch(bch(neg(b),neg(u)),a);assert recon==g and u[1]==-g[1];assert g[1]==0 or abs(u[1])>=m;count['separation']+=1
# Odd shallow grid not closed: strict negative control, no normality claimed.
assert bch((1,0,0),(0,1,0))==(1,1,F(1,2));count['negative']+=1
# Rank-one rational maps arbitrary numerators/denominators: integer annihilator and section.
for _ in range(1000):
 a,b=F(rng.randrange(1,21),rng.randrange(1,21)),F(rng.randrange(-20,21),rng.randrange(1,21));H=max(abs(a.numerator),a.denominator,abs(b.numerator),b.denominator,2);M=a.denominator*b.denominator;ai,bi=int(M*a),int(M*b);P=(bi,-ai);S=(1/a,0);x=F(rng.randrange(-50,51),rng.randrange(1,21));y=(a*x,b*x);assert dot(P,y)==0 and dot(S,y)==x;I=H*H**2;assert max(abs(ai),abs(bi))<=I;count['pivot']+=1
print(json.dumps(dict(status='PASS',pin=pin,source_path=p,git_blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip(),source_sha256=hashlib.sha256(s).hexdigest(),checks=count,total=sum(count.values()),scope='exact rational and Heisenberg examples, no proof of general Lie structural facts or Lean'),indent=2))
