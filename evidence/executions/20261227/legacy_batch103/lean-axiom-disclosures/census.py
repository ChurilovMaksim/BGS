#!/usr/bin/env python3
"""Inspect exactly the printed axiom disclosures in the pinned successful CI log.
Not a substitute for kernel proof, nor an assertion that every theorem has a print.
"""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse, collections, hashlib, json, pathlib, re, subprocess
p=argparse.ArgumentParser();p.add_argument('log',type=pathlib.Path);p.add_argument('--repo',type=pathlib.Path);p.add_argument('--ref',default='8561e09137fc5021a2e8b57e95daf2eb669b8652');a=p.parse_args()
raw=a.log.read_bytes(); digest=hashlib.sha256(raw).hexdigest()
raw_sha='ddf45ca31e823eb7297e222f44370dcf11aedfb9b4d22877a5e8cf31165f0055'
filtered_sha='e965008ca26788e85a26819c80fd2c5671e114f97d937e73eba9ce858747431a'
assert digest in (raw_sha,filtered_sha), 'unexpected log or filtered disclosure bytes'
s=re.sub(r'^\d{4}-\d\d-\d\dT[^ ]+Z ', '', raw.decode(),flags=re.M)
assert 'Build completed successfully (9242 jobs).' in s
pattern=r"info: (Bgs/[^:]+):(\d+):(\d+): '([^\n]+)' (?:depends on axioms: \[([\s\S]*?)\]|does not depend on any axioms)"
rows=[]
for m in re.finditer(pattern,s):
 axioms=[v.strip() for v in m[5].split(',') if v.strip()] if m[5] else []
 rows.append({'file':'formalization/'+m[1],'line':int(m[2]),'theorem':m[4],'axioms':axioms})
assert len(rows)==len(re.findall(r'depends on axioms:|does not depend on any axioms',s))==2945
assert not re.search(r"declaration uses 'sorry'|sorryAx",s)
standard={'propext','Quot.sound','Classical.choice','choice'}
native=[r for r in rows if any('._native.native_decide.' in v for v in r['axioms'])]
unknown=[r for r in rows if any(v not in standard and '._native.native_decide.' not in v for v in r['axioms'])]
assert len(native)==39 and not unknown
out={'tested_remote_head':'8561e09137fc5021a2e8b57e95daf2eb669b8652','tested_tree':'7b011f85337a1b51507e927d28080f5e7e7bf475','workflow_run':52091972857,'job':161072887779,'raw_log_sha256':raw_sha,'filtered_disclosures_sha256':filtered_sha,'printed_records':len(rows),'unique_printed_names':len({r['theorem'] for r in rows}),'axiom_free_printed_records':sum(not r['axioms'] for r in rows),'native_decide_printed_records':len(native),'native_files':dict(collections.Counter(r['file'] for r in native)),'unexpected_printed_axioms':unknown,'rows':rows,'scope':'Every #print axioms disclosure present in exact successful log, not every Lean declaration or mathematical claim; native_decide relies on trusted executable evaluation, not exclusively kernel reduction.'}
# Optional static lexical scan of the exact source import closure; no claim of Lean parser equivalence.
if a.repo:
 def git(*args):return subprocess.check_output(['git','-C',str(a.repo),*args],text=True)
 assert git('rev-parse',a.ref+'^{tree}').strip()==out['tested_tree']
 def strip(s):
  i=0;depth=0;v=[]
  while i<len(s):
   if depth:
    if s.startswith('/-',i):depth+=1;i+=2
    elif s.startswith('-/',i):depth-=1;i+=2
    else:
     if s[i]=='\n':v.append('\n')
     i+=1
   elif s.startswith('/-',i):depth=1;i+=2
   elif s.startswith('--',i):
    n=s.find('\n',i);i=len(s) if n<0 else n
   elif s[i]=='"':
    v.append(' ');i+=1
    while i<len(s):
     if s[i]=='\\':i+=2
     elif s[i]=='"':i+=1;break
     else:i+=1
   else:v.append(s[i]);i+=1
  assert depth==0
  return ''.join(v)
 seen=set();todo=['formalization/Bgs.lean'];tokens=[]
 while todo:
  f=todo.pop()
  if f in seen:continue
  seen.add(f);source=git('show',a.ref+':'+f);code=strip(source)
  for line in code.splitlines():
   if line.startswith('import '):
    for mod in line.split()[1:]:
     if mod.startswith('Bgs'):todo.append('formalization/'+mod.replace('.','/')+'.lean')
  for j,line in enumerate(code.splitlines(),1):
   for tok in re.findall(r'(?<![\w.])(?:sorry|admit|native_decide)(?![\w.])',line):tokens.append({'file':f,'line':j,'token':tok})
   if re.match(r'^\s*(?:private\s+|protected\s+)*axiom\s+',line):tokens.append({'file':f,'line':j,'token':'axiom-command'})
 out['static_source']={'import_closure_files':len(seen),'token_counts':dict(collections.Counter(x['token'] for x in tokens)),'token_hits':tokens,'limitation':'Comment/string-stripped lexical scan; not Lean elaboration, raw source guard not proof.'}
print(json.dumps(out,ensure_ascii=False,indent=2))
