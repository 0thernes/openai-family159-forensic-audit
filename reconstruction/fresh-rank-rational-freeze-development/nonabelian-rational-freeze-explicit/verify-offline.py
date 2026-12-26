from pathlib import Path
from fractions import Fraction as F
import random,subprocess,hashlib,json
P=Path(__file__).parent; pin='3344da59991ed94f9ba711217b29c1d760badfa6'; repo=None
base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/'
pins={'02-symbols.tex': '42a6508084a8288d38ae52268f32c7afad583db98ff1fb5dc8469cd18fd9a0e2', '03-shift.tex': 'abd728db0b1a07e808eb53cf8c11c427070c7de53ad5bc248aa6eb47655c6294', '07-lifting.tex': '17ae6215031100dff4831cca4bcf179be5801eb490cf5eb7f24bd3a9f2c0b2a4'} # archived exact source fingerprints

n=4
I=[[F(i==j) for j in range(n)] for i in range(n)]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(A,c):return [[c*x for x in a] for a in A]
def mul(A,B):return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
def exp(A): return add(add(I,A),add(scale(mul(A,A),F(1,2)),scale(mul(mul(A,A),A),F(1,6))))
def log(A):
 X=add(A,scale(I,-1));return add(X,add(scale(mul(X,X),F(-1,2)),scale(mul(mul(X,X),X),F(1,3))))
def in_grid(A,l):return all((x/l).denominator==1 for row in A for x in row)
rng=random.Random(740159); checks=0
for _ in range(500):
 q=rng.randrange(1,20);L=rng.randrange(1,20)*12;Bs=12;s=3;D=L*Bs*q**(s-1);m0=L*D;Lp=m0*L;M=Lp*Bs*q**s
 def rnd(d):return [[F(rng.randrange(-10**8,10**8),d) if i<j else F(0) for j in range(n)] for i in range(n)]
 X=rnd(q);Y=scale(rnd(1),D);x=exp(X);xi=exp(scale(X,-1))
 assert in_grid(log(mul(mul(x,exp(Y)),xi)),L);checks+=1
 assert in_grid(log(mul(mul(xi,exp(Y)),x)),L);checks+=1
 C=[rnd(q) for j in range(4)]; t=rng.randrange(-100,100);k=rng.randrange(-10,10)
 def pol(t):
  out=scale(C[0],0)
  for j,V in enumerate(C):out=add(out,scale(V,t**j))
  return out
 A=pol(t);B=pol(t+M*k)
 assert in_grid(log(mul(exp(scale(A,-1)),exp(B))),Lp);checks+=1
 assert in_grid(log(mul(exp(B),exp(scale(A,-1)))),Lp);checks+=1
 assert in_grid(add(B,scale(A,-1)),F(M,q));checks+=1
 # source cover containment: each power of exp(L z) has log m0 L z exactly.
 Z=scale(rnd(1),L);assert log(exp(scale(Z,m0)))==scale(Z,m0);checks+=1
# Negative control with integral matrix-coordinate target.
 X=[[F(0) for j in range(n)] for i in range(n)]; Y=[[F(0) for j in range(n)] for i in range(n)];X[0][1]=F(1,3);Y[1][2]=F(1)
 conjugated=mul(mul(exp(X),exp(Y)),exp(scale(X,-1)));assert conjugated[0][2]==F(1,3);checks+=1
result={'source_commit':pin,'source_blobs':pins,'checks':checks,'scope':'exact nonabelian class-three controls for uniform conjugation grid and both residue periods; analytic lemma, no Lean'}
(P/'result.json').write_bytes((json.dumps(result,indent=2)+'\n').encode());print(result)
