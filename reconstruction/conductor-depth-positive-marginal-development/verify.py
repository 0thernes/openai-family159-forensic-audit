from pathlib import Path
import argparse,hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
pa=argparse.ArgumentParser();pa.add_argument('--upstream');a=pa.parse_args()
seen=set()
for line in (P/'SHA256SUMS').read_text(encoding='ascii').splitlines():
 h,n=line.split('  ',1);q=(P/n).resolve();assert q.is_relative_to(P) and n not in seen and H(q.read_bytes())==h;seen.add(n)
assert seen=={f.relative_to(P).as_posix() for f in P.rglob('*') if f.is_file() and f.name!='SHA256SUMS'}
prov=json.loads((P/'SOURCE-PROVENANCE.json').read_bytes());assert len(prov)==2
for row in prov.values():
 for f,v in row['included'].items():assert H((P/f).read_bytes())==v['sha256'] and row['original_members'][v['original_name']]==v['original_sha256']
argv=['--upstream',a.upstream]if a.upstream else []
raw=subprocess.check_output([sys.executable,'-B',str(P/'verify-independent.py'),*argv]);out=json.loads(raw)
assert out['own_polynomial_pushforward_marginals']==624 and out['own_marginal_density_checks']==333984
assert out['own_conditioned_crt_checks']==864 and out['own_dimension2_spectral_checks']==96 and out['own_conductor_controls']==3240
print('PASS positive conductor-depth original + independent exact finite controls;', 'exact source object checked' if a.upstream else 'source pin metadata only; no Lean')
