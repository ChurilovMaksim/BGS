"""Escaped source view, exact proof text remains separately maintained.
Reused unchanged renderer from prior reviewed relay.
"""
import unicodedata
G=dict(zip('ΔΘΛΞΠΣΨαβγδεηθκλμξπρστφχψω','Delta Theta Lambda Xi Pi Sigma Psi alpha beta gamma delta epsilon eta theta kappa lambda mu xi pi rho sigma tau phi chi psi omega'.split()))
O={'±':'pm','×':'times','·':'cdot','↑':'uparrow','→':'to','↔':'leftrightarrow','↓':'downarrow','↦':'mapsto','⇒':'Rightarrow','⇔':'Leftrightarrow','∂':'partial','∇':'nabla','∈':'in','∉':'notin','∏':'prod','∑':'sum','−':'mathord{-}','√':'surd','∞':'infty','∧':'wedge','∩':'cap','∪':'cup','∫':'int','∼':'sim','≈':'approx','≍':'asymp','≠':'ne','≤':'le','≥':'ge','≪':'ll','≫':'gg','≼':'preceq','≽':'succeq','≳':'gtrsim','≲':'lesssim','⊂':'subset','⊆':'subseteq','⊕':'oplus','⊗':'otimes','⋯':'cdots','⌈':'lceil','⌉':'rceil','⌊':'lfloor','⌋':'rfloor','⟨':'langle','⟩':'rangle','ℓ':'ell','ℐ':'mathcal I','ℰ':'mathcal E','‖':'Vert','µ':'mu','′':'prime','…':'ldots','∅':'emptyset','⊥':'perp','∀':'forall','∃':'exists','∘':'circ','⊙':'odot','⊞':'boxplus','≡':'equiv','∴':'therefore','∓':'mp','∝':'propto','©':'copyright'}
G.update({'Γ':'Gamma','ζ':'zeta','ν':'nu'})
O.update({'≅':'cong','∤':'nmid','𝒟':'mathcal D','″':'prime\\prime'})
# Exact new-source math glyphs; no maintained proof text changes.
O.update({'⊢':'vdash','∖':'setminus','∆':'Delta','△':'triangle'})
special={'\\':r'\textbackslash{}', '&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_\allowbreak{}','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','|':r'\textbar{}','<':r'\textless{}','>':r'\textgreater{}','/':r'/\allowbreak{}','-':r'-\allowbreak{}'}
sup=dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿ','0123456789+-()n'));sub=dict(zip('₀₁₂₃₄₅₆₇₈₉₊₋₍₎','0123456789+-()'))
def tex(s):
 out=[];run=0
 for ch in s:
  if ch in G or ch in O:
   out.append(chr(92)+'ensuremath{'+chr(92)+(G.get(ch)or O[ch])+'}');run=0
  elif ch in sup:out.append(r'\textsuperscript{'+sup[ch]+'}');run=0
  elif ch in sub:out.append(r'\ensuremath{_{'+sub[ch]+'}}');run=0
  elif ch in special:out.append(special[ch]);run=0
  elif ch=='̂':out.append(r'\textasciicircum{}');run=0
  elif ch.isascii() or ch in 'éèêëáäàâåüöóíïçñÉóøß§–—“”‘’':out.append(ch);run=run+1 if ch.isalnum() else 0
  else:
   n=unicodedata.normalize('NFKD',ch).encode('ascii','ignore').decode()
   if n:out.append(''.join(special.get(c,c)for c in n))
   else:out.append(r'\texttt{[U+'+f'{ord(ch):04X}'+' ]}')
   run=0
  if run>=16:out.append(r'\allowbreak{}');run=0
 return ''.join(out)
def renderbody(s):
 lines=[];fenced=False
 for line in s.splitlines():
  if line.strip().startswith('~~~')or line.strip().startswith(chr(96)*3):fenced=not fenced;continue
  # Preserve literal math/code text; remove markdown emphasis delimiters but not substantive content.
  if not fenced and line.startswith('# '):lines.append(r'\subsection{'+tex(line[2:])+'}')
  elif not fenced and line.startswith('## '):lines.append(r'\subsubsection{'+tex(line[3:])+'}')
  elif not fenced and line.startswith('### '):lines.append(r'\paragraph{'+tex(line[4:])+'}')
  elif not line.strip():lines.append('')
  else:lines.append(tex(line))
 return '\n'.join(lines)
