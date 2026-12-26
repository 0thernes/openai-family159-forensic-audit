from fractions import Fraction as F
from pathlib import Path
from math import prod,gcd,ceil
from itertools import product
import json,hashlib,subprocess,random
repo=Path(__import__('os').environ['FAMILY159_UPSTREAM']);pin='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
objects={}
for p in [base+'foundations/04-counting.tex',base+'foundations/05-constrained.tex',base+'foundations/06-cube.tex',base+'foundations/06-normalized-cube.tex',base+'sections/02-paths.tex']:
 s=subprocess.check_output(['git','-C',str(repo),'show',pin+':'+p]);b=subprocess.check_output(['git','-C',str(repo),'rev-parse',pin+':'+p]).decode().strip();assert hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()==b;objects[p]=dict(git_blob=b,sha256=hashlib.sha256(s).hexdigest())
rng=random.Random(159);checks=dict(slice_stride=0,scalar_cube_residue=0,cover=0,deck=0,mask=0,buffered_gap=0,normalized_width=0,negative=0)
for _ in range(400):
 L=rng.randrange(10,500);D=rng.randrange(1,L//3+1);r=rng.randrange(D);N=len(range(r,L,D));
 if N>=2:assert D*(N-1)<=L-1 and D<=F(2*L,N);checks['slice_stride']+=1
# Every reindexed residue root+increments counted by a safe contained positive cube box.
for q in (1,2,3):
 for M in (1,2,3):
  N=16*q*M+5
  for residues in product(range(M),repeat=q+1):
   n0=len(range(residues[0],(N+1)//2,M));ninc=[len(range(residues[i],N//(4*q)+1,M)) for i in range(1,q+1)];assert n0*prod(ninc)>=F(N,16*q*M)**(q+1);checks['scalar_cube_residue']+=1
# Diagonal kernel difference q=2, exponent a=lcm(d1,d2), polynomial jet right inverse from affine forms.
for _ in range(200):
 d1,d2=rng.randrange(1,8),rng.randrange(1,8);a=d1*d2//gcd(d1,d2);u,v=rng.randrange(-5,6),rng.randrange(-5,6);h=rng.randrange(1,4);M=a**h
 for S in [(),(0,),(1,)]+([(0,1)] if h>=2 else []):
  vals=[]
  for om in product(range(2),repeat=2):
   t=(u+d1*om[0],v+d2*om[1]);coeff=prod(F(t[r]-[u,v][r],[d1,d2][r]) for r in S);assert coeff==prod(om[r] for r in S);vals.append(coeff)
  denom=prod([d1,d2][r] for r in S);assert M%denom==0;checks['cover']+=4
# finite deck pushforward uniform image, with arbitrary independent z; exact E mod M masks.
for M in range(2,8):
 for e in range(1,4):
  for _ in range(15):
   row=[rng.randrange(M) for i in range(e)];counts={}
   for w in product(range(M),repeat=e):
    y=sum(a*b for a,b in zip(row,w))%M;counts[y]=counts.get(y,0)+1
   assert len(set(counts.values()))==1 and len(counts)*next(iter(counts.values()))==M**e;g=M//len(counts);assert all(F(n,M**e)==F(g,M) for n in counts.values());checks['deck']+=1
   assert sum(F(g,M) for y in counts)==1;checks['mask']+=1
# buffered gap using arbitrary huge integers and exact power comparisons.
for _ in range(500):
 A=rng.randrange(2,50);j=rng.randrange(1,5);d=rng.randrange(0,8);ks=[rng.getrandbits(rng.randrange(1,800))+1 for i in range(d)];B=16*A*A;choices=[B**(i+1) for i in range(d+1)];L=next(l for l in choices if not any((l//2)**j<=k<=(2*A*l)**j for k in ks));assert A<=L<=B**(d+1);checks['buffered_gap']+=1
 Cstar=2*j+j*j*3+1
 for k in ks:
  assert k<(L//2)**j or k>(2*A*L)**j
  if k>L**Cstar:assert k>(A*L)**j and F(k,L**(j*j))>L**(Cstar-j*j)
  elif k>(2*A*L)**j:assert F(k,L**j)>A**j
  checks['normalized_width']+=1
# exact anti-correlation after nonlinear conditioning; cover enlargement negative.
assert sum(abs(a-b) for a,b in zip([F(1,4)]*4,[0,F(1,2),F(1,2),0]))==1;checks['negative']+=1
assert (2*F(0))%1==(2*F(1,2))%1 and F(0)%1!=F(1,2)%1;checks['negative']+=1
print(json.dumps(dict(status='PASS',source_commit=pin,source_objects=objects,checks=checks,total=sum(checks.values()),scope='exact finite cover, schedule and negative controls; not full analytic source or Lean'),indent=2))
