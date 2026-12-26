"""Offline companion integrity check; no external file or Lean execution."""
from pathlib import Path
from hashlib import sha256
import json

P=Path(__file__).resolve().parent
def h(q):return sha256(q.read_bytes()).hexdigest()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def load(n):return json.loads((P/n).read_text(encoding='utf8'))
def main():
    paths=sorted(q for q in P.rglob('*') if q.is_file() and q.name!='SHA256SUMS')
    raw=''.join(f'{h(q)}  {q.relative_to(P).as_posix()}\n' for q in paths).encode()
    require(raw==(P/'SHA256SUMS').read_bytes(),'stale/incomplete v2 manifest')
    prov=load('SOURCE_PROVENANCE.json')
    require(prov['original_manifest_sha256']=='22487b819b9b91a9c5149b1290f1b3ce689093277fb390b1184ce985dde8ccd9','original seal')
    require(len(prov['files'])==5,'source provenance')
    for r in prov['files']:require(h(P/r['path'])==r['public_sha256'],r['path'])
    orig=load('ORIGINAL-RESULT.json');replay=load('REPLAY-RESULT.json');checked=replay.pop('strengthened_checks')
    require(replay==orig,'replay not equal to original finite output')
    require(orig['source_commit']=='3344da59991ed94f9ba711217b29c1d760badfa6' and len(orig['sources'])==12,'source pins')
    require(checked=={'source_object_pins':12,'recomputed_git_blob_sha1':12,'every_elevated_AP_at_most_M':True,
        'coprime_step_elevated_AP_strictly_below_M':True,'explicit_witness_at_M':True,'exact_maximum_M':True,
        'original_semantic_receipt_match':True},'strengthened controls')
    rows=orig['rank1_exact']
    require([r['M'] for r in rows]==[17,19,23,31] and all(r['N']==r['M']**2 and r['max_elevated_AP']==r['M'] for r in rows) and sum(r['APs_tested'] for r in rows)==5839855,'finite maximum counts')
    require(len(orig['rank_d_CRT'])==3 and orig['dirichlet_exact_controls']==120 and orig['triangular_recurrence_round_controls']==168,'other controls')
    qa=load('PDF-QA.json')
    require(qa['pages']==3 and qa['embedded_files']==0 and qa['out_of_bounds_spans']==[] and qa['overfull_hboxes']==0 and qa['pdf_sha256']==h(P/'Reset-Power-Appendix.pdf'),'PDF receipt')
    require('not new AP-free density theorem or manuscript refutation' in replay['scope'],'scope mismatch')
    print(f'Verified {len(paths)} v2 members, exact finite receipt consistency and source pins. No external or Lean run.')
if __name__=='__main__':main()