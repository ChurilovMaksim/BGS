import sys,re,json,collections,hashlib
from pathlib import Path
root=Path('/workspace/shared/bgs-cycle54-integration')
sys.path.insert(0,str(root/'computations/maintenance'))
from tex_source_graph import active_tex,reachable_tex_paths,literal_input_names
from audit_manuscript_references import audit
base=root/'manuscript'; files=reachable_tex_paths(root); fn=lambda p:p.relative_to(base).as_posix()
# Preserve actual line numbers by processing comments one line at a time for headings.
events=[];part=None;parts=[];count=collections.Counter()
def visit(path):
 global part
 for i,line in enumerate(path.read_text().splitlines(),1):
  if line.lstrip().startswith('%'):continue
  m=re.match(r'^\s*\\input\{([^{}]+)\}',line)
  if m:
   target=base/m[1]
   if not target.suffix:target=target.with_suffix('.tex')
   events.append({'kind':'input','file':fn(path),'line':i,'target':fn(target),'part':part})
   visit(target)
  m=re.match(r'^\s*\\(part|section|subsection)(\*?)\{(.*?)\}(?:\\label|$)',line)
  if m:
   typ,star,title=m.groups();count[typ+star]+=1
   e={'kind':typ+star,'title':title,'file':fn(path),'line':i}
   if typ=='part':
    part=title;parts.append(e)
   if typ=='section' and not star:e['sequence_number']=count['section']
   e['part']=part;events.append(e)
  m=re.match(r'^\s*\\(?:phantomsection)?\\?addcontentsline\{toc\}\{([^{}]+)\}\{(.*)\}',line)
  if m:events.append({'kind':'toc','level':m[1],'title':m[2],'file':fn(path),'line':i,'part':part})
visit(base/'BGS_unified.tex')
# Find duplicate numbered top-level section titles independently of chapter divider.
by=collections.defaultdict(list)
for e in events:
 if e['kind']=='section':by[e['title']].append(e)
dups={k:v for k,v in by.items() if len(v)>1}
sha={fn(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
# same exact bytes included via differently-named sources
shag=collections.defaultdict(list)
for f,h in sha.items():shag[h].append(f)
explicit=[x for x in events if x['kind']=='toc' and x['level']=='part']
missing=[e for e in parts if not any(x['file']==e['file'] and x['line']==e['line']+1 for x in explicit)]
unreachable=sorted(fn(p) for p in base.rglob('*.tex') if p not in files)
report={'files':len(files),'direct_master_inputs':len(literal_input_names((base/'BGS_unified.tex').read_text(),base/'BGS_unified.tex')),'counts':dict(count),'parts':parts,'missing_following_part_toc':missing,'exact_duplicate_input_content':[v for v in shag.values() if len(v)>1],'duplicate_numbered_titles':dups,'unreachable_tex':unreachable,'events':events,'sha256':sha,'reference_audit':audit(root)}
Path('inventory.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print({k:report[k] for k in ['files','direct_master_inputs','counts','missing_following_part_toc','exact_duplicate_input_content','unreachable_tex','reference_audit']})
print('duplicate numbered titles',len(dups))
for k,v in dups.items(): print(k,[(x['file'],x['line'],x['sequence_number']) for x in v])
