import itertools as it, random, hashlib, subprocess, json, os
from pathlib import Path
r=os.environ['FAMILY159_UPSTREAM']
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
blobs={"sections/06-active.tex":"ebbab61c2e3b662beafa0045aaa840e9316d8980","foundations/02-symbols.tex":"b0ea107a7cd6a88f173fde51296a0da61323f626"}
for f,h in blobs.items():
    z=subprocess.check_output(["git","-C",r,"show",pin+":"+base+f])
    assert hashlib.sha1(("blob %d\0"%len(z)).encode()+z).hexdigest()==h
rng=random.Random(159)
checks=0; proper=0
def dot(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def add(a,b,p):return tuple((x+y)%p for x,y in zip(a,b))
def span(xs,n,p):
    s={(0,)*n}
    for x in xs:
        s={add(w,tuple(k*a%p for a in x),p) for w in s for k in range(p)}
    return s
# Filter by all row constraints; take arbitrary subspace of resulting fast space.
for p in (2,3,5):
    for _ in range(150):
        n=4; k=rng.randrange(1,n+1); values=list(it.product(range(p),repeat=n))
        K={x for x in values if not any(x[k:])}
        rows=[tuple(rng.randrange(p) for i in range(n)) for j in range(rng.randrange(5))]
        Upre={x for x in values if not any(dot(x,a,p) for a in rows)}
        L0=K&Upre
        U=span([rng.choice(sorted(Upre)) for j in range(rng.randrange(5))],n,p)
        # equality of marked image iff difference lies in L0
        by={}
        for u in U:
            key=u[k:]
            if key in by:
                assert add(u,tuple(-x%p for x in by[key]),p) in L0
            by[key]=u; checks+=1
        assert U&K <= L0
        if not L0<=U:proper+=1
        # class count = image count by kernel formula
        assert len(U)==len(by)*len(U&L0); checks+=1
assert proper>0
# Negative control: dropping a required row leaves kernel ambiguity.
p=3; u=(1,0,0,0); assert dot(u,(1,0,0,0),p)!=0 and dot(u,(0,1,0,0),p)==0
checks+=1
# Rational coefficient separation modeled on exact integer grid.
from fractions import Fraction as F
for _ in range(5000):
    D=rng.randint(1,100); a=F(rng.randint(-999,999),1000*D)
    assert abs(a)<F(1,D)
    if (a*D).denominator==1:assert a==0
    checks+=1
out={"checks":checks,"L0_not_subset_of_U_examples":proper,"source_blobs":blobs,"status":"PASS; finite controls only"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(out)
