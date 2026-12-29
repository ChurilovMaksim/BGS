"""Read-only Pandoc 3.1.11.1 replay of all ten scoped proofs."""
from pathlib import Path
import hashlib,json,re,subprocess
if not __debug__:
 raise RuntimeError("Run with assertions enabled.")
E=Path(__file__).resolve().parent
R=E.parents[2]
J=json.loads((E/'MANIFEST.json').read_text())['assets']
F='manuscript/unified_sections/charge_blocks_entropy_2149_2153.tex'
base=b''

def h(x):return hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
suffix=r'''
% Complete W6 common-slab and charge, readout, entropy and decoding proofs after TRACE2148.
\begingroup\sloppy\setlength{\emergencystretch}{5em}
\newcommand{\GrothDisplay}[2]{\par\begingroup\smallskip\noindent\makebox[\linewidth][c]{\sbox0{\(\displaystyle #1\)}\ifdim\wd0>.90\linewidth\resizebox{.90\linewidth}{!}{\usebox0}\else\usebox0\fi\hspace{.5em}#2}\par\smallskip\endgroup}
'''
records=[]
args=['pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars-auto_identifiers','-t','json']
for k,g in J.items():
 for f in g['proofs']:
  s=(R/f['path']).read_bytes();assert h(s)==f['sha256']
  safe=re.sub(rb'\(\*+\)',lambda m:m[0].replace(b'*',br'\*'),s) # Prose-only labels (*)/(**) in these six exact inputs.
  safe=safe.replace(br'The (O(\log N))-edge',br'The $O(\log N)$-edge')
  # These seven frozen inputs occasionally use plain-text mathematics in prose.
  # Protect code spans and all already-delimited formulae before targeted repairs.
  quoted = re.compile(r'(`[^`\n]*`|\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|(?<!\\)\$(?:\\.|[^$])*?(?<!\\)\$)',re.S)
  chunks=quoted.split(safe.decode())
  controls={
   '2^{M_N}':r'2^{M_N}', 'O(e^{-c3m})':r'O(e^{-c_3m})', 'η,c3>0':r'\eta,c_3>0',
   'c_*>0':r'c_*>0', 'm_i≥AN':r'm_i\ge AN','m≥AN':r'm\ge AN','ηm':r'\eta m',
   '1−ε':r'1-\epsilon','v−2':r'v-2','−4/3':r'-4/3','i∈S':r'i\in S','j∈T':r'j\in T',
   'r≥3':r'r\ge3','ℓ²':r'\ell^2','≥2':r'\ge2','≥1':r'\ge1',
  }
  if k=="2153":
   corrections={'{r_i,ρ_i}': '\\{r_i,\\rho_i\\}', 'Σ_i r_i ρ_i=I/N': '\\sum_i r_i\\rho_i=I/N', 'ρ_i≥0': '\\rho_i\\ge0', 'Tr ρ_i=1': '\\operatorname{Tr}\\rho_i=1', 'r_i>0': 'r_i>0', 'E_i=Nr_iρ_i': 'E_i=Nr_i\\rho_i', 'd≥1': 'd\\ge1', 'L,L′': "L,L'", 'X_i^L=W_L E_i W_L*': 'X_i^L=W_L E_i W_L^*', 'μ=Σ_a γ_a': '\\mu=\\sum_a\\gamma_a', '0<δ<1': '0<\\delta<1', 'N=41^n': 'N=41^n', '10^-80': '10^{-80}', 'η=0': '\\eta=0', 'Nr_iρ_i≤I': 'Nr_i\\rho_i\\le I', 'Nr_i≤1': 'Nr_i\\le1', 'c′ t(log N)^(-P)': "c't(\\log N)^{-P}", 'exp(-c′ t(log N)^(-P))': "\\exp(-c't(\\log N)^{-P})", 's_j=Tr(F_j)/D0': 's_j=\\operatorname{Tr}(F_j)/D_0', 'σ_j=F_j/Tr(F_j)': '\\sigma_j=F_j/\\operatorname{Tr}(F_j)', 'Σ_j s_j σ_j=I/D0': '\\sum_j s_j\\sigma_j=I/D_0', 'I/D0': 'I/D_0', 'Tr(σ_j X_i^L)': '\\operatorname{Tr}(\\sigma_j X_i^L)', 'X=X_{i(j,L)}^L': 'X=X_{i(j,L)}^L', 'p=Tr(σ_j X)': 'p=\\operatorname{Tr}(\\sigma_j X)', 'X′,p′': "X',p'", 'G=E_{j,L}p': 'G=\\mathbb E_{j,L}p', 'Y_j=E_L X': 'Y_j=\\mathbb E_L X', 'G²≤E_j Tr(σ_j Y_j²)': 'G^2\\le\\mathbb E_j\\operatorname{Tr}(\\sigma_j Y_j^2)', 'X,X′': "X,X'", '√X√σ': '\\sqrt X\\sqrt\\sigma', '√X′√σ': "\\sqrt{X'}\\sqrt\\sigma", '√X√X′': "\\sqrt X\\sqrt{X'}", 'Y_j²': 'Y_j^2', 'G²≤(E_{j,L,L′} p ||√X√X′||²)^(1/2) G^(1/2)': "G^2\\le(\\mathbb E_{j,L,L'}p\\|\\sqrt X\\sqrt{X'}\\|^2)^{1/2}G^{1/2}", 'Σ_{j in group} s_j p': '\\sum_{j\\,\\mathrm{in\\ group}} s_jp', '≤Tr(X_i^L)/D0=r_i': '\\le\\operatorname{Tr}(X_i^L)/D_0=r_i', '∏_a A_a': '\\prod_a A_a', 'τ_x': '\\tau_x', '{M_x}': '\\{M_x\\}', 'Σ_x p_x Tr(M_x τ_x)≤d max_x p_x': '\\sum_xp_x\\operatorname{Tr}(M_x\\tau_x)\\le d\\max_xp_x', 'τ_x≤I': '\\tau_x\\le I', 'Σ_x Tr M_x=d': '\\sum_x\\operatorname{Tr}M_x=d', 'x≥0': 'x\\ge0', '(1+x)^(t-D)': '(1+x)^{t-D}', '∏_a(1+x·1_{a correct})': '\\prod_a(1+x\\mathbf{1}_{a\\text{ correct}})', 'E(1+x)^(t-D)≤d ∏_a[1+x(1−γ_a)]': '\\mathbb E(1+x)^{t-D}\\le d\\prod_a[1+x(1-\\gamma_a)]', 'E exp(−sD)≤d ∏_a[1−γ_a(1−exp(−s))]≤d exp(−μ(1−exp(−s)))': '\\mathbb E\\exp(-sD)\\le d\\prod_a[1-\\gamma_a(1-\\exp(-s))]\\le d\\exp(-\\mu(1-\\exp(-s)))', 's=−log(1−δ)': 's=-\\log(1-\\delta)', 'δ+(1−δ)log(1−δ)≥δ²/2': '\\delta+(1-\\delta)\\log(1-\\delta)\\ge\\delta^2/2', 'μ=0': '\\mu=0', '{X_i^L}': '\\{X_i^L\\}', '{r_z,ρ_z^{L′}}': "\\{r_z,\\rho_z^{L'}\\}", 'm_i=max_z Tr(X_i^L X_z^{L′})/Tr X_i^L': "m_i=\\max_z\\operatorname{Tr}(X_i^L X_z^{L'})/\\operatorname{Tr}X_i^L", 'v_i=max_z ||√X_i^L√X_z^{L′}||²≤min(1,Nr_i m_i)': "v_i=\\max_z\\|\\sqrt{X_i^L}\\sqrt{X_z^{L'}}\\|^2\\le\\min(1,Nr_i m_i)", 'max_{0≤m≤1}(min(1,wm)−m)=1−1/w': '\\max_{0\\le m\\le1}(\\min(1,wm)-m)=1-1/w', 'w≤1': 'w\\le1', 'Σ_i r_i (v_i−m_i)≤η': '\\sum_i r_i(v_i-m_i)\\le\\eta', 'E_{L′}Σ_i r_i m_i≤1−k_N+η': "\\mathbb E_{L'}\\sum_i r_i m_i\\le1-k_N+\\eta", '3η': '3\\eta', '2η': '2\\eta', 'max_l Pr(L=l)': '\\max_l\\Pr(L=l)', 'τ=10^-80': '\\tau=10^{-80}', '0<a≤m/N≤b': '0<a\\le m/N\\le b', 'V_ξ=T_ξ* V_{ξ,m} T_ξ': 'V_\\xi=T_\\xi^*V_{\\xi,m}T_\\xi', 'R=floor(BN^(1+10^-62))': 'R=\\lfloor BN^{1+10^{-62}}\\rfloor', 'e+η≥k_N−O(N^-D0)': 'e+\\eta\\ge k_N-O(N^{-D_0})', 'k_N=c(log N)^(-P)': 'k_N=c(\\log N)^{-P}', 'η=Σ_i(r_i−1/N)_+': '\\eta=\\sum_i(r_i-1/N)_+', 'T_{ij}(ξ)=|⟨v_j,V_ξ u_i⟩|²': 'T_{ij}(\\xi)=|\\langle v_j,V_\\xi u_i\\rangle|^2', 'k′_N=c′(log N)^(-P′)': "k'_N=c'(\\log N)^{-P'}", '≥k′_N/2': "\\ge k'_N/2", '(k_N−2η_a−O(N^-D0))_+/3': '(k_N-2\\eta_a-O(N^{-D_0}))_+/3', 'H(I|J,L)≥Σ_a (k_N−2η_a−O(N^-D0))_+/2': 'H(I\\mid J,L)\\ge\\sum_a(k_N-2\\eta_a-O(N^{-D_0}))_+/2', 'k≈log N': 'k\\approx\\log N', 'R≥2': 'R\\ge2', 'g=ceil(2log_λ R+10log_λ log(2N)+C0)': 'g=\\lceil2\\log_\\lambda R+10\\log_\\lambda\\log(2N)+C_0\\rceil', 'g*=ceil(2log_λ R+(2D0+10)log_λ(2N)+C0)': 'g_*=\\lceil2\\log_\\lambda R+(2D_0+10)\\log_\\lambda(2N)+C_0\\rceil', 'G=ceil(2log_λ R+(2D0+10)log_λ(2N)+C1)': 'G=\\lceil2\\log_\\lambda R+(2D_0+10)\\log_\\lambda(2N)+C_1\\rceil', 'm−G': 'm-G', 'log M=s log((2R+1)^2)': '\\log M=s\\log((2R+1)^2)', 'gH=2log R+O(log log N)': 'gH=2\\log R+O(\\log\\log N)', 'O_{D0}(log N)': 'O_{D_0}(\\log N)', 'O(N^-D0)': 'O(N^{-D_0})', 'Q^{t1} W_h': 'Q^{t_1}W_h', 'O(R²(1+g*)λ^-g*)': 'O(R^2(1+g_*)\\lambda^{-g_*})', 'O(τR λ^-t1)': 'O(\\tau R\\lambda^{-t_1})', 'g=1−Σ_{ij}T_{ij}²/N': 'g=1-\\sum_{ij}T_{ij}^2/N', '1−max x ≤1−Σx²≤2(1−max x)': '1-\\max x\\le1-\\sum x^2\\le2(1-\\max x)', '2||V−AW_h C||': '2\\|V-AW_hC\\|', 'Σx²≤max x': '\\sum x^2\\le\\max x', '2−(2/N)max_π Σ_i sqrt(T_{i,π(i)})': '2-(2/N)\\max_\\pi\\sum_i\\sqrt{T_{i,\\pi(i)}}', '2(1−sqrt x)≥1−x': '2(1-\\sqrt x)\\ge1-x', '0≤1−ΣT²/N≤1': '0\\le1-\\sum T^2/N\\le1', 'A_a≤1−(k_N−2η_a−O(N^-D0))_+': 'A_a\\le1-(k_N-2\\eta_a-O(N^{-D_0}))_+', 'tN^-D0': 'tN^{-D_0}', 'd=1': 'd=1', 'd>1': 'd>1', 'D0': 'D_0', 'F_j': 'F_j', 'E_i': 'E_i', 'r_i': 'r_i', 'ρ_i': '\\rho_i', 'k_N': 'k_N', 'L′': "L'", 'p_x': 'p_x', '≤I': '\\le I', '≤2': '\\le2', 'σ': '\\sigma'}
   corrections.update({'x^(1/3)':r'x^{1/3}','(2R+1)^2':r'(2R+1)^2','(u_i),(v_j)':r'(u_i),(v_j)'})
   detect=re.compile("|".join(re.escape(v) for v in sorted(corrections,key=len,reverse=True)))
   for pos in range(0,len(chunks),2):
    chunks[pos]=detect.sub(lambda m:"$"+corrections[m[0]]+"$",chunks[pos])
  else:
   corrections={}
  for pos in range(0,len(chunks),2):
   c=chunks[pos]
   for plain,formula in (controls.items() if not corrections else []): c=c.replace(plain,'$'+formula+'$')
   c=c.replace('reducing c5 and','reducing $c_5$ and')
   chunks[pos]=c
  safe=''.join(chunks).encode()
  tree=json.loads(subprocess.check_output(args,input=safe));math=[]
  def walk(p):
   if isinstance(p,list):
    for x in p:walk(x)
   elif isinstance(p,dict):
    if p.get('t')=='Math':math.append(p['c'])
    for v in p.values():walk(v)
  walk(tree);tex=subprocess.check_output(['pandoc','-f','json','-t','latex','--wrap=none','--shift-heading-level-by=1'],input=json.dumps(tree).encode()).decode()
  def breakcode(m):
   literal=m[1].replace(r'\_', '_');return r'\nolinkurl{'+literal+'}' if len(literal)>34 and re.fullmatch(r'[A-Za-z0-9_./-]+',literal) else m[0]
  tex=re.sub(r'\\texttt\{([^{}]*)\}',breakcode,tex)
  tex=tex.replace('Sine₂',r'Sine\ensuremath{_{2}}').replace('…',r'\ldots{}')
  tex=tex.replace('≤',r'\ensuremath{\le}').replace('²',r'\textsuperscript{2}')
  tex=tex.replace(r'h\^{}\{-1\}',r'\(h^{-1}\)')
  tex=re.sub(r'(?<![A-Za-z])([MwBcm])\\_([Npi*])(?![A-Za-z])',lambda m:r'\('+m[1]+'_'+m[2]+r'\)',tex)
  for short in ('f','D','J'):
   tex=re.sub(r'(?<![A-Za-z])'+short+r'\\_N(?![A-Za-z])',lambda _:r'\('+short+r'_N\)',tex)
  tex=re.sub(r'\\label\{[^}]*\}','',tex)
  def display(m):
   body=m[1].strip().replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
   tags=re.findall(r'\\tag\{([^}]+)\}',body)
   assert len(tags)<=1,tags
   body=re.sub(r'\\tag\{([^}]+)\}','',body)
   if r'\\' in body and not r'\begin{' in body:body=r'\begin{gathered}'+body+r'\end{gathered}'
   return '\n'+r'\GrothDisplay{'+body+'}{'+('('+tags[0]+')' if tags else '')+'}\n'
  tex=re.sub(r'\\\[(.*?)\\\]',display,tex,flags=re.S)
  tex='\n'.join(line.rstrip() for line in tex.split('\n'))
  suffix+='\n% '+f['sha256']+'\n'+r'\noindent\textbf{BGS-TRACE-'+k+r'.} \BgsSource{'+f['path']+r'}{Proof source.}\par'+'\n'+tex+'\n'
  records.append(dict(row=k,source=f['path'],source_sha256=h(s),pandoc_math_asts=len(math),pandoc_math_sha256=h(json.dumps(math,ensure_ascii=False)),render_sha256=h(tex)))
suffix+='\\endgroup\n'
expected={'base_sha256':h(base),'append_sha256':h(suffix),'render':records}
assert (R/F).read_bytes()==suffix.encode(), "Canonical full proof section bytes diverged."
assert json.loads((E/'canonical_render.json').read_text())==expected
assert len(records)==10 and len(set(v['row'] for v in records))==5
print('PASS: ten complete proof notes for five claims, '+str(sum(r['pandoc_math_asts'] for r in records))+' formula bodies; canonical source and receipt match.')
