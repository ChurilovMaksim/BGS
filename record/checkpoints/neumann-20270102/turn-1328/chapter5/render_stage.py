#!/usr/bin/env python3
"""Local-only provisional chapter; diplomatic full-source rendering with exact formula AST receipts.
The Pandoc dialect and chapter conventions follow the governed BGS renderers. No TRACE registration or source mutation.
"""
from pathlib import Path
import hashlib,json,re,subprocess as sp,sys,unicodedata
if not __debug__:raise RuntimeError('Verification requires assertions')
D=Path(__file__).parent;R=D/'originals';out=D/'chapter';out.mkdir(exist_ok=True)
m=json.loads((D/'SOURCE_MANIFEST.json').read_text());h=lambda b:hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
MATH_DIALECT='markdown+tex_math_single_backslash+tex_math_dollars-auto_identifiers'
pandoc=lambda data,f,t,*args:sp.check_output(['pandoc','-f',f,'-t',t,*args],input=data)
parse=lambda b:json.loads(pandoc(b,MATH_DIALECT,'json'))
def walk(x):
 if isinstance(x,list):
  for y in x:yield from walk(y)
 elif isinstance(x,dict):
  if 't'in x:yield x
  for y in x.values():yield from walk(y)
GREEK={c:v for c,v in zip('ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρστυφχψωℓ',('Alpha','Beta','Gamma','Delta','Epsilon','Zeta','Eta','Theta','Iota','Kappa','Lambda','Mu','Nu','Xi','Omicron','Pi','Rho','Sigma','Tau','Upsilon','Phi','Chi','Psi','Omega','alpha','beta','gamma','delta','varepsilon','zeta','eta','theta','iota','kappa','lambda','mu','nu','xi','omicron','pi','rho','sigma','tau','upsilon','varphi','chi','psi','omega','ell'))}
OPS={'→':r'\to','⇒':r'\Rightarrow','↦':r'\mapsto','∂':r'\partial','∈':r'\in','−':'-','√':r'\surd','∞':r'\infty','∧':r'\wedge','∫':r'\int','≈':r'\approx','≍':r'\asymp','≠':r'\ne','≥':r'\ge','≤':r'\le','≪':r'\ll','≫':r'\gg','⊕':r'\oplus','⊗':r'\otimes','⊥':r'\perp','⟨':r'\langle','⟩':r'\rangle','′':r'{}^{\prime}','·':r'\cdot','±':r'\pm','∏':r'\prod','∑':r'\sum','∆':r'\Delta','×':r'\times','†':r'\dagger','⌈':r'\lceil','⌉':r'\rceil','⌊':r'\lfloor','⌋':r'\rfloor','…':r'\ldots'}
EX={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','_':r'\textunderscore{}','^':r'\textasciicircum{}','%':r'\%','#':r'\#','&':r'\&','~':r'\textasciitilde{}','<':r'\textless{}','>':r'\textgreater{}','|':r'\textbar{}'}
SUP=dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿᵒᴬᵀʲ','0123456789+-()noATj'));SUB=dict(zip('₀₁₂₃₄₅₆₇₈₉₊₋ₕₙ','0123456789+-hn'))
OPS.update({'⊂':r'\subset','≅':r'\cong','∘':r'\circ','ℒ':r'\mathcal{L}'})
SUP['ᵗ']='t'
OPS['⋯']=r'\cdots'
OPS.update({'∤':r'\nmid','〈':r'\langle','〉':r'\rangle','≡':r'\equiv'})
MARKERS=set(GREEK)|set(OPS)|set(SUP)|set(SUB)|set('_^*=')|{chr(92)}

def diplomatic(s):
 # Render printed mathematical tokens, with NO silently guessed grouping for plain ^ or _.
 buf=[];i=0
 while i<len(s):
  c=s[i]
  if i+1<len(s) and s[i+1]=='̃':
   buf.append(r'\ensuremath{\tilde{'+c+'}}');i+=2;continue
  if c in SUP or c in SUB:
   tab=SUP if c in SUP else SUB;j=i+1
   while j<len(s)and s[j] in tab:j+=1
   buf.append(r'\ensuremath{{}'+('^'if tab is SUP else '_')+'{'+''.join(tab[v] for v in s[i:j])+'}}');i=j;continue
  if c in GREEK:buf.append(r'\ensuremath{'+chr(92)+GREEK[c]+'}')
  elif c in OPS:buf.append(r'\ensuremath{'+OPS[c]+'}')
  else:buf.append(EX.get(c,c))
  # Insert safe opportunities between *existing* printed symbols, as in governed renderer.
  if c in '=,;:+-/*_()[]{}→⇒≤≥∈⊗⊕' and i<len(s)-1:buf.append(r'\allowbreak{}')
  i+=1
 return ''.join(buf)

# Protect explicit TeX, code and live Markdown links; preserve prose/format control tokens.
protected=re.compile(r'(`+[^`\n]*`+|\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|(?<!\\)\$(?:\\.|[^$])*?(?<!\\)\$|\[[^\]\n]+\]\([^\n]*?\))',re.S)
def reserve(txt):
 chunks=protected.split(txt);tok={}
 def replace(x):
  raw=x.group();pre=post='';w=raw
  if w in ('#','##','###','####','-','*','|','---','**'):return raw
  while w and w[-1] in '.,:;!':post=w[-1]+post;w=w[:-1]
  while w.startswith('**'):pre+='**';w=w[2:]
  while w.endswith('**'):post='**'+post;w=w[:-2]
  # Pure Markdown emphasis is parsed normally; star sequences in equations are preserved.
  if (w.startswith('*') or w.endswith('*')) and len(w.strip('*'))>2 and re.fullmatch(r'[A-Za-z][A-Za-z-]*',w.strip('*')):return raw
  while w and w[-1] in '.,:;!':post=w[-1]+post;w=w[:-1]
  # Markdown tables may include separators; do not eat a row as one literal token.
  if ('|' in w and w.count('|')>=3 and not any(c in MARKERS-{'*','='} for c in w)):return raw
  plainpath=bool(re.fullmatch(r'[A-Za-z0-9_./-]+\.md',w))
  if not w or (not plainpath and not any(c in MARKERS for c in w)):return raw
  if w.startswith(('https://','http://')) or ('.md' in w and not plainpath):return raw
  key=f'BGSSTAGELITERAL{len(tok):06d}TOKEN';assert key not in txt
  tok[key]=w;return pre+key+post
 for k in range(0,len(chunks),2):chunks[k]=re.sub(r'[^\s]+',replace,chunks[k])
 return ''.join(chunks),tok

def unreserve(s,tok):return re.sub(r'BGSSTAGELITERAL\d{6}TOKEN',lambda x:tok[x[0]],s)

def render_code(s):
 # Diplomatic indented formula blocks: retain every character of the formula (including ASCII notation),
 # but print Unicode math glyphs with the same TeX font macros. Source bytes separately unchanged.
 ll=[]
 for l in s.splitlines():
  ll.append(r'\noindent '+diplomatic(l)+r'\par' if l else r'\smallskip')
 return '{\\leftskip=1em\\rightskip=0pt plus 2em\\small\\noindent\n'+'\n'.join(ll)+'\n}\\par\n'

records=[];parts=[r'''\begingroup\sloppy\setlength{\emergencystretch}{5em}
\newcommand{\NeumannStageDisplay}[2]{\par\begingroup\smallskip\noindent\makebox[\linewidth][c]{\sbox0{\(\displaystyle #1\)}\ifdim\wd0>.89\linewidth\resizebox{.89\linewidth}{!}{\usebox0}\else\usebox0\fi\hspace{.5em}#2}\par\smallskip\endgroup}
\section{Reviewed provisional frontier V: critical pressure freezing, all-returning Bloch fidelity and signed remainder structure}
\paragraph{Editorial status.} The seven full exact research sources are reproduced without omission. The literal fixed-physical-strength Bloch fidelity is a bare-referenced quantity, not the unreferenced canonical form factor; TRACE1513 is the stronger zero-twist prior. The critical pressure and thin graph results address a two-prescribed-flag symmetric sector and leave genuine coherent distinct-anchor cancellation open. The anti-root crossover is at a varying physical coupling only. The dimension-echo sensor concerns arbitrary odd dimension blocks, not necessarily the tower. All claims remain provisional until independent registry and complete manuscript integration gates pass on the same canonical tree. The finite Lean kernels are bounded constituents, not formalizations of the full analysis. The separate f405 typesetting erratum identifies the comma in equation (4) as multiplication; original source bytes are retained. Nothing here proves fixed-strength native J2, signed Half, or weak Sine2.
''']
for j,e in enumerate(m['entries']):
 b=(D/e['source']).read_bytes();assert h(b)==e['sha256'];txt=b.decode();raw=parse(b);rawmath=[p['c']for p in walk(raw)if p['t']=='Math'];rawcode=[p['c'][1]for p in walk(raw)if p['t']=='CodeBlock'];safe,tok=reserve(txt);tree=parse(safe.encode());safemath=[p['c']for p in walk(tree)if p['t']=='Math'];assert safemath==rawmath,(e['name'],len(safemath),len(rawmath))
 # Avoid accidental internal labels and ensure all historical indented formula text preserved.
 safecode=[];code_records=[];code_keys=set()
 for p in list(walk(tree)):
  if p['t']=='CodeBlock':
   code_keys.update(re.findall(r'BGSSTAGELITERAL\d{6}TOKEN',p['c'][1]));x=unreserve(p['c'][1],tok);safecode.append(x);p['t']='RawBlock';p['c']=['latex',render_code(x)];code_records.append(x)
 assert safecode==rawcode,(e['name'],len(safecode),len(rawcode),safecode[:1],rawcode[:1])
 tex=pandoc(json.dumps(tree,ensure_ascii=False).encode(),'json','latex','--wrap=none','--shift-heading-level-by=1').decode();replaced=0
 emitted=re.findall(r'\\(?:\[(.*?)\\\]|\((.*?)\\\))',tex,re.S)
 raw_normal=[re.sub(r'\s+','',v[1]) for v in rawmath]; emitted_normal=[re.sub(r'\s+','',a or b) for a,b in emitted];assert emitted_normal==raw_normal,(e['name'],len(emitted_normal),len(raw_normal))
 # Literal source tokens outside code blocks are now safe from Pandoc emphasis interpretation.
 for key,orig in tok.items():
  c=tex.count(key)
  if c==0:
   assert key in code_keys,(e['name'],key,orig)
   continue
  assert c==1,(e['name'],key,c);tex=tex.replace(key,r'\nolinkurl{'+orig+'}' if re.fullmatch(r'[A-Za-z0-9_./-]+\.md',orig) else diplomatic(orig));replaced+=1
 assert not re.search(r'BGSSTAGELITERAL\d+TOKEN',tex)
 # Render mathematical Unicode in any remaining prose, not in explicit Math AST (only existing Unicode text).
 def extra_piece(s):
  return re.sub(r'[\u0370-\u03ff→⇒↦∂∈−√∞∧∫≈≍≠≥≤≪≫⊕⊗⊥⊂≅∘ℒ⟨⟩′·±∏∑∆×†∤〈〉≡⌈⌉⌊⌋…⋯⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿᵒᴬᵀʲᵗ₀₁₂₃₄₅₆₇₈₉₊₋ₕₙ]+',lambda x:diplomatic(x[0]),s)
 tex=extra_piece(tex)
 tex=re.sub(r'([A-Za-z])̃',lambda x:r'\ensuremath{\tilde{'+x[1]+'}}',tex)
 def breakcode(q):
  x=q[1].replace(r'\_','_');return r'\nolinkurl{'+x+'}' if len(x)>32 and re.fullmatch(r'[A-Za-z0-9_./-]+',x)else q[0]
 tex=re.sub(r'\\texttt\{([^{}]*)\}',breakcode,tex)
 urlsplit=re.split(r'(\\(?:href|url|nolinkurl)\{[^{}]*\})',tex)
 for i in range(0,len(urlsplit),2):urlsplit[i]=re.sub(r'(?<![A-Za-z0-9\\])([0-9a-f]{40,64})(?![A-Za-z0-9])',r'\\nolinkurl{\1}',urlsplit[i])
 tex=''.join(urlsplit)
 tex=re.sub(r'\\label\{[^}]*\}','',tex)
 dcount=0
 def display(q):
  nonlocal_dummy=None; body=q[1].strip().replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}');tags=re.findall(r'\\tag\{([^}]+)\}',body);assert len(tags)<=1,tags;body=re.sub(r'\\tag\{([^}]+)\}','',body);body=re.sub(r'\n[ \t]*\n','\n',body)
  if r'\\' in body and r'\begin{' not in body:body=r'\begin{gathered}'+body+r'\end{gathered}'
  return '\n'+r'\NeumannStageDisplay{'+body+'}{'+('('+tags[0]+')'if tags else '')+'}\n'
 tex,dc=re.subn(r'\\\[(.*?)\\\]',display,tex,flags=re.S)
 # Pandoc can output table captions and `longtable` requiring existing monograph packages.
 sha=e['sha256'];remote='https://github.com/ChurilovMaksim/BGS/blob/'+e['commit']+'/'+e['remote_path'];scope=diplomatic(e['scope']);hdr='\n\\needspace{6\\baselineskip}\n% Full unchanged source SHA-256 '+sha+'\n'+r'\noindent\textbf{Provisional '+e['name']+r'.} \href{'+remote+r'}{Exact proof source at preserved checkpoint.}\par'+'\n'+r'\paragraph{Scope.} '+scope+'\n'+r'\noindent\textit{Source SHA-256: }\nolinkurl{'+sha+'}\\par\n';part=hdr+tex+'\n';(out/f'{j+1:02d}-{e["name"].lower()}.tex').write_text(part);parts.append(part)
 records.append({'name':e['name'],'source_sha256':sha,'git_blob':e['git_blob'],'math_asts':len(rawmath),'math_ast_sha256':h(json.dumps(rawmath,ensure_ascii=False,sort_keys=True)),'display_math':dc,'literal_tokens':len(tok),'literal_tokens_sha256':h(json.dumps(tok,ensure_ascii=False,sort_keys=True)),'formula_code_blocks':len(rawcode),'formula_code_sha256':h(json.dumps(rawcode,ensure_ascii=False)),'part_sha256':h(part)})
 print(e['name'],'math',len(rawmath),'display',dc,'literal',len(tok),'indented formulas',len(rawcode),flush=True)
parts.append('\\endgroup\n');full='\n'.join(parts);(out/'neumann_reviewed_frontier_provisional.tex').write_text(full);(D/'RENDER_RECEIPT.json').write_text(json.dumps({'pandoc':sp.check_output(['pandoc','--version'],text=True).splitlines()[0],'dialect':MATH_DIALECT,'source_manifest_sha256':h((D/'SOURCE_MANIFEST.json').read_bytes()),'chapter_sha256':h(full),'sources':records},indent=2,ensure_ascii=False)+'\n')
