#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys
W=Path(sys.argv[1]);p=W/'manuscript/unified_sections/fixed_map_frontier.tex';base=subprocess.check_output(['git','-C',str(W),'show','HEAD:manuscript/unified_sections/fixed_map_frontier.tex']).decode();whole=p.read_text();assert whole.startswith(base);s=whole[len(base):]
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
rep(r'''\[N^{-1/10}r^{4/5}D^{-1/5}\le N^{-1/10}r^{3/5}=o(1),\qquad
 (1+n)^2/D\le1,\qquad \sqrt{r/D}\le1,\qquad
 N^{-1/8}(1+n)^{1/4}r^{3/4}D^{-1/4}
 \le N^{-1/8}(1+n)^{1/4}r^{1/2}=o(1).\]''',r'''\[\begin{gathered}
N^{-1/10}r^{4/5}D^{-1/5}\le N^{-1/10}r^{3/5}=o(1),\\
(1+n)^2/D\le1,\qquad \sqrt{r/D}\le1,\\
N^{-1/8}(1+n)^{1/4}r^{3/4}D^{-1/4}
\le N^{-1/8}(1+n)^{1/4}r^{1/2}=o(1).
\end{gathered}\]''')
rep(r'''\[\mathbb E_k Z=\frac{M_{k+1}}{M_k}=(k+1)(1+O(\epsilon_N)),\qquad
 \mathbb E_k Z^2=\frac{M_{k+2}}{M_k}=(k+1)(k+2)(1+O(\epsilon_N)).           \tag{14}\]''',r'''\[\begin{gathered}
\mathbb E_k Z=\frac{M_{k+1}}{M_k}=(k+1)(1+O(\epsilon_N)),\\
\mathbb E_k Z^2=\frac{M_{k+2}}{M_k}=(k+1)(k+2)(1+O(\epsilon_N)).
\end{gathered}\tag{14}\]''')
old=r' &=N^{-k}\binom{M}{k}\prod_{a=1}^k(1-\varepsilon/a)^{-1}'+chr(92)+'\n';rep(old,old[:-1]+chr(92)+'\n')
s=s.replace('↓',r'\ensuremath{\downarrow}').replace('⌊',r'\ensuremath{\lfloor}').replace('⌋',r'\ensuremath{\rfloor}')
p.write_text(base+s)
