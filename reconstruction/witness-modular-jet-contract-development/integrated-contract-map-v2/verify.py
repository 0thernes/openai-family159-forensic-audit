import itertools as it,json,random,math,os,hashlib,subprocess
from pathlib import Path
# Archived aggregate receipt, not an assertion that private predecessors are present.
metadata={'source_pin': '3344da59991ed94f9ba711217b29c1d760badfa6', 'source_blobs': {'sections/01-setup.tex': '9d6af736019f72b0504b97381a9037450e53b5b0', 'sections/08-iteration.tex': '80e5e9e979e8ead009a575db351e38776b81adcd', 'foundations/06-normalized-cube.tex': '6857985cae7fa0859a2148bfb1e30d5c9d793aa7', 'foundations/06-cube.tex': '81c4c28d0812f30a334e8eb3df2563fb792aba24', 'sections/06-active.tex': 'ebbab61c2e3b662beafa0045aaa840e9316d8980', 'sections/04-return.tex': '65e37879077e4c16d9a3375ba80b56e28c2ad44d'}, 'archived_distinct_predecessor_manifests': 42, 'archived_manifest_member_hash_visits': 136, 'archived_predecessor_manifest_fingerprints': ['09f8024160eeca08fe0f179e91619165a6a8675ef0e465a69c40f5066c7f2681', '11aee010d938d1456daddf4b9a736fe6ccf24ae605362872b3974cc65e05a294', '1a5581f59409f322ba36bc8a2221fb90dbe395c8ac3d4e0623fd3e58bce94599', '1cd55c02174e864aae87adbe4d5aec50fd7a925cb5ed0065772d66e6caf25b5a', '1eee31318cafe508d093517ddac5ec4712287b33a6411d354c72c60721c6b7fa', '20e8c334e53c070775d5fce51fcde1a28f5bf8fce2d941f7d9b175f74971951f', '2161577a67ad9b32bca79b9a08addbb7965c955e4797b624313660e0200e2376', '2cd9b7e186d0fae40dae80115739d158d2122d9fa3785bd7bf003c355156f47c', '38a2824cdb3d7afe74227ea37b207fa099b2dc3e6b3abb96b010b98610cde933', '3e62f1573ef96ffce9b7d1f7113bb420f3d640f9edaa35cadc9acdffc8fc61c5', '3ed184f4d5d990688d8201f95b71e34ea1ebf6dda5c60a842bcaa65f7375658f', '4267a66b6f055e8f31e73d24dda68f5a73f596da280347982dfdbdefb68d0f40', '498507e5dfd017a31145d734e912401dfcc0e369075ee5184f04023c801bd30f', '4991f4e64c14cd6b0bbbe001d89edd9ca89af4f6cae0d52afbaaf2a681545a1d', '49b7bebbfbef78cf0d84d8ec56b44651db55efdae90a477827b647f0c14ab120', '4a787dd3e796e24b4e035888a68e6e38bf57f4c72a07ab4da079eb869f4ab20a', '4f98631e7ef20a6396990eb422a9d55ad7d7aec86385cc03e67c6483e3f22248', '58945d44db70bf1843527c9d5520398d012bf54e78d35ea8d6727fcf97c8ca97', '61cd1de3e6b6c3ce2102cc737af0b8dfc086e94b717d50b32c87779d400a8139', '6584f0b5d9988acc1493a2bb8ef27b29a1066b1ba46c9ded3dfb5c661d24a49e', '70b02ab38a12648c359cbcfefb82e5668bef216930b5e5c41e1e2b634a7d0098', '73a46d025908bf10eadd5c75808d2ddb7c26f70d17849cd2a1cbe8f814e6cd88', '7e2fb055d8f64e1d1518d7c69c380d9b89303397481c738c23fd0d23f8994a2a', '81f7b9f789bee9c29908340c2790e605aa0bd00d255fef70e52e79be5edfb11f', '846fb23e707594e865aa4f9a211a32cb7ec474d40de9bc660a64269f8b2a5184', '96c749e5ed8cdffd61a21f3c3e490afe6743908c440001309f935ea1cd11d748', 'a10d285f6957b8b7a928fdb64ab1baab7406c779fb3f0f72e7791073b448294a', 'a7b286ef2f5b6cb4b4d59cbb65ccecf60c876c0a862db62175a4263eb684c266', 'b2f1d28897e027ae7c525fbc42ffc14f9dd4601b421ad76a387551568401d15b', 'b60016148ea4f9b5bf6d1aa46375fb425138103246ffea3815d76c2c59292ee8', 'bf83fbecd03da92c8b0fa88cbb184ddb77f1ff575cc2747d9714e25a362b2b1b', 'c29cc65db52dbd98eab2c6b68e2e22f744458a026a6da867496420b11f804d7f', 'cf80596f05c2e2ae40add37d4131b70ee0ff523604b9564efd462832022def8d', 'cfc1116a24d05a43804631ac84b61c95d85d4ea17471a4cfc9f484708ca7f3c3', 'db509118628482faaff612c75182d9a5c4577595d00e5dccd36446624c826188', 'dc01f01a99d0bd3c98f5c04f61258c324422c2eeccb4ba4f91de573333dee492', 'dd97358eabb5e68e16e442beec43053d4fd889e5cac334ffef2b8e38c679d99b', 'e5dcb2212fe46e818b056c197f61f0b7c6a8199c4f1713633031804711174d9f', 'e617ea7a453782b5dc932f452ce5b9b05dbaede414e75c95abfddc4c63b53322', 'e67f752836c8337c1de867de70c0230cf091edc7d6c891ce1b20639f5aa91ed7', 'ef3e5d5e59f86c6d710b7172496f9f2a1d4f687055dc515969387a30883ecc0d', 'effc7a8b750dfffede26c7a72fa091b3ce0d143654118d7922cc4266b4c3a61a'], 'contract_dependencies': {'C1': [], 'C2': ['C1'], 'C3': ['C1', 'C2'], 'C4': ['C1'], 'C5': ['C1', 'C3', 'C4'], 'C6': ['C1', 'C4', 'C5'], 'C7': ['C1', 'C4', 'C5', 'C6'], 'C8': ['C2', 'C6', 'C7']}, 'status': 'conditional composed theorem only; archived dependency receipts not reverified by portable arithmetic'}
seen=set()
for contract,deps in metadata['contract_dependencies'].items():
 assert set(deps)<=seen;seen.add(contract)
