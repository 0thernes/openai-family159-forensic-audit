from pathlib import Path
import hashlib,json,subprocess,sys,os,argparse
p=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--upstream',type=Path);args=a.parse_args()
seen=set()
for row in (p/'SHA256SUMS').read_text(encoding='utf8').splitlines():
 digest,n=row.split('  ',1);assert n not in seen and h((p/n).read_bytes())==digest,n;seen.add(n)
assert seen=={x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file() and x.name!='SHA256SUMS'}
r=json.loads((p/'SOURCE-PROVENANCE.json').read_text(encoding='utf8'));total=0
env=os.environ.copy()
if args.upstream:env['FAMILY159_UPSTREAM']=str(args.upstream.resolve())
for n,row in r.items():
 q=p/n
 for f,v in row['included'].items():assert h((q/f).read_bytes())==v['sha256'],(n,f)
 script=q/('verify.py' if args.upstream else 'verify-offline.py')
 if not script.exists():continue
 got=json.loads(subprocess.check_output([sys.executable,'-B',str(script)],cwd=q,env=env))
 assert got==json.loads((q/'result.json').read_text(encoding='utf8')),n
 total+=got['total']
print('PASS exact finite controls',total,'and manifest;', 'source objects verified' if args.upstream else 'offline source object metadata only')
