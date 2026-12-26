from pathlib import Path
import hashlib,subprocess,re,json,csv,io,argparse
ap=argparse.ArgumentParser(description='Recompute source locator inventory from immutable Git objects');ap.add_argument('--upstream',required=True,type=Path);ap.add_argument('--output',required=True,type=Path);a=ap.parse_args();R=a.upstream.resolve();O=a.output.resolve();O.mkdir(parents=True,exist_ok=False);C='3344da59991ed94f9ba711217b29c1d760badfa6';base='preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026';H=lambda b:hashlib.sha256(b).hexdigest();G=lambda *a:subprocess.check_output(['git','-C',str(R),*a]);tree=G('ls-tree','-r','-z',C).split(b'\0');objects={}
for item in tree:
 if not item:continue
 info,p=item.split(b'\t'); mode,typ,oid=info.decode().split();objects[p.decode()]=(typ,oid)
paths=sorted(p for p in objects if p.startswith(base+'/'));leanroot='lean/OAI/Combinatorics/Progressions/';selected=['LICENSE','lean/lean-toolchain','lean/lake-manifest.json','lean/docs/159.md','lean/ComparatorChallenges/ErdosReciprocal.lean','lean/ComparatorChallenges/ErdosReciprocal.json']+[leanroot+p for p in ['Main.lean','Model.lean','Results/FullLibrary.lean','Results/Conclusions.lean','Estimates/UniformRelativePatchSource.lean','Estimates/PreparedRelativePositivePassage.lean','Estimates/RelativePatchScalarBaseFin.lean']]; paths+=selected
assert len(set(paths))==len(paths);batch=G('cat-file','--batch',) if False else subprocess.check_output(['git','-C',str(R),'cat-file','--batch'],input=''.join(objects[p][1]+'\n' for p in paths).encode());f=io.BytesIO(batch);blobs={};receipt=[]
for p in paths:
 oid,typ,size=f.readline().decode().split();b=f.read(int(size));assert f.read(1)==b'\n';assert oid==objects[p][1] and typ=='blob';assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==oid;blobs[p]=b;receipt.append({'path':p,'git_blob':oid,'sha256':H(b),'bytes':len(b),'lines':b.count(b'\n') if not p.endswith('.pdf') else None})
assert f.read()==b'';rows=[];alllabels={};ref_occ=[]
for p,b in blobs.items():
 if not p.endswith('.tex'):continue
 s=b.decode();
 for m in re.finditer(r'\\label\{([^}]+)\}',s):alllabels[m[1]]=p+':'+str(s.count('\n',0,m.start())+1)
 for m in re.finditer(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',s):ref_occ.append((p,s.count('\n',0,m.start())+1,m[1]))
 starts=list(re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|definition|claim|remark)\}(?:\[([^\]]+)\])?',s))
 for i,m in enumerate(starts):
  end=s.find('\\end{'+m[1]+'}',m.end());assert end>=0;span=s[m.end():end]; lab=re.search(r'\\label\{([^}]+)\}',span); nxt=starts[i+1].start() if i+1<len(starts) else len(s);proof=s[end:nxt];statement_refs=sorted(set(re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',span)));following_refs=sorted(set(re.findall(r'\\(?:ref|eqref|autoref)\{([^}]+)\}',proof)));rows.append({'path':p.removeprefix(base+'/'),'line':s.count('\n',0,m.start())+1,'end_line':s.count('\n',0,end)+1,'type':m[1],'title':m[2] or '', 'label':lab[1] if lab else '', 'statement_refs':'; '.join(statement_refs),'following_span_refs':'; '.join(following_refs),'review_status':'source indexed; proof not independently validated'})
(O/'exact-source-manifest.json').write_text(json.dumps({'commit':C,'objects':receipt},indent=2),encoding='utf8');
with (O/'theorem-environments.csv').open('w',encoding='utf-8-sig',newline='') as f: w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
(O/'reference-index.json').write_text(json.dumps({'labels':alllabels,'references':ref_occ,'unresolved':[x for x in ref_occ if x[2] not in alllabels]},ensure_ascii=False,indent=2),encoding='utf8')
# exact named Lean dependency source locator inventory: lexical declarations, no proof replay
lean=[]
for p,b in blobs.items():
 if not p.endswith('.lean'):continue
 s=b.decode();imports=[m[1] for m in re.finditer(r'^import\s+(\S+)',s,re.M)];names=[{'name':m[1],'line':s.count('\n',0,m.start())+1} for m in re.finditer(r'^(?:noncomputable\s+)?(?:private\s+)?(?:theorem|lemma|def|abbrev)\s+(\S+)',s,re.M)];lean.append({'path':p,'imports':imports,'declarations':names,'lexical_sorry_occurrences':len(re.findall(r'\bsorry\b',s))})
(O/'lean-source-locators.json').write_text(json.dumps(lean,indent=2),encoding='utf8');print('objects',len(paths),'paper',len(paths)-len(selected),'theorem envs',len(rows),'labels',len(alllabels),'refs',len(ref_occ),'unresolved',len([x for x in ref_occ if x[2] not in alllabels]));print('types',__import__('collections').Counter(x['type'] for x in rows))
