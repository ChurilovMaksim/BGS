#!/usr/bin/env python3
"""Exact historical #603 axiom PRINT census; lexical source coverage only."""
import argparse, collections, gzip, hashlib, json, re, subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=HERE.parents[3])
p.add_argument('--output',type=Path,default=HERE/'axiom_receipt.json.gz')
p.add_argument('--check',action='store_true')
args=p.parse_args();R=args.root
A=R/'record/audits/editorial_review_cycle6_20261228/lean_ci_603'
rbytes=(A/'receipt.json').read_bytes();r=json.loads(rbytes)
HEAD=r['head']; BASE='2c6bd4c9a07c81d85ff4a4b55894adf0d40d568f'
def need(c,msg):
 if not c: raise ValueError(msg)
def sha(x): return hashlib.sha256(x).hexdigest()
def git(*xs): return subprocess.check_output(['git','-C',str(R),*xs])
def get(p,h=HEAD):return git('show',h+':'+p)
PUBLIC_BASE='5a5f00d2be7b18657c29c823f2ba27ffdbf480cb'
try:
 base_tree=git('rev-parse',BASE+'^{tree}').decode().strip()
except subprocess.CalledProcessError:
 base_tree=git('rev-parse',PUBLIC_BASE+'^{tree}').decode().strip()
need(base_tree=='40cf8c922b10263f17b0741b0835071a6fa61618','current base tree')
raw=gzip.decompress((A/'job.log.gz').read_bytes())
need(len(raw)==r['log_bytes'] and sha(raw)==r['log_sha256'],'raw log integrity')
s=raw.decode(); lines=s.splitlines()
for key in ('head','tested_merge'):
 b=gzip.decompress((A/(key+'.commit.gz')).read_bytes())
 need(hashlib.sha1(b'commit '+str(len(b)).encode()+b'\0'+b).hexdigest()==r[key],'commit '+key)
 need(b.startswith(('tree '+r['tree']+'\n').encode()),'tree in commit '+key)
 need(git('rev-parse',r[key]+'^{tree}').decode().strip()==r['tree'],'exact tree '+key)
need(r['tested_merge'] in s,'checked out merge in log')
need(f"Build completed successfully ({r['lake_jobs']} jobs)." in s,'build conclusion')
timestamp=r'^\d{4}-\d\d-\d\dT[^ ]+Z '
def clean(line):return re.sub(timestamp,'',line,count=1)
ordinary={'propext','Classical.choice','Quot.sound'}
def classify(axioms):
 if not axioms:return 'no_axioms_disclosed'
 native=[x for x in axioms if re.fullmatch(r'[\w.\-₀-₉]+\._native\.native_decide\.ax_\d+_\d+',x)]
 unexpected=[x for x in axioms if x not in ordinary and x!='choice' and x not in native]
 if unexpected:return 'unexpected_ax_name'
 if native:return 'native_decide_trust'
 if 'choice' in axioms:return 'ordinary_choice_raw_short_name_requires_context'
 return 'ordinary_foundations'
def parse_log(lines):
 prints=[];built={};i=0
 hdr=re.compile(r"^info: (\S+\.lean):(\d+):(\d+): '(.*?)' (depends on axioms: \[.*|does not depend on any axioms)$")
 while i<len(lines):
  text=clean(lines[i]); n=i+1
  m=re.search(r'\bBuilt (Bgs(?:\.[A-Za-z0-9_]+)*)(?:\s|$)',text)
  if m:built.setdefault(m[1],[]).append(dict(line=n,raw=lines[i]))
  if 'depends on axioms:' in text or 'does not depend on any axioms' in text:
   m=hdr.fullmatch(text);need(m is not None,'unparsed disclosure header at '+str(n))
   payload=m[5]; chunks=[lines[i]]
   if payload.startswith('depends on axioms: ['):
    while not payload.rstrip().endswith(']'):
     i+=1;need(i<len(lines),'truncated disclosure')
     c=clean(lines[i]);need(c.startswith((' ','\t')) and not re.search(r'\b(info:|warning:|error:|Built)\b',c),'unexpected continuation at '+str(i+1))
     payload+=' '+c.strip();chunks.append(lines[i])
    ax=[z.strip() for z in payload[len('depends on axioms: ['):-1].split(',') if z.strip()]
   else:ax=[]
   prints.append(dict(log_start=n,log_end=i+1,raw_lines=chunks,source='formalization/'+m[1],print_line=int(m[2]),print_column=int(m[3]),name=m[4],axioms_raw=ax,trust_class=classify(ax)))
  i+=1
 return prints,built
