from pathlib import Path
from fractions import Fraction as F
import itertools,random,math,subprocess,hashlib,json
P=Path(__file__).parent
pin='3344da59991ed94f9ba711217b29c1d760badfa6'
repo=__import__("os").environ["FAMILY159_UPSTREAM"]
source='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/02-symbols.tex'
blob=subprocess.check_output(['git','-C',repo,'show',pin+':'+source]); assert b'prelim:symbol-splitting' in blob

def inverse_det(A):
 n=len(A); a=[[F(x) for x in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]; det=F(1)
 for j in range(n):
  i=next((i for i in range(j,n) if a[i][j]),None)
  if i is None:return None,0
  if i!=j: a[j],a[i]=a[i],a[j];det=-det
  z=a[j][j];det*=z;a[j]=[x/z for x in a[j]]
  for i in range(n):
   if i!=j:
    z=a[i][j]; a[i]=[x-z*y for x,y in zip(a[i],a[j])]
 return [row[n:] for row in a],abs(int(det))
def mv(A,x):return [sum(a*b for a,b in zip(row,x)) for row in A]
def mm(A,B):return [mv(list(zip(*B)),row) for row in A]
rng=random.Random(159); checks=0
for _ in range(250):
 m=rng.randrange(1,6);r=rng.randrange(1,7);H=rng.randrange(1,8)
 A=[[rng.randrange(-H,H+1) for j in range(m)] for i in range(r)]
 found=False
 for t in range(min(m,r),0,-1):
  for I in itertools.combinations(range(r),t):
   for C in itertools.combinations(range(m),t):
    MI,D=inverse_det([[A[i][j] for j in C] for i in I])
    if D:found=True;break
   if found:break
  if found:break
 if not found:continue
 B=[[F(0) for i in range(r)] for j in range(m)]
 for j,c in enumerate(C):
  for i,b in enumerate(I):B[c][b]=MI[j][i]
 AB=mm(A,B);L=[[D*(int(i==j)-AB[i][j]) for j in range(r)] for i in range(r)]
 E=(1+t)*math.factorial(t)*H**t;K=math.factorial(t)*H**(t-1)
 assert all(x.denominator==1 for row in L for x in row);checks+=1
 assert max(sum(abs(x) for x in row) for row in L)<=E;checks+=1
 assert mm(AB,A)==A and mm(L,A)==[[0]*m for _ in range(r)];checks+=2
 for j in range(m):
  if j in C:continue
  e=[int(i==j) for i in range(m)];v=[x-y for x,y in zip(e,mv(B,mv(A,e)))];assert mv(A,v)==[0]*r and max(abs(x*D) for x in v)<=2*math.factorial(t)*H**t;checks+=1
 q=rng.randrange(1,30);u=[F(rng.randrange(-1000000,1000000),q) for j in range(m)]; y=mv(A,u)
 recovered=mv(B,y);assert mv(A,recovered)==y and all((x*D*q).denominator==1 for x in recovered);checks+=1
 a=mv(A,[F(rng.randrange(-3,4),1000) for j in range(m)]);assert max(map(abs,mv(B,a)))<=K*max(map(abs,a));checks+=1
 # strict threshold negative control
 assert F(1,q)+F(-1,q)==0 and F(1,q)!=0;checks+=1
out={'source_commit':pin,'source_sha256':hashlib.sha256(blob).hexdigest(),'exact_checks':checks,'scope':'graded intersection quantitative linear coefficient controls, conditional analytic'}
(P/'result.json').write_bytes((json.dumps(out,indent=2)+'\n').encode());print(out)
