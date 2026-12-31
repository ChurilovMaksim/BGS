#!/usr/bin/env python3
"""Stage a candidate on exact foreign #719 head; reserved prior rows 2630–33.
Not a released integration, not eligible to merge until fresh actual base and all checks.
"""
from pathlib import Path
import hashlib,json,re,shutil,subprocess
R=Path('/workspace/shared/hilbert0101/integrate')
S=R.parent
E='evidence/research/hilbert_rate_distortion_erasure_2634_2639_20270101'
P='mathematics/fixed-map/'
T='manuscript/unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(src,dest):
 q=R/dest;q.parent.mkdir(parents=True,exist_ok=True)
 if q.exists():raise RuntimeError('existing asset '+dest)
 shutil.copyfile(S/src,q);return dest
def out(dest,txt):
 q=R/dest;q.parent.mkdir(parents=True,exist_ok=True)
 if q.exists():raise RuntimeError('existing asset '+dest)
 q.write_text(txt,encoding='utf-8');return dest
def edit(dest,old,new):
 p=R/dest;s=p.read_text()
 if s.count(old)!=1:raise RuntimeError('nonunique anchor '+dest)
 p.write_text(s.replace(old,new),encoding='utf-8')
def proof(src):return put(src,P+Path(src).name)
def evidence(src):return put(src,E+'/'+src)
def lean(src):return put(src,'formalization/Bgs/'+Path(src).name)
def verify(src,new_name):
 p='computations/verification/'+new_name
 s=(S/src).read_text()
 # Preserve original exactly; canonical maintained guard checked at entry.
 evidence(src)
 guard="if not __debug__:\n    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')\n"
 import ast
 tree=ast.parse(s)
 # author source may already have the exact early guard; otherwise insert after docstring and future imports
 body=tree.body; j=0
 if isinstance(body[0],ast.Expr) and isinstance(body[0].value,ast.Constant) and isinstance(body[0].value.value,str):j=body[0].end_lineno
 for node in body:
  if isinstance(node,ast.ImportFrom) and node.module=='__future__':j=node.end_lineno
 if guard not in s:
  lines=s.splitlines(keepends=True);s=''.join(lines[:j])+guard+''.join(lines[j:])
 return out(p,s)