prints,built=parse_log(lines)
need(len(built)==r['built_project_modules'],'module count')
def strip(s):
 # preserve line count; strip nested comments and ordinary string literals
 i=0;depth=0;v=[]
 while i<len(s):
  if depth:
   if s.startswith('/-',i):depth+=1;i+=2
   elif s.startswith('-/',i):depth-=1;i+=2
   else:
    if s[i]=='\n':v.append('\n')
    i+=1
  elif s.startswith('/-',i):depth=1;v.append(' ');i+=2
  elif s.startswith('--',i):
   n=s.find('\n',i);i=len(s) if n<0 else n
  elif s[i]=='"':
   v.append(' ');i+=1
   while i<len(s):
    if s[i]=='\\':i+=2
    elif s[i]=='"':i+=1;break
    else:
     if s[i]=='\n':v.append('\n')
     i+=1
  else:v.append(s[i]);i+=1
 need(depth==0,'unterminated block comment')
 return ''.join(v)
decl_re=re.compile(r'^\s*(?:@\[[^\]]+\]\s*)?(?:(?:private|protected|noncomputable|local|scoped|public|unsafe|partial)\s+)*(theorem|lemma|def|abbrev|opaque|instance|axiom)\s+([^\s:{(=]+)')
def names_source(source):
 stack=[];ds=[]
 for ln,l in enumerate(source.splitlines(),1):
  st=l.strip()
  m=re.fullmatch(r'namespace\s+(\S+)',st)
  if m:stack.append(('namespace',m[1]));continue
  m=re.fullmatch(r'(?:@\[[^\]]+\]\s*)?(?:(?:public|noncomputable)\s+)?section(?:\s+(\S+))?',st)
  if m:stack.append(('section',m[1]));continue
  if re.fullmatch(r'end(?:\s+\S+)?',st):
   if stack:stack.pop()
   continue
  m=decl_re.match(l)
  if m:
   kind,name=m.groups()
   # anonymous instance declarations have no identifier, often start with '['.
   if name.startswith(('[','«')) or name in ('where','by'):continue
   ns='.'.join(k for typ,k in stack if typ=='namespace')
   fq=name.removeprefix('_root_.') if name.startswith('_root_.') else (ns+'.'+name if ns else name)
   ds.append(dict(kind=kind,name=fq,short=name,line=ln))
 return ds
modules={}
decls=collections.defaultdict(list)
src_lines={}
for mod in sorted(built):
 p='formalization/'+mod.replace('.','/')+'.lean'
 b=get(p);text=b.decode();lex=strip(text)
 ds=names_source(lex)
 for d in ds:decls[d['name']].append({'source':p,**d})
 modules[p]=dict(source_sha256=sha(b),lexical_declaration_kind_counts=dict(collections.Counter(d['kind'] for d in ds)),native_decide_tokens=len(re.findall(r'\bnative_decide\b',lex)),suspect_tokens={tok:[ix+1 for ix,l in enumerate(lex.splitlines()) if re.search(r'\b'+tok+r'\b',l)] for tok in ('sorry','sorryAx','admit','axiom','unsafe')})
 src_lines[p]=text.splitlines()
# every printed event is tied to exact source command line, name suffix, and
# lexical declaration as available. Cross-module prints are allowed.
for d in prints:
 p=d['source'];need(p in modules,'print source not built '+p)
 ln=d['print_line'];need(1<=ln<=len(src_lines[p]),'invalid source printed line')
 l=src_lines[p][ln-1];d['source_command']=l
 m=re.search(r'#print\s+axioms\s+([^\s]+)',l)
 d['source_command_matches_suffix']=bool(m and (d['name']==m[1] or d['name'].endswith('.'+m[1])))
 d['lexical_declarations']=decls.get(d['name'],[])
 if d['lexical_declarations']:
  d['lexical_kind']=d['lexical_declarations'][0]['kind'] if len(d['lexical_declarations'])==1 else 'ambiguous'
 else:d['lexical_kind']='unmatched_lexically'
 d['source_sha256']=modules[p]['source_sha256']
