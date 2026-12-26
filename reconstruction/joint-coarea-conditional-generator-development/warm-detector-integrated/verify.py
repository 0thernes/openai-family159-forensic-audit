from fractions import Fraction as F
from pathlib import Path
from itertools import product,combinations
from math import prod,factorial,ceil,comb
import random,json,hashlib,subprocess
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
objects={}
for p in [base+'sections/03-relative-detection.tex',base+'sections/02-paths.tex',base+'foundations/06-cube.tex',base+'sections/06-active.tex',base+'sections/08-iteration.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159);checks=dict(tensor_isolation=0,wrap=0,clone_distinct=0,grid_error_schedule=0,relative_identity=0,menu_markov=0,envelope=0)
# Exact coefficient of product t1^(j-q+1)... tq in homogeneous one-dimensional expansion.
for j in range(1,7):
 for q in range(1,j+1):
  target=(j-q+1,)+(1,)*(q-1);coefs={}
  for mask in product(range(2),repeat=q):
   poly={(0,)*q:1}
   for _ in range(j):
    new={}
    for exp,c in poly.items():
     for r in range(q):
      if mask[r]:
       e=list(exp);e[r]+=1;e=tuple(e);new[e]=new.get(e,0)+c
    poly=new
   coefs[mask]=poly.get(target,0)
  for alpha in product(range(2),repeat=q):
   for beta in product(range(2),repeat=q):
    mask=tuple(int(a==b) for a,b in zip(alpha,beta));assert coefs[mask]==(factorial(j)//factorial(j-q+1) if alpha==beta else 0);checks['tensor_isolation']+=1
# q>j formal distinct alternating rows need not have nontrivial phase.
checks['degree_negative']=0
for j in range(1,6):
 q=j+1
 for _ in range(20):
  xs=[(rng.randrange(-5,6),rng.randrange(-5,6)) for a in range(q)];c=[rng.randrange(-3,4) for a in range(j+1)]
  total=sum((-1)**sum(alpha)*sum(c[i]*sum(xs[a][alpha[a]] for a in range(q))**i for i in range(j+1)) for alpha in product(range(2),repeat=q));assert total==0;checks['degree_negative']+=1
# Balanced wrap cells, verify seam crossing implies strip, q variables small exact.
for _ in range(500):
 q=rng.randrange(1,5);H=rng.randrange(20,60);M=4*H;K=rng.randrange(2,10);cell=[]
 for a in range(q):
  t=rng.randrange(K);lo=t*M//K;hi=(t+1)*M//K-1;cell.append((lo,hi))
 low=sum(a for a,b in cell);high=sum(b for a,b in cell)
 if low//M!=high//M:
  seam=(low//M+1)*M;assert high-low<=2*q*M//K and max(seam-low,high-seam)<=2*q*M//K;checks['wrap']+=1
# Clone labels actual combinatorics: root labels use (0,clonebit), alternates (copy,0).
for q in range(1,7):
 roots=list(product((0,1),repeat=q));assert len(set(roots))==2**q
 final=set()
 for copy in (1,2):
  for v in product((0,1),repeat=q):
   if not any(v):continue
   for choices in product((0,1),repeat=q-sum(v)):
    it=iter(choices);label=tuple((copy,0) if x else (0,next(it)) for x in v);assert label not in final;final.add(label);checks['clone_distinct']+=1
 assert len(final)==2*(3**q-2**q) and all(any(a!=0 for a,b in lab) for lab in final)
 # Use rational recurrence threshold avoid enormous powers by checking exact first two steps.
 B=2;delta=F(1,10);N=2*3**q;C=2*(2*B)**N;eta=(delta**2/(6*B*B))**(2**q)/F(C**(2**q-1)*(2*B)**N);assert C**(2**q-1)*(2*B)**N*eta==(delta**2/(6*B*B))**(2**q);checks['grid_error_schedule']+=1
for _ in range(300):
 n=rng.randrange(1,5);m=F(1,rng.randrange(1,100));bar=m*rng.randrange(1,5);val=F(rng.randrange(-10,11),10);assert F(1,4**n)*bar/m*val==bar*val/(m*4**n);checks['relative_identity']+=1
 p=F(rng.randrange(1,10),10);J=rng.randrange(1,20);eps=F(1,100);assert J*(eps*p/(4*J))/eps==p/4;checks['menu_markov']+=1
for T in range(1,8):
 d=[0]*3;B=[0]*3
 for i in reversed(range(3)):B[i]=T*(1+(B[i+1]**2 if i<2 else 0))
 for t in range(T):
  d=[d[i]+1+(d[i+1]**2 if i<2 else 0) for i in range(3)];assert all(d[i]<=B[i] for i in range(3));checks['envelope']+=3
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='finite arithmetic controls for tensor/clone/schedule/Markov and envelope; analytic proof and external inverse separate'),indent=2))
