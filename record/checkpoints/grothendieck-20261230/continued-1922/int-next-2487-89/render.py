import json,re,hashlib,subprocess
from pathlib import Path
R=Path('repo');q=json.load(open('next_meta.json'));h=lambda b:hashlib.sha256(b).hexdigest();parts=[r'''% Exact fixed-positive microscopic retrospective weak law and audited moment companion; finite kernels only.
\begingroup\sloppy\setlength{\emergencystretch}{5em}
\newcommand{\GrothHeatedPoissonTransportDisplay}[2]{\par\begingroup\smallskip\noindent\makebox[\linewidth][c]{\sbox0{\(\displaystyle #1\)}\ifdim\wd0>.91\linewidth\resizebox{.91\linewidth}{!}{\usebox0}\else\usebox0\fi\hspace{.5em}#2}\par\smallskip\endgroup}
'''];rec=[]
def ast(b):return json.loads(subprocess.check_output(['pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars-auto_identifiers-superscript-subscript-raw_html','-t','json'],input=b))
def nodes(v,t):
 if isinstance(v,list):
  for x in v:yield from nodes(x,t)
 elif isinstance(v,dict):
  if v.get('t')==t:yield v
  for x in v.values():yield from nodes(x,t)
for i,j in enumerate(q['parts']):
 path='mathematics/fixed-map/'+j['proof'];s=(R/path).read_bytes();assert h(s)==q['assets']['BGS-TRACE-'+j['id']][path];src=s.decode();chars=[];offsets=[];incode=False;math_end=None;off=0
 italic_titles=['*'+x+'*' for x in j.get('italics',[])];italics=set();code_literal_indices=set();cursor=0
 for cb in nodes(ast(s),'CodeBlock'):
  for ln in cb['c'][1].split('\n'):
   if not ln:continue
   pat='    '+ln;loc=src.find(pat,cursor)
   while loc>=0 and loc>0 and src[loc-1]!='\n':loc=src.find(pat,loc+1)
   assert loc>=0,(j['id'],ln);code_literal_indices.update(range(loc,loc+len(pat)));cursor=loc+len(pat)
 for italic in italic_titles:
  assert src.count(italic)==1;pos=src.index(italic);italics.update([pos,pos+len(italic)-1])
 while off<len(src):
  c=src[off]
  if math_end:
   if src.startswith(math_end,off):chars.append(math_end);off+=len(math_end);math_end=None;continue
   chars.append(c);off+=1;continue
  if c=='`':incode=not incode;chars.append(c);off+=1;continue
  if not incode:
   if off in code_literal_indices:chars.append(c);off+=1;continue
   if j['id']=='2485' and (src.startswith('[x^p t^L]((',off) or src.startswith("[H(p,r),H(p,r')](U_N)",off)):
    chars.append('\\');offsets.append(off)
   op=next((x for x in ('\\[','\\(','$$','$') if src.startswith(x,off)),None)
   if op:math_end={'\\[':'\\]','\\(':'\\)','$':'$','$$':'$$'}[op];chars.append(op);off+=len(op);continue
   if src.startswith('**',off):chars.append('**');off+=2;continue
   if c in ('_','*') and off not in italics:chars.append('\\');offsets.append(off)
  chars.append(c);off+=1
 assert not incode and not math_end;protected=''.join(chars);restored=list(protected)
 for n,off in reversed(list(enumerate(offsets))):assert restored[off+n]=='\\';del restored[off+n]
 assert ''.join(restored).encode()==s;inp=protected.encode();tree=ast(inp);math=[x['c'] for x in nodes(tree,'Math')];before=[x['c'] for x in nodes(ast(s),'Math')];assert math==before
 assert not list(nodes(tree,'Superscript')) and not list(nodes(tree,'Subscript'));raw_math=[]
 # Render original indented equation lines as literal prose (not verbatim TeX commands).
 # The Pandoc CodeBlock source content must match exactly before converting layout.
 code_before=[x['c'][1] for x in nodes(ast(s),'CodeBlock')];code_now=[x['c'][1] for x in nodes(tree,'CodeBlock')];assert code_before==code_now
 def convert_code(v):
  if isinstance(v,list):
   for x in v:convert_code(x)
  elif isinstance(v,dict):
   if v.get('t')=='CodeBlock':
    body=v['c'][1];lines=[]
    for i,line in enumerate(body.split('\n')):
     if i:lines.append({'t':'LineBreak'})
     # leading indentation is layout only, exact text retained by source receipt
     lines.extend([{'t':'Str','c':w} if k%2==0 else {'t':'Space'} for k,w in enumerate(re.split(r'( +)',line.strip())) if w])
    v.clear();v.update(t='Para',c=lines)
   else:
    for x in v.values():convert_code(x)
 convert_code(tree)
 for x in nodes(tree,'RawInline'):
  typ,val=x['c'];assert typ=='tex' and re.fullmatch(r'\\[A-Za-z]+[0-9]*',val.strip()),(typ,val);raw_math.append(val);x['c']=['tex',r'\ensuremath{'+val.strip()+'}'+(' ' if val.endswith(' ') else '')]
 emphasis=[' '.join(t['c'] for t in x['c'] if t['t']=='Str') for x in nodes(tree,'Emph')];assert emphasis==[x[1:-1] for x in italic_titles],emphasis
 presentation=dict(source_sha256=h(s),presentation_sha256=h(inp),inserted_escape_original_unicode_offsets=offsets,disabled_markup_extensions=['superscript','subscript','raw_html'],intended_italic_text=emphasis,raw_inline_macro_wrapped=raw_math,literal_indented_equation_source_sha256=[h(x.encode()) for x in code_before],scope='Presentation only. Reversible literal notation escaping; original exact mathematical source unchanged, exact delimited TeX AST unchanged.')
 tex=subprocess.check_output(['pandoc','-f','json','-t','latex','--wrap=none','--shift-heading-level-by=1'],input=json.dumps(tree).encode()).decode();tex=re.sub(r'\\label\{[^}]*\}','',tex);tex=re.sub(r'(?<![A-Za-z0-9])([a-f0-9]{64})(?![a-zA-Z0-9])',lambda m:r'\nolinkurl{'+m[1]+'}',tex)
 tex,nwrap=re.subn(r'\\texttt\{([A-Za-z0-9._/\\-]+[.]md)\}',lambda m:r'\nolinkurl{'+m[1].replace(r'\_','_')+'}',tex)
 # Wrap literal source filenames in prose to avoid indivisible long line items.
 for f in ('native_full_positive_ratio_finite_hole_character_cancellation.md','native_high_clock_exact_two_particle_hole_heat_and_cross_covariance.md','native_rational_character_casimir_shell_microscopic_heat_scale.md','circular_dyson_actual_start.md','heat-transfer-global-check.py','NativeMicroscopicDysonDualFinite.lean'):
  old=f.replace('_',r'\_');tex=tex.replace(old,r'\nolinkurl{'+f+'}')
 glyph={'±':'pm','→':'to','∈':'in','−':'mathord{-}','≡':'equiv','·':'cdot','×':'times','∼':'sim','⊂':'subset','Δ':'Delta','Θ':'Theta','δ':'delta','ε':'varepsilon','↦':'mapsto','≠':'ne','∫':'int','Σ':'sum','α':'alpha','θ':'theta','π':'pi','∞':'infty','≤':'le','≥':'ge','√':'surd','↓':'downarrow','ε':'varepsilon','ℓ':'ell','∂':'partial','∏':'prod','χ':'chi','∥':'Vert','κ':'kappa','ξ':'xi','σ':'sigma','δ':'delta','≳':'gtrsim','μ':'mu','ν':'nu','β':'beta','λ':'lambda','γ':'gamma','φ':'varphi','Λ':'Lambda','∘':'circ','ρ':'rho','η':'eta','ψ':'psi','∇':'nabla','∧':'wedge','⇒':'Rightarrow','τ':'tau','Ξ':'Xi','Φ':'Phi','Π':'Pi','⟨':'langle','⟩':'rangle','〈':'langle','〉':'rangle','⊖':'ominus'};counts={c:tex.count(c) for c in glyph if c in tex};tex=tex.replace('f̂',r'\ensuremath{\hat f}')
 for c,v in glyph.items():tex=tex.replace(c,r'\ensuremath{'+chr(92)+v+'}')
 tex=tex.replace('²',r'\textsuperscript{2}').replace('₂',r'\textsubscript{2}').replace('₁',r'\textsubscript{1}').replace('₀',r'\textsubscript{0}').replace('⁰',r'\textsuperscript{0}').replace('¹',r'\textsuperscript{1}').replace('³',r'\textsuperscript{3}')
 layout_breaks=[]
 if j['id']=='2489':
  before=r'\ensuremath{\widehat} q';after=r'\ensuremath{\widehat q}';n=tex.count(before)
  if n:tex=tex.replace(before,after);layout_breaks.append(dict(old=before,new=after,count=n))
 if False:
  # Plain-text mathematical formula retained literally; allow a line break after
  # its plus operator instead of an over-wide unbreakable text token.
  before=r' +\ensuremath{\sum}\_\{a\textless b\}(\ensuremath{\sigma}\_a\ensuremath{\partial}\_\{w\_b\}\ensuremath{\mathord{-}}\ensuremath{\sigma}\_b\ensuremath{\partial}\_\{w\_a\})/(w\_a\ensuremath{\mathord{-}}w\_b).'
  after=before.replace(' +',r' +\allowbreak{} ',1)
  assert tex.count(before)==1
  tex=tex.replace(before,after);layout_breaks.append(dict(old=before,new=after))
 def display(m):
  s=m[1].strip().replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}');tag=re.findall(r'\\tag\{([^}]+)\}',s);assert len(tag)<=1;s=re.sub(r'\\tag\{([^}]+)\}','',s);s=re.sub(r'\n[ \t]*\n','\n',s)
  if r'\\' in s and r'\begin{' not in s:s=r'\begin{gathered}'+s+r'\end{gathered}'
  return '\n'+r'\GrothHeatedPoissonTransportDisplay{'+s+'}{'+('('+tag[0]+')' if tag else '')+'}\n'
 tex=re.sub(r'\\\[(.*?)\\\]',display,tex,flags=re.S);tex='\n'.join(x.rstrip() for x in tex.split('\n'));parts+=['% exact source '+h(s)+'\n'+(r'\noindent\textbf{BGS-TRACE-'+j['id']+'.} ' if i==0 or q['parts'][i-1]['id']!=j['id'] else r'\noindent\textbf{Exact audited companion proof.} ')+r'\BgsSource{'+path+r'}{Proof source.}\par'+'\n'+tex+'\n'];rec.append(dict(id=j['id'],path=path,source_sha256=h(s),render_sha256=h(tex.encode()),math_ast_sha256=h(json.dumps(math,ensure_ascii=False).encode()),math_ast_count=len(math),literal_unicode_glyph_counts=counts,filename_url_wrap_count=nwrap,layout_breaks=layout_breaks,presentation_escaping=presentation,**({'normalization':q['normalizations'][path]} if path in q['normalizations'] else {})))
parts+=[r'\endgroup'+'\n'];out='\n'.join(parts);(R/q['C']).write_text(out);z=R/'manuscript/BGS_unified.tex';s=z.read_text();ref=r'\input{'+q['C'][11:]+'}';old=r'\input{unified_sections/grothendieck_fixed_echo_heat_cmv_2481_2486.tex}';assert s.count(old)==1
if ref not in s:z.write_text(s.replace(old,old+'\n'+ref))
(R/q['E']/'canonical_render.json').write_text(json.dumps(dict(scope='Exact principal retrospective proof and independently audited moment companion rendered in full, with exact delimited mathematics and reversible raw notation escaping. Layout only.',chapter=q['C'],chapter_sha256=h(out.encode()),sources=rec),ensure_ascii=False,indent=2)+'\n');print(*[(r['id'],r['math_ast_count']) for r in rec],sep=';')
