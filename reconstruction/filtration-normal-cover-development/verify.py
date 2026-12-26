from pathlib import Path
import hashlib,json,sys,argparse,subprocess
P=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
a=argparse.ArgumentParser();a.add_argument('--upstream');o=a.parse_args()
seen=set()
for line in (P/'SHA256SUMS').read_text(encoding='ascii').splitlines():
 h,n=line.split('  ',1);q=(P/n).resolve();assert q.is_relative_to(P) and n not in seen and H(q.read_bytes())==h;seen.add(n)
assert seen=={f.relative_to(P).as_posix()for f in P.rglob('*')if f.is_file()and f.name!='SHA256SUMS'}
prov=json.loads((P/'SOURCE-PROVENANCE.json').read_bytes())
assert len(prov)==2
for row in prov.values():
 for n,r in row['included'].items():assert H((P/n).read_bytes())==r['sha256'] and row['original_members'][r['original_name']]==r['original_sha256']
argv=['--upstream',o.upstream] if o.upstream else []
r=json.loads(subprocess.check_output([sys.executable,'-B',str(P/'verify-primary.py'),'--compare',*argv]))
i=json.loads(subprocess.check_output([sys.executable,'-B',str(P/'verify-independent.py'),*argv]))
assert r['exact_controls']['UT_mixed_difference_identities']==2100 and i['controls']=={'floors':15000,'graded':29400,'uniform':29400,'ut_mixed':420,'ut_sharp':125}
assert r['source_verified']==i['source_verified']==bool(o.upstream)
print('PASS filtration-normal-cover primary+independent exact arithmetic;', 'exact Git source checked' if o.upstream else 'historical source pin only; no Lean')
