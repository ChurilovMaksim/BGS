#!/usr/bin/env python3
"""Generated TeX only display layout corrections, raw proof/rows untouched."""
from pathlib import Path
import subprocess,sys,re
W=Path(sys.argv[1]);p=W/'manuscript/unified_sections/fixed_map_frontier.tex';base=subprocess.check_output(['git','-C',str(W),'show','HEAD:manuscript/unified_sections/fixed_map_frontier.tex']).decode();whole=p.read_text();assert whole.startswith(base);s=whole[len(base):]
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
rep(r'''\[\left\|\frac{d}{ds}\bigg|_{s=0} U(s)^m D_w U(s)^{-m}\right\|_{2,N}
 =\|[B_m,D_{w_m}]\|_{2,N}
 \ge \frac{b_m}{200N},
 \quad b_m=\begin{cases}
 1,&|m|=1,\\
 1+\lfloor(|m|-2)/T\rfloor,&|m|\ge2.
 \end{cases}
 \tag{6}\]''',r'''\[\begin{gathered}
\left\|\frac{d}{ds}\bigg|_{s=0} U(s)^m D_w U(s)^{-m}\right\|_{2,N}
 =\|[B_m,D_{w_m}]\|_{2,N}\ge \frac{b_m}{200N},\\
 b_m=\begin{cases}
 1,&|m|=1,\\
 1+\lfloor(|m|-2)/T\rfloor,&|m|\ge2.
 \end{cases}\end{gathered}\tag{6}\]''')
a=r'''X, X+15, X\ensuremath{-}15; X\ensuremath{{}^4}+15X\ensuremath{{}^3}+5X\ensuremath{{}^2}+14X+4, X\ensuremath{{}^4}\ensuremath{-}15X\ensuremath{{}^3}+5X\ensuremath{{}^2}\ensuremath{-}14X+4; X⁵+9X\ensuremath{{}^4}+14X\ensuremath{{}^3}\ensuremath{-}13X\ensuremath{{}^2}\ensuremath{-}4X+19, X⁵+16X\ensuremath{{}^4}\ensuremath{-}9X\ensuremath{{}^3}\ensuremath{-}11X\ensuremath{{}^2}\ensuremath{-}4X\ensuremath{-}5, X⁵\ensuremath{-}16X\ensuremath{{}^4}\ensuremath{-}9X\ensuremath{{}^3}+11X\ensuremath{{}^2}\ensuremath{-}4X+5, X⁵\ensuremath{-}9X\ensuremath{{}^4}+14X\ensuremath{{}^3}+13X\ensuremath{{}^2}\ensuremath{-}4X\ensuremath{-}19; X\ensuremath{{}^1}⁰\ensuremath{-}12X⁸\ensuremath{-}2X⁶\ensuremath{-}17X\ensuremath{{}^4}+14X\ensuremath{{}^2}\ensuremath{-}7.'''
b=r'''\[\begin{gathered}
X,\quad X+15,\quad X-15;\\
X^4+15X^3+5X^2+14X+4,\\
X^4-15X^3+5X^2-14X+4;\\
X^5+9X^4+14X^3-13X^2-4X+19,\\
X^5+16X^4-9X^3-11X^2-4X-5,\\
X^5-16X^4-9X^3+11X^2-4X+5,\\
X^5-9X^4+14X^3+13X^2-4X-19;\\
X^{10}-12X^8-2X^6-17X^4+14X^2-7.
\end{gathered}\]''';rep(a,b)
rep(r'adding E\_\{\hat i,\hat i\}',r'adding \(E_{\hat i,\hat i}\)')
# Other raw TeX math-mode-only commands in prose (full exact formula restored).
rep(r'(E\_O=\sum\_\{a\in O\}E\_a)',r'\(E_O=\sum_{a\in O}E_a\)')
rep(r'(int\_0\^{}\infty e\^{}\{-2s\}\min(s,1)ds=(1-e\^{}\{-2\})/4\textless1/4)',r'\(\int_0^\infty e^{-2s}\min(s,1)\,ds=(1-e^{-2})/4<1/4\)')
# Undo only the Markdown shield in literal code display, and replace unsupported
# font glyphs by exact ASCII equivalents in those displays (not math commands).
parts=re.split(r'(\\begin\{verbatim\}.*?\\end\{verbatim\})',s,flags=re.S)
mp={'Θ':'Theta','Π':'prod','Φ':'Phi','⁰':'^0','⁵':'^5','⁶':'^6','⁸':'^8','↑':'up','∂':'partial','∇':'nabla','∓':'-/+','⊢':'|-'}
math={'Θ':r'\ensuremath{\Theta}','Π':r'\ensuremath{\Pi}','Φ':r'\ensuremath{\Phi}','⁰':r'\ensuremath{{}^0}','⁵':r'\ensuremath{{}^5}','⁶':r'\ensuremath{{}^6}','⁸':r'\ensuremath{{}^8}','↑':r'\ensuremath{\uparrow}','∂':r'\ensuremath{\partial}','∇':r'\ensuremath{\nabla}','∓':r'\ensuremath{\mp}','⊢':r'\ensuremath{\vdash}'}
for i,t in enumerate(parts):
 if i%2:
  t=t.replace(r'\_','_').replace(r'\*','*')
  for x,y in mp.items():t=t.replace(x,y)
 else:
  for x,y in math.items():t=t.replace(x,y)
 parts[i]=t
s=''.join(parts)
p.write_text(base+s)
