"""Read-only local candidate structure and source coverage, no scientific proof gate."""
if not __debug__:raise RuntimeError('assertions required')
import json,subprocess as sp,hashlib,re,unicodedata
from pathlib import Path
S=Path('/workspace/shared/hilbert0101');R=S/'integrate2';A=S/'audit';E=R/'evidence/research/hilbert_global_heat_current_lie_2640_2657_20270101'
BASE='fb4f43a1a324682ea655facf25b8ae63b36e4c19'
def old(p):return sp.check_output(['git','-C',str(R),'show',BASE+':'+p])
def now(p):return (R/p).read_bytes()
def sha(b):return hashlib.sha256(b).hexdigest()
M=json.loads((E/'MANIFEST.json').read_bytes());assert M['base_commit']==BASE
allassets={}
for v in M['assets'].values():allassets.update(v)
allassets.update(M['shared_assets']);assert all(sha(now(p))==h for p,h in allassets.items())
ids={'BGS-TRACE-'+str(n) for n in range(2640,2658)}
oldcounts={}
for p,key in [('record/claims.json','claims'),('record/claim_verification_inventory.json','claims'),('record/claim_integration_epochs.json','after_wave3')]:
 a=json.loads(old(p));b=json.loads(now(p)); x={i['id']:i for i in a[key]};y={i['id']:i for i in b[key]};assert set(y)-set(x)==ids and all(x[i]==y[i] for i in x)
 assert not any('BGS-TRACE-'+str(i) in y for i in range(2630,2634))
 oldcounts[p]=len(x)
p='record/mathematics_topics.json';a=json.loads(old(p));b=json.loads(now(p));assert all(set(v)<=set(b['topics'][k]) for k,v in a['topics'].items())
for p in ('RESEARCH.md','record/claim_ledger.md'):
 a=old(p).decode();b=now(p).decode();_,_,y=a.partition('\n\n');assert b.endswith(y) and all(b.count(i)==1 for i in ids)
p='literature/external_dependencies.json';assert old(p)==now(p)
a=json.loads(old('literature/metadata_audit.json'));b=json.loads(now('literature/metadata_audit.json'));ra={i['id']:i for i in json.loads(now(a['cache']))['records']};rb={i['id']:i for i in json.loads(now(b['cache']))['records']};assert set(ra)==set(rb) and len(ra)==200
changes=0
for i in ra:
 for k,v in ra[i].items():
  if k in ('direct_claim_dependencies','transitive_claim_dependencies'):assert set(v)<=set(rb[i][k])
  else:assert v==rb[i][k]
 changes+=ra[i]!=rb[i]
direct=sum(len(set(rb[i]['direct_claim_dependencies'])-set(ra[i]['direct_claim_dependencies'])) for i in ra)
assert direct==5 and sha(now(b['cache']))==now(b['digest']).decode().split()[0]
p='manuscript/BGS_unified.tex';a=old(p).decode();b=now(p).decode();line='\\input{unified_sections/hilbert_global_heat_current_lie_2640_2657.tex}';assert b.count(line)==1 and b.replace(line+'\n','')==a
t=R/'manuscript/unified_sections/hilbert_global_heat_current_lie_2640_2657.tex';ch=t.read_text()
frags=re.split(r'\\noindent\\textbf\{(BGS-TRACE-\d+)\.\} \\BgsSource\{([^}]+)\}\{Exact proof source\.\}\\par\n% source SHA256 ([a-f0-9]{64})\n',ch)
G=dict(zip('ΔΘΛΞΠΣΨαβγδεηθκλμξπρστφχψω','Delta Theta Lambda Xi Pi Sigma Psi alpha beta gamma delta epsilon eta theta kappa lambda mu xi pi rho sigma tau phi chi psi omega'.split()))
O={'±':'pm','×':'times','·':'cdot','↑':'uparrow','→':'to','↔':'leftrightarrow','↓':'downarrow','↦':'mapsto','⇒':'Rightarrow','∂':'partial','∇':'nabla','∈':'in','∉':'notin','∏':'prod','∑':'sum','−':'-','√':'surd','∞':'infty','∧':'wedge','∩':'cap','∪':'cup','∫':'int','∼':'sim','≈':'approx','≍':'asymp','≠':'ne','≤':'le','≥':'ge','≪':'ll','≫':'gg','≼':'preceq','≳':'gtrsim','⊂':'subset','⊕':'oplus','⊗':'otimes','⋯':'cdots','⌈':'lceil','⌉':'rceil','⌊':'lfloor','⌋':'rfloor','⟨':'langle','⟩':'rangle','ℓ':'ell','ℐ':'mathcal I','ℰ':'mathcal E','‖':'Vert','µ':'mu','′':'prime','§':'S','…':'ldots','̂':'^','½':'1/2','ᐟ':'/','ĝ':'g','ő':'o','ᴿ':'R','ᵀ':'T'}
mapping=G|O
def norm(s,tex=False):
 if tex:
  s=re.sub(r'\\(?:begin|end)\{aligned\}','',s)
  s=re.sub(r'\\(?:subsection|subsubsection|paragraph|ensuremath|textsuperscript|textit|textbf|emph|mathord|allowbreak|endgroup)\b','',s)
  s=re.sub(r'\\text(?:backslash|asciicircum|asciitilde|bar|less|greater)\{\}',' ',s)
  s=s.replace(r'\H{o}','o').replace(r'\^{g}','g')
 s=unicodedata.normalize('NFKC',''.join(mapping.get(c,c) for c in s));return ''.join(c for c in s if c.isalnum())
covered={}
for i in range(1,len(frags),4):
 c,p,h,tex=frags[i:i+4];assert c in ids and p not in covered and M['assets'][c][p]==h==sha(now(p))
 a=norm(now(p).decode());b=norm(tex,True);assert a==b,p
 covered[p]=len(a)
assert set(covered)=={p for v in M['assets'].values() for p in v if '/registration_' not in p}
result={'scope':'read-only local exact metadata and article normalized alphanumeric source coverage (not symbol/glyph semantics); no hosted certification or merge claim','base':BASE,'registry_sha256':sha(now('record/claims.json')),'manifest_sha256':sha((E/'MANIFEST.json').read_bytes()),'chapter_sha256':sha(t.read_bytes()),'old_rows_exact':oldcounts,'new_ids':sorted(ids),'bound_assets':len(allassets),'external_contracts':len(ra),'external_impacts':changes,'new_direct_edges':direct,'article_exact_normalized_source_characters':covered,'status':'PASS'}
pdfdir=A/'second_strict_full';build=pdfdir/'build_manifest.json'
if build.is_file():
 D=json.loads(build.read_bytes());assert D['status']=='PASS' and D['sources_unchanged'] and not D['forbidden_warnings']
 assert all(sha(now(p))==h for p,h in D['source_sha256'].items())
 assert sha((pdfdir/'BGS_unified.pdf').read_bytes())==D['pdf_sha256']
 assert all(not p['returncode'] and sha((pdfdir/p['log']).read_bytes())==p['sha256'] for p in D['passes'])
 result.update(strict_sources=len(D['source_sha256']),pass_rehashes=len(D['passes']),pdf_sha256=D['pdf_sha256'],page_count=D['page_count'])
print(json.dumps(result,indent=2))