assert len(set(metadata['archived_predecessor_manifest_fingerprints']))==metadata['archived_distinct_predecessor_manifests']==42
repo=Path(os.environ['FAMILY159_UPSTREAM'])
base="preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/"
for f,h in metadata['source_blobs'].items():
 b=subprocess.check_output(["git","-C",str(repo),"show",metadata['source_pin']+":"+base+f])
 assert hashlib.sha1(("blob %d\0"%len(b)).encode()+b).hexdigest()==h
# exact annihilator mask: for each v the multiset of phases is uniform
# on the cyclic subgroup it generates, sum roots=0 unless subgroup {0}.
rng=random.Random(159); checks=0
for M in range(2,10):
 vals=list(it.product(range(M),repeat=2))
 for _ in range(30):
  G=[rng.choice(vals) for j in range(rng.randrange(4))]
  L={(0,0)}
  for x in G:L={tuple((a+k*b)%M for a,b in zip(y,x)) for y in L for k in range(M)}
  K=[x for x in vals if all(sum(a*b for a,b in zip(x,y))%M==0 for y in G)]
  g=len(vals)//len(L);assert len(K)==g
  for v in vals:
   counts={}
   for x in K:
    r=sum(a*b for a,b in zip(x,v))%M;counts[r]=counts.get(r,0)+1
   if v in L:assert counts=={0:g}
   else:
    assert len(counts)>1 and len(set(counts.values()))==1
    d=M//len(counts);assert set(counts)==set(range(0,M,d))
   checks+=1
for q in range(7):
 allsets=[frozenset(i for i,b in enumerate(bits) if b) for bits in it.product(range(2),repeat=q)]
 for _ in range(10):
  a={s:rng.randrange(-10,11) for s in allsets}
  v={s:sum(x for t,x in a.items() if t<=s) for s in allsets}
  for s in allsets:
   assert a[s]==sum((-1)**(len(s)-len(t))*x for t,x in v.items() if t<=s);checks+=1
# polynomial triangular recurrence exact envelope controls
for _ in range(300):
 D=rng.randrange(1,6); T=rng.randrange(1,20);p=rng.randrange(2,10)
 d=[0]*D;q=[0]*D
 U=[0]*D;V=[0]*D
 for i in range(D-1,-1,-1):U[i]=T*(p+sum(U[i+1:]))**2
 for i in range(D-1,-1,-1):V[i]=T*(p+sum(U)+sum(V[i+1:]))**2
 for j in range(T):
  dd=[d[i]+(p+sum(d[i+1:]))**2 for i in range(D)]
  qq=[q[i]+(p+sum(U)+sum(q[i+1:]))**2 for i in range(D)]
  assert all(x<=y for x,y in zip(dd,U)) and all(x<=y for x,y in zip(qq,V))
  d,q=dd,qq;checks+=1
out=dict(metadata,finite_controls=checks)
Path("result.json").write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
print("PASS exact finite controls",checks,"archived predecessor receipts only")
