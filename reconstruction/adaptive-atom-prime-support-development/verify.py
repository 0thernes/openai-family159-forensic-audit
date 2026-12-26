from pathlib import Path
import argparse,hashlib,json,subprocess,sys
P=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
pa=argparse.ArgumentParser();pa.add_argument('--upstream');args=pa.parse_args()
seen=set()
for line in (P/'SHA256SUMS').read_text(encoding='ascii').splitlines():
 h,n=line.split('  ',1);q=(P/n).resolve();assert q.is_relative_to(P) and n not in seen and H(q.read_bytes())==h;seen.add(n)
assert seen=={f.relative_to(P).as_posix()for f in P.rglob('*')if f.is_file()and f.name!='SHA256SUMS'}
p=json.loads((P/'SOURCE-PROVENANCE.json').read_bytes());assert len(p)==2
for row in p.values():
 for f,v in row['included'].items():assert H((P/f).read_bytes())==v['sha256'] and row['original_members'][v['original_name']]==v['original_sha256']
argv=['--upstream',args.upstream]if args.upstream else []
r=json.loads(subprocess.check_output([sys.executable,'-B',str(P/'verify-independent.py'),*argv]))
assert r['independent_polynomial_cases']==480 and r['independent_projected_mass_points']==67252 and r['independent_conditional_crt_points']==59776 and r['adaptive_bad_depth_controls']==6000 and r['source_score_budget_controls']==108
print('PASS adaptive atom-prime original and independent exact finite controls;', 'exact source object checked' if args.upstream else 'source pin metadata only; no Lean')