# Counts of names, not number of all compiled theorems.
by_name=collections.defaultdict(list)
for d in prints:by_name[d['name']].append(d)
duplicates={name:[dict(log_start=x['log_start'],source=x['source'],print_line=x['print_line'],axioms=x['axioms_raw']) for x in ds] for name,ds in by_name.items() if len(ds)>1}
conflicts={n:v for n,v in duplicates.items() if len({tuple(x['axioms']) for x in v})>1}
lex_theorems=[d for ds in decls.values() for d in ds if d['kind'] in ('theorem','lemma')]
missing=[d for d in lex_theorems if d['name'] not in by_name]
native=[d for d in prints if d['trust_class']=='native_decide_trust']
registry=json.loads(get('record/claims.json'))['claims']
claims_for_mod=collections.defaultdict(list)
for c in registry:
 for f in c.get('formalization',[]):claims_for_mod[f].append(c['id'])
native_sources=[]
for p,m in modules.items():
 if not m['native_decide_tokens']:continue
 hits=[d['name'] for d in native if d['source']==p]
 native_sources.append(dict(source=p,source_sha256=m['source_sha256'],lexical_native_tokens=m['native_decide_tokens'],native_printed_names=hits,direct_claim_links=claims_for_mod[p]))
# excluded drafts only, lexical scan; do not count against built code
all_files=[p for p in git('ls-tree','-r','--name-only',HEAD,'formalization').decode().splitlines() if p.endswith('.lean')]
excluded=[p for p in all_files if p not in modules]
excluded_sorry={p:len(re.findall(r'\bsorry\b',strip(get(p).decode()))) for p in excluded}
out=dict(schema='bgs-historical-axiom-print-census-v1',head=HEAD,tested_merge=r['tested_merge'],tree=r['tree'],current_audit_base=BASE,archived_receipt_sha256=sha(rbytes),raw_log_sha256=sha(raw),scope='exact historical compiler print events plus lexical source census; not exhaustive environment-level axiom or claim proof coverage',summary=dict(
 prints=len(prints),unique_names=len(by_name),wrapped_events=sum(d['log_end']>d['log_start'] for d in prints),
 trust_class=dict(collections.Counter(d['trust_class'] for d in prints)),raw_axiom_sets=[dict(axioms=list(k),count=v) for k,v in collections.Counter(tuple(d['axioms_raw']) for d in prints).most_common()],
 printed_lexical_kind=dict(collections.Counter(d['lexical_kind'] for d in prints)),
 built_modules=len(modules),source_command_suffix_mismatch=sum(not d['source_command_matches_suffix'] for d in prints),
 lexical_theorems_lemmas=len(lex_theorems),lexical_theorem_lemma_unprinted=len(missing),lexical_other_declarations=sum(len(ds) for ds in decls.values())-len(lex_theorems),
 native_token_count=sum(m['native_decide_tokens'] for m in modules.values()),native_token_source_count=len(native_sources),
 native_printed_source_count=len({d['source'] for d in native}),
 unexpected_events=sum(d['trust_class']=='unexpected_ax_name' for d in prints),
 active_suspect_tokens={p:{k:v for k,v in m['suspect_tokens'].items() if v} for p,m in modules.items() if any(m['suspect_tokens'].values())},
 excluded_modules=len(excluded),excluded_lexical_sorry=sum(excluded_sorry.values()),
 duplicate_names=len(duplicates),conflicting_duplicate_axioms=len(conflicts)),
 duplicates=duplicates,conflicts=conflicts,modules=modules,prints=prints,lexical_unprinted_theorem_lemmas=missing,native_sources=native_sources,excluded_draft_lexical_sorry=excluded_sorry)
encoded=json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
if args.check:need(gzip.decompress(args.output.read_bytes())==encoded,'receipt content mismatch')
else:args.output.write_bytes(gzip.compress(encoded,mtime=0))
print(json.dumps(out['summary'],ensure_ascii=False,indent=2))