# Four independent result families plus two transport/kinetic refinements.
a=proof('root/general_cue_transport_small_balls_and_code_entropy.md')
b=proof('audit/cue_rate_distortion_constructive_converse.md')
c=proof('fundamental/replica_transport_excludes_fixed_age_fisher_saturation.md')
d=proof('spectral/schmidt_cap.md')
e=proof('spectral/all_base_design.md')
f=proof('spectral/sharpness.md')
g=proof('signed/native_canonical_half_signed_microscopic_box_and_pinned_clock.md')
h=proof('fundamental/whole_bin_replica_free_backward_moment_transport.md')
i=proof('fundamental/neumann_janossy_specific_fisher_universality.md')
lc=lean('root/CueTransportSmallBallFinite.lean')
lf=lean('fundamental/ReplicaJanossyTransportFinite.lean')
ls=lean('spectral/SchmidtFrameCapFinite.lean')
lh=lean('signed/CanonicalHalfSignedBoxFinite.lean')
v1=verify('root/verify_cue_transport_small_balls.py','verify_hilbert_cue_transport_small_balls.py')
v2=verify('fundamental/verify_replica_janossy_transport.py','verify_hilbert_replica_janossy_transport.py')
v3=verify('spectral/verify_schmidt_cap.py','verify_hilbert_schmidt_cap.py')
v4=verify('root/independent_signed_box_audit.py','verify_hilbert_signed_box.py')
re1=[evidence(x) for x in ['root/cue_transport_replay.json','root/lean.log','audit/independent_cue_transport_review.md','audit/independent_cue_transport_audit.py','audit/independent_cue_transport_replay.json','audit/independent_constructive_encoder_controls.py','audit/independent_constructive_encoder_replay.json']]
re2=[evidence(x) for x in ['fundamental/replica_janossy_lean.log','fundamental/replica_janossy_replay.json','signed/audits/independent_replica_fisher.md','signed/audits/independent_replica_fisher.json','signed/audits/independent_replica_fisher.py']]
re3=[evidence(x) for x in ['spectral/schmidt_cap_finite.json','audit/independent_schmidt_cap_review.md','audit/independent_schmidt_cap_audit.py','audit/independent_schmidt_cap_replay.json']]
re4=[evidence(x) for x in ['signed/lean_replay.txt','root/independent_signed_box_review.md','root/independent_signed_box_replay.json']]
re5=[evidence(x) for x in ['signed/audits/independent_janossy_backward.md','signed/audits/independent_janossy_backward.py','signed/audits/independent_janossy_backward.json']]
packet=[
(2634,'Orbital CUE transport small balls and two-sided fixed-code and Shannon rate-distortion',[a,b],[v1],[lc],re1,'audit/independent_cue_transport_review.md',['EXT-LYONS-2014-DPP-NA','EXT-MECKES-MECKES-2013-UNITARY-CONCENTRATION','EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG'],[],'General density-one CUE orbital W1 small balls and sharp-order exp(-Theta(D²)) coding and mutual-information rate; specific entropy obstruction at fixed microscopic transport budgets. No weak Sine2 obstruction.'),
(2635,'Replica transport rules out full fixed-age microscopic Fisher saturation from deterministic spectra',[c],[v2],[lf],re2,'signed/audits/independent_replica_fisher.md',['EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG','EXT-LEVY-MAIDA-2011-NORMALIZED-UNITARY-BROWNIAN'],[2621,2634],'Finite true Dyson law from arbitrary deterministic source, common rotation and low-information mixtures cannot have vanishing global Fisher per particle at fixed microscopic age. Native weak universality not excluded.'),
(2636,'One-leg erasure cap and arbitrary near-horizontal frame covariance rank bound',[d,e,f],[v3],[ls],re3,'audit/independent_schmidt_cap_review.md',[],[2623,2625],'General actual one-copy design and average frame Ward yield r <= (9+o(1))N²/d_eff without matrix units, lambda_max or multiplicity assumptions; all-base design companion and sharp model. Observed native d_eff>N remains open.'),
(2637,'Literal canonical signed Half Tauberian box and common pinned-clock obstruction',[g],[v4],[lh],re4,'root/independent_signed_box_review.md',[],[1972,1974],'Actual nonnegative full subgroup pedestal makes literal kinked Half failure force signed order-N discrepancy in a logN/N polar rectangle at +1 and extensive true +1 quasimodes. Neither discrepancy absence nor Half or full J2 is established.'),
(2638,'Whole-bin labelled backward moment transport with loss 2p-1',[h],[v2],[lf],re2+re5,'signed/audits/independent_janossy_backward.md',['EXT-CEPA-LEPINGLE-2001-CIRCULAR-STRONG'],[2490],'General actual finite circular Dyson backward high-count tail transfer, disjoint label provenance, heated (2p-1) UI implies raw p UI. No heated moment bound inferred.'),
(2639,'Stationary Janossy Neumann kinetic minimum characterizes Sine2 and one marginal heat criterion',[i],[v2],[lf],re2+re5,'signed/audits/independent_janossy_backward.md',[],[2490,2621,2635,2638],'General local box kinetic sharp density and equality characterization; a true marginal saturation estimate would imply weak native Sine2 plus heated cubic and raw quadratic UI, canonical 8/3 and signed -4/3. Native marginal estimate remains open.')
]
readme=out(E+'/README.md','# Exact source packet, 1 January 2027\n\nIndependent mathematical reviews and finite/Lean kernel receipts are bound below. A provisional local integration starts from #719 exact foreign head; 2630–2633 remain reserved for predecessor and must not be overwritten. No native full BGS result or automatic merge is claimed. No hosted CI or whole-monograph pass is asserted here.\n')
# Full proof text, rendered without treating raw plaintext underscores as Markdown emphasis.
greek={c:'\\ensuremath{\\'+n+'}' for c,n in zip('ΔΘΞΣΦΨΩβγδεηκλμνξπρστφψω','Delta Theta Xi Sigma Phi Psi Omega beta gamma delta epsilon eta kappa lambda mu nu xi pi rho sigma tau phi psi omega'.split())}
ops={'±':'pm','×':'times','·':'cdot','↑':'uparrow','→':'to','↓':'downarrow','↦':'mapsto','∂':'partial','∇':'nabla','∈':'in','∉':'notin','∏':'prod','∑':'sum','−':'mathord{-}','√':'surd','∞':'infty','∧':'wedge','∩':'cap','∪':'cup','∫':'int','∼':'sim','≈':'approx','≠':'ne','≤':'le','≥':'ge','≪':'ll','≫':'gg','≳':'gtrsim','⊂':'subset','⊕':'oplus','⊗':'otimes','⋯':'cdots','⌈':'lceil','⌉':'rceil','⌊':'lfloor','⌋':'rfloor','⟨':'langle','⟩':'rangle','ℓ':'ell','ℐ':'mathcal I','ℰ':'mathcal E'}
um=greek|{c:'\\ensuremath{\\'+n+'}' for c,n in ops.items()}
um.update({c:r'\textsuperscript{'+v+'}' for c,v in zip('¹²³⁰⁴⁸⁻ⁿᴸᴺᶜ','123048-nLNc')})
um.update({c:r'\ensuremath{_{'+v+'}}' for c,v in [('₀','0'),('₁','1'),('₂','2'),('₊','+'),('₋','-'),('ₓ','x'),('ⱼ','j')]})
um.update({'–':'--','…':r'\ldots{}','½':r'\ensuremath{1/2}','ᐟ':'/','̂':r'\textasciicircum{}','§':r'\S{}'})
esc={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','#':r'\#','$':r'\$','%':r'\%','&':r'\&','_':r'\_\allowbreak{}','^':r'\textasciicircum{}','~':r'\textasciitilde{}','|':r'\textbar{}','<':r'\textless{}','>':r'\textgreater{}','/':r'/\allowbreak{}'}
def txt(s):
 return ''.join(um.get(x,esc.get(x,x)) for x in s)
def mathtext(s):
 for k,v in um.items():
  if v.startswith(r'\ensuremath{'):s=s.replace(k,v[len(r'\ensuremath{'):-1])
 return s
def inline(s):
 # Preserve explicit inline math where paired; all other source symbols escaped literally.
 parts=re.split(r'(\$[^$\n]+\$)',s)
 return ''.join((r'\('+mathtext(x[1:-1])+r'\)') if x.startswith('$') and x.endswith('$') and len(x)>1 else txt(x.replace('**','').replace('`','')) for x in parts)
def render(path):
 result=[]; math=[]; inmath=False
 for line in (R/path).read_text().splitlines():
  if line.strip()=='$$':
   if not inmath:math=[];inmath=True
   else:
    result.extend([r'\[',mathtext('\n'.join(math)),r'\]']);inmath=False
   continue
  if inmath:math.append(line);continue
  if line.startswith('# '):result.append(r'\subsection{'+txt(line[2:])+'}')
  elif line.startswith('## '):result.append(r'\subsubsection{'+txt(line[3:])+'}')
  elif line.startswith('### '):result.append(r'\paragraph{'+txt(line[4:])+'}')
  elif not line.strip():result.append('')
  else:result.append(inline(line))
 if inmath:raise ValueError('unclosed math '+path)
 return '\n'.join(result)+'\n'
chapter=[r'\begingroup\sloppy\setlength{\emergencystretch}{5em}',r'\section{Orbital information rigidity, local kinetic universality, and native signed frame obstructions}']
entries=[];assetmap={}
allshared=set([readme,lc,lf,ls,lh,v1,v2,v3,v4])
for n,title,profs,ver,form,ev,review,ext,dep,bound in packet:
 cid='BGS-TRACE-'+str(n)
 source=out(P+f'registration_trace_{n}.md','# '+cid+': '+title+'\n\n'+bound+'\n\n## Exact proof sources\n\n'+'\n'.join('- ['+Path(p).name+']('+Path(p).name+'): SHA256 `'+sha(R/p)+'`.' for p in profs)+'\n\nIndependent review: ['+Path(review).name+'](../../'+E+'/'+review+').\n')
 assetmap[cid]={p:sha(R/p) for p in [source,*profs]}
 allshared.update([source,*profs,*ev])
 for p in profs:
  chapter.append(r'\noindent\textbf{'+cid+r'.} \BgsSource{'+p+r'}{Exact proof source.}\par'+'\n% source SHA256 '+sha(R/p)+'\n'+render(p))
 entries.append(dict(id=cid,title=title,state='proved',ledger_status='PROVED AT STATED SCOPE; FINITE KERNELS ONLY IN LEAN',source=source,dependencies=['BGS-TRACE-'+str(x) for x in dep],dependency_scope='Exact scoped analytic proofs and bounded replay kernels; no native full BGS conclusion imported.',external_dependencies=ext,evidence=[E+'/MANIFEST.json',readme,*ev],verifiers=ver,formalization=form,manuscript=[T],proof_dependencies=profs,boundary=bound,review=E+'/'+review,disposition='1 January 2027. '+bound+' Hosted exact checks and final predecessor reconciliation remain separate.',inventory={'methods':['analytic_proof','finite_control','independent_review','lean_formalization'],'spof':'unformalized_analytic_chain','other_weaknesses':['scoped_not_full_bgs','partial_lean_finite_steps_only'],'risk_reassessment':'SCOPED_REVIEW_20270101'},topic='fixed-map'))
chapter.append(r'\endgroup')
out(T,'\n\n'.join(chapter)+'\n')
allshared.add(T)
out(E+'/MANIFEST.json',json.dumps({'schema':'bgs-exact-source-scope-packet-v2','base_commit':'6aca669f87ae18768b347bf3029326de4ae4c1c5','base_tree':'615d7d55087574fed49b63ec2a6118daadfa94fa','assets':assetmap,'shared_assets':{p:sha(R/p) for p in sorted(allshared)},'normalizations':{},'boundary':'Provisional candidate, reserved predecessor claims, exact main reconciliation and complete CI required. Native Sine2/Half/J2 OPEN.'},ensure_ascii=False,indent=2)+'\n')
edit('manuscript/BGS_unified.tex',r'\input{unified_sections/grothendieck_native_kraus_parity_2626_2629.tex}',r'\input{unified_sections/grothendieck_native_kraus_parity_2626_2629.tex}'+'\n'+r'\input{unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex}')
with (R/'formalization/Bgs.lean').open('a') as p:
 p.write(''.join('\nimport Bgs.'+Path(x).stem for x in [lc,lf,ls,lh])+'\n')
edit('computations/maintenance/verify_workspace.py',"    'verify_groth_native_kraus_parity',","    'verify_groth_native_kraus_parity',\n"+''.join("    '"+Path(x).stem+"',\n" for x in [v1,v2,v3,v4]).rstrip())
edit('computations/verification/scientific_registry_audit.py','    groth_kraus_parity_2626_numbers = None','    groth_kraus_parity_2626_numbers = None\n    hilbert_rate_2634_numbers = None')
edit('computations/verification/scientific_registry_audit.py','        if i >= FRONTIER_START and (FRONTIER_TEX not in row["manuscript"] or i not in numbers):',"""        if 2634 <= i <= 2639:
            if hilbert_rate_2634_numbers is None:
                hilbert_rate_2634_numbers=winding_w6_anchors(ROOT,'manuscript/unified_sections/grothendieck_native_kraus_parity_2626_2629.tex','manuscript/unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex')
            if 'manuscript/unified_sections/hilbert_rate_distortion_erasure_2634_2639.tex' not in row['manuscript'] or i not in hilbert_rate_2634_numbers:
                fail(f'{cid}: Hilbert rate-distortion and frame chapter lacks its own inline anchor')
            continue
        if i >= FRONTIER_START and (FRONTIER_TEX not in row["manuscript"] or i not in numbers):""")
spec={'base_commit':'6aca669f87ae18768b347bf3029326de4ae4c1c5','base_tree':'615d7d55087574fed49b63ec2a6118daadfa94fa','date':'2027-01-01','title':'Orbital rate-distortion, local fermion kinetic rigidity and true signed frame tests','reserved_ids':['BGS-TRACE-'+str(n) for n in range(2630,2634)],'entries':entries}
(S/'root/registry_packet.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2)+'\n')
print('Stage prepared, not published:',len(entries),len(allshared),'bound assets')
