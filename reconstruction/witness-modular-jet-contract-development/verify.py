from pathlib import Path
import hashlib,json,subprocess,sys,os,argparse,tempfile
p=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--upstream',type=Path);args=a.parse_args()
seen=set()
for row in (p/'SHA256SUMS').read_text(encoding='utf8').splitlines():
 digest,n=row.split('  ',1);q=(p/n).resolve()
 assert q.is_relative_to(p) and n not in seen and h(q.read_bytes())==digest,n;seen.add(n)
assert seen=={x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='SHA256SUMS'}
r=json.loads((p/'SOURCE-PROVENANCE.json').read_bytes());total=0
assert len(r)==10 and r['modular-cap-spare-smoothing']['source_manifest_sha256']=='49b7bebbfbef78cf0d84d8ec56b44651db55efdae90a477827b647f0c14ab120'
env=os.environ.copy()
if args.upstream:env['FAMILY159_UPSTREAM']=str(args.upstream.resolve())
counts={'witness-depth-direct':44222,'modular-cap-spare-smoothing':23610,'higher-jet-product-direct':21552,'rectangular-jet-pivot-perturbation':8325,'integrated-contract-map-v2':12611}
for n,row in r.items():
 q=p/n
 for f,v in row['included'].items():assert h((q/f).read_bytes())==v['sha256'],(n,f)
 script=q/('verify.py' if args.upstream else 'verify-offline.py')
 if not script.exists():continue
 with tempfile.TemporaryDirectory(prefix='family159-contract-') as tmp:
  d=Path(tmp);s=d/'verify.py';s.write_bytes(script.read_bytes())
  subprocess.check_output([sys.executable,'-B',str(s)],cwd=d,env=env)
  actual=json.loads((d/'result.json').read_bytes())
 assert actual==json.loads((q/'result.json').read_bytes()),n
 cnt=actual.get('checks',actual.get('finite_controls'));assert cnt==counts[n];total+=cnt
 print(n,cnt)
m=json.loads((p/'integrated-contract-map-v2'/'result.json').read_bytes());review=json.loads((p/'integrated-contract-map-v2-independent-review'/'result.json').read_bytes())
assert m['archived_distinct_predecessor_manifests']==review['distinct_predecessor_manifests']==42
assert m['archived_manifest_member_hash_visits']==review['member_hash_visits']==136 and review['distinct_members']==133
assert m['finite_controls']==review['primary_finite_controls']==12611 and len(m['source_blobs'])==review['source_blobs']==6
assert total==110320
print('PASS exact finite controls',total,'and manifest;', 'source objects verified' if args.upstream else 'offline source object metadata only','; integrated predecessor receipt metadata only')
