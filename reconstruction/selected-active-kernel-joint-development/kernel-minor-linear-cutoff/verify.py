import hashlib, itertools as it, json, random, subprocess, os
from pathlib import Path
r=os.environ['FAMILY159_UPSTREAM']
pin="3344da59991ed94f9ba711217b29c1d760badfa6"
path="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/foundations/06-cube.tex"
blob=subprocess.check_output(["git","-C",r,"show",pin+":"+path])
assert hashlib.sha1(("blob %d\0"%len(blob)).encode()+blob).hexdigest()=="81c4c28d0812f30a334e8eb3df2563fb792aba24"
assert b"kernel columns are independent before imposing any" in blob
assert b"Cube parameters on different axes are independent" in blob
def det(a):
    if not a: return 1
    return sum((-1)**j*a[0][j]*det([row[:j]+row[j+1:] for row in a[1:]]) for j in range(len(a)))
rng=random.Random(159)
checks=0
for q in range(1,5):
    for _ in range(1000):
        L=rng.randrange(1,2000); R=rng.randrange(1,6)
        a=[[rng.randint(-R*L,R*L) for j in range(q)] for i in range(q)]
        b=[[2*x+rng.choice((-1,0,1)) for x in row] for row in a]
        H=q**(q+1)*(R+1)**(q-1)
        assert abs(det(b)-2**q*det(a))*L<=H*(2*L)**q
        checks +=1
hist=[]
for L in range(1,9):
    vals=list(it.product(range(-L,L+1),repeat=2))
    counts={}
    for x,y in it.product(vals,repeat=2):
        a=abs(det([list(x),list(y)]));counts[a]=counts.get(a,0)+1;checks+=1
    assert sum(counts.values())==len(vals)**2
    # independent columns; group amplification by independently sampled pairs
    hist.append({"L":L,"total":len(vals)**2,"singular":counts[0],"abs_det_le_1":counts.get(0,0)+counts.get(1,0)})
# Correlated identical columns each uniform, all singular despite good marginals.
assert all(det([list(x),list(x)])==0 for x in it.product(range(-4,5),repeat=2))
checks+=81
out={"checks":checks,"exact_grid_diagnostics":hist,"source_blob":"81c4c28d0812f30a334e8eb3df2563fb792aba24","method":"integer perturbation and enumeration, no formal Lean"}
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print(json.dumps(out))
