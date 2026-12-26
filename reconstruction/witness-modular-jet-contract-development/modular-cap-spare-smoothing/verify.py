import hashlib,itertools as it,json,random,subprocess,math
from fractions import Fraction as F
from pathlib import Path
import os
repo=Path(os.environ["FAMILY159_UPSTREAM"])
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"foundations/06-transfer.tex":"bf4341fc5a6d74a7d92b0b5feb92b7024aa78082","sections/02-paths.tex":"3d9b2e88db125082789f8a8f89bab1ef0858b0f1","sections/04-return.tex":"65e37879077e4c16d9a3375ba80b56e28c2ad44d"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159);checks=0
def prod(xs):
 n=1
 for x in xs:n*=x
 return n
for s in range(1,7):
 gamma=F(1,2**s*math.factorial(s)); K=4*s/gamma
 for _ in range(1000):
  a=rng.randrange(1,10**8); ds=[rng.randrange(a+1) for j in range(s)]
  ds[rng.randrange(s)]=a
  h=ds.index(a)+1
  while True:
   cand=[j for j in range(h+1,s+1) if ds[j-1]*2*h>=ds[h-1]]
   if not cand:break
   h=rng.choice(cand)
  ah=ds[h-1]; high=max(ds[h:]+[0])
  assert ah>=gamma*a and high*2*h<ah
  b=rng.randrange(int(F(a,K))+1); e=rng.randrange(int(F(a,K))+1)
  if a>K*(b+e):
   k=max(e,high); B=ah-h*k
   assert k*2*h<ah and B>=gamma*a/2 and b<B<=a-k
  checks+=1
# Permanent exact coefficient identity
for h in range(1,5):
 for _ in range(500):
  shifts=[[rng.randrange(-7,8) for k in range(h)] for i in range(h-1)]
  def delta(x):
   return sum((-1)**(h-1-sum(bits))*prod(x[k]+sum(b*shifts[i][k] for i,b in enumerate(bits)) for k in range(h)) for bits in it.product(range(2),repeat=h-1))
  for k in range(h):
   cols=[i for i in range(h) if i!=k]
   perm=sum(prod(shifts[i][p] for i,p in enumerate(ps)) for ps in it.permutations(cols))
   assert delta([int(j==k) for j in range(h)])-delta([0]*h)==perm
   checks+=1
# Small exact multilinear sublevel; raise inequalities to integer powers.
for p,a in [(2,2),(2,3),(3,2),(5,1)]:
 M=p**a
 for r in range(1,4):
  for _ in range(30):
   terms=list(it.product(range(2),repeat=r))
   co=[rng.randrange(M) for z in terms];co[-1]=1
   count=sum(sum(c*prod(x for x,b in zip(xs,z) if b) for c,z in zip(co,terms))%M==0 for xs in it.product(range(M),repeat=r))
   # count/M^r <= r*M^(-1/2^(r-1))
   d=2**(r-1)
   assert count**d*M<=r**d*M**(r*d);checks+=1
# CRT counts on arbitrary complementary subsets, direct product cap.
for moduli in [(3,4,5),(4,9,5)]:
 for _ in range(100):
  maps=[[rng.randrange(m) for z in range(m)] for m in moduli]
  caps=[max(row.count(z) for z in range(m)) for row,m in zip(maps,moduli)]
  for bits in it.product(range(2),repeat=len(moduli)):
   ss=[i for i,b in enumerate(bits) if b]
   counts={}
   for xx in it.product(*[range(moduli[i]) for i in ss]):
    out=tuple(maps[i][x] for i,x in zip(ss,xx));counts[out]=counts.get(out,0)+1
   assert max(counts.values())<=prod(caps[i] for i in ss)
   checks+=1
# Exact determinant-free uniform interval translation formula in grid units.
for n in range(1,101):
 for h in range(-n-2,n+3):
  a=set(range(n)); b={x+h for x in a}
  assert F(len(a^b),n)==2*min(F(1),F(abs(h),n))
  checks+=1
for j in range(1,11):
 for r in range(5):
  J=j*(r+1)+1
  assert F(J,j)-r-1>0;checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS; finite algebraic controls only"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
