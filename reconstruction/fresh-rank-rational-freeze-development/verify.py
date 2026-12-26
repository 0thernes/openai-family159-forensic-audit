from pathlib import Path
import argparse,hashlib,json,subprocess,sys,os,tempfile
p=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--upstream',type=Path);args=a.parse_args()
seen=set()
for l in (p/'SHA256SUMS').read_text(encoding='utf8').splitlines():
 h,n=l.split('  ',1);q=(p/n).resolve();assert q.is_relative_to(p) and n not in seen and H(q.read_bytes())==h;seen.add(n)
assert seen=={q.relative_to(p).as_posix() for q in p.rglob('*') if q.is_file() and q.name!='SHA256SUMS'}
prov=json.loads((p/'SOURCE-PROVENANCE.json').read_bytes());assert len(prov)==9
env=os.environ.copy()
if args.upstream:env['FAMILY159_UPSTREAM']=str(args.upstream.resolve())
counts={'fresh-rank-unconstrained-direct':24340,'fresh-rank-unmarked-globalization':5000,'compatible-intersection-explicit':1910,'nonabelian-rational-freeze-explicit':3500};total=0
for n,row in prov.items():
 q=p/n
 for f,v in row['included'].items():assert H((q/f).read_bytes())==v['sha256'] and len(v['original_sha256'])==64
 if n not in counts:continue
 script=q/('verify.py' if args.upstream else 'verify-offline.py')
 with tempfile.TemporaryDirectory(prefix='family159-fresh-rank-') as tmp:
  t=Path(tmp);s=t/'verify.py';s.write_bytes(script.read_bytes());subprocess.check_output([sys.executable,'-B',str(s)],cwd=t,env=env)
  actual=json.loads((t/'result.json').read_bytes())
 assert actual==json.loads((q/'result.json').read_bytes())
 rev=json.loads((p/(n+'-independent-review')/'result.json').read_bytes())
 assert (rev.get('primary') or rev.get('primary_manifest'))==row['source_manifest_sha256']
 if 'primary_controls' in rev:assert rev['primary_controls']==counts[n] and rev['private_replay_byte_identical']
 else:assert rev['original_replay']==actual
 c=actual.get('checks',actual.get('exact_checks'));assert c==counts[n];total+=c;print(n,c)
corr=(p/'fresh-rank-unmarked-globalization-corrigendum'/'README.md').read_text(encoding='utf8')
assert 'degree-at-most-r' in corr and 'zero grade d' in corr and 'zero projected' in corr
if args.upstream:
 # Separate extra independently reviewed source hashes (not required for offline arithmetic).
 up='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/'
 for name,h in [('foundations/06-cube.tex','81c4c28d0812f30a334e8eb3df2563fb792aba24'),('foundations/02-symbols.tex','b0ea107a7cd6a88f173fde51296a0da61323f626')]:
  b=subprocess.check_output(['git','-C',str(args.upstream), 'show',up+':'+base+name]);assert hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==h
assert total==34750
print('PASS',total,'finite controls, correction and manifest/provenance;', 'exact source objects checked' if args.upstream else 'source IDs metadata only; no Lean')
