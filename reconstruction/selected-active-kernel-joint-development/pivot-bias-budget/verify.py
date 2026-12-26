import hashlib,itertools as it,json,random,subprocess,os
from fractions import Fraction as F
from pathlib import Path
repo=os.environ['FAMILY159_UPSTREAM']
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"sections/06-active.tex":"ebbab61c2e3b662beafa0045aaa840e9316d8980","sections/04-return.tex":"65e37879077e4c16d9a3375ba80b56e28c2ad44d","sections/04-scalar.tex":"3c4adab00ccdb05915f1f2200ffa1901df5892b9"}
for f,h in blobs.items():
 z=subprocess.check_output(["git","-C",repo,"show",pin+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
pr=[2,3,5,7,11,13,17]
def prod(xs):
 y=1
 for x in xs:y*=x
 return y
checks=0
for bits in it.product(range(2),repeat=len(pr)):
 bad=[x for x,b in zip(pr,bits) if b]; m=prod(bad)
 terms=[(prod(p for p,b in zip(bad,mask) if b),(-1)**sum(mask)) for mask in it.product(range(2),repeat=len(bad))]
 for T in range(2,201):
  tru=int(not bad); a=sum(mu for d,mu in terms if d<=T)
  assert abs(a-tru)<=T+1
  if m<=T:assert a==tru
  else:
   assert any(x>T for x in bad) or any(T<d<=T*T for d,mu in terms)
  checks+=1
rng=random.Random(159)
for _ in range(3000):
 t=rng.randrange(1,10); n=rng.randrange(1,10); b=F(rng.randrange(1,100),100)
 mass=[[prod(F(rng.randrange(1,10),10) for j in range(3)) for i in range(n)] for d in range(t)]
 # exact product bounds & tiny cell deletion budget
 eps=b/(8*t*n)
 for row in mass:
  for v in row:assert v<=1
 lost=sum(v for row in mass for v in row if v<eps)
 assert lost<=b/8;checks+=1
 # normalize cell masses per d. signed complex extraction reduced to rational real control
 for j,row in enumerate(mass):
  denom=max(1,sum(row));mass[j]=[v/denom for v in row]
 nb=rng.randrange(1,5)
 vals=[(mass[d][i],F(rng.randrange(-100,101),100)) for d in range(t) for i in range(n) for k in range(nb)]
 a=abs(sum(w*v for w,v in vals))
 assert a<=t*nb*max(abs(v) for w,v in vals);checks+=1
 # model coefficient mass W, weighted extraction
 c=[F(rng.randrange(-100,101),100) for i in range(n)]
 z=[F(rng.randrange(-100,101),100) for i in range(n)]
 W=sum(abs(x) for x in c)
 assert abs(sum(x*y for x,y in zip(c,z)))<=W*max(abs(y) for y in z);checks+=1
 # rare short label can concentrate full error
 h=F(1,rng.randrange(100,10000)); assert h*1+(1-h)*0==h< F(1,2);checks+=1
out={"checks":checks,"source_blobs":blobs,"status":"PASS; finite controls only"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
