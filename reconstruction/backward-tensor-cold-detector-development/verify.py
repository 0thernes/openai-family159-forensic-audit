from pathlib import Path
import argparse,hashlib,json,subprocess,sys,os,tempfile
p=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--upstream',type=Path);args=a.parse_args()
seen=set()
for line in (p/'SHA256SUMS').read_text(encoding='utf8').splitlines():
 h,n=line.split('  ',1);q=(p/n).resolve();assert q.is_relative_to(p) and n not in seen and H(q.read_bytes())==h,n;seen.add(n)
assert seen=={q.relative_to(p).as_posix() for q in p.rglob('*') if q.is_file() and q.name!='SHA256SUMS'}
r=json.loads((p/'SOURCE-PROVENANCE.json').read_bytes());assert len(r)==4
env=os.environ.copy()
if args.upstream:env['FAMILY159_UPSTREAM']=str(args.upstream.resolve())
counts={'backward-tensor-exact-budget':12000,'candidate-major-cold-detector-direct':11229};total=0;blobs=[]
for n,row in r.items():
 q=p/n
 for f,v in row['included'].items():assert H((q/f).read_bytes())==v['sha256'],(n,f)
 if n not in counts:continue
 script=q/('verify.py' if args.upstream else 'verify-offline.py')
 with tempfile.TemporaryDirectory(prefix='family159-backward-cold-') as tmp:
  d=Path(tmp);s=d/'verify.py';s.write_bytes(script.read_bytes())
  subprocess.check_output([sys.executable,'-B',str(s)],cwd=d,env=env)
  actual=json.loads((d/'result.json').read_bytes())
 assert actual==json.loads((q/'result.json').read_bytes()),n
 review=json.loads((p/(n+'-independent-review')/'result.json').read_bytes())
 assert actual['checks']==review['exact_controls']==counts[n] and review['primary']==row['source_manifest_sha256'] and review['replay_equal']
 total+=actual['checks'];blobs.extend(actual['source_blobs'].values());print(n,actual['checks'])
assert total==23229 and len(blobs)==6 and len(set(blobs))==5
h=json.loads((p/'hosted-replay-status.json').read_bytes())
assert h['build_exit']==124 and h['last_reported_tasks']==11776 and h['reported_total_tasks']==11808
assert h['axiom_audit']==h['fresh_kernel_replay']=='not reached'
assert h['followup_status_at_review'].startswith('in progress')
print('PASS',total,'finite controls, manifest and archived timeout metadata;', 'five distinct pinned source blobs verified' if args.upstream else 'source IDs metadata only')
