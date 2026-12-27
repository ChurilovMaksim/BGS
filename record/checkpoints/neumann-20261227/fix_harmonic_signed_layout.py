#!/usr/bin/env python3
"""Generated TeX only display layout corrections, no proof/row/evidence edit."""
from pathlib import Path
import subprocess,sys
W=Path(sys.argv[1]);p=W/'manuscript/unified_sections/fixed_map_frontier.tex';base=subprocess.check_output(['git','-C',str(W),'show','HEAD:manuscript/unified_sections/fixed_map_frontier.tex']).decode();whole=p.read_text();assert whole.startswith(base);s=whole[len(base):]
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
rep(r'''\[b_{00}=(4+39212v)^{-1/2},\quad b_{01}=(4+39188v)^{-1/2},\quad
 b_{10}=(4-48612v)^{-1/2},\quad b_{11}=(4-49788v)^{-1/2}.\]''',r'''\[\begin{gathered}
b_{00}=(4+39212v)^{-1/2},\quad b_{01}=(4+39188v)^{-1/2},\\
b_{10}=(4-48612v)^{-1/2},\quad b_{11}=(4-49788v)^{-1/2}.
\end{gathered}\]''')
rep(r'''\[A=b_{00}-b_{01}<0,\quad B=b_{10}+b_{11}>0,\quad
 C=b_{00}+b_{01}>0,\quad D=b_{10}-b_{11}<0,\quad
 R_N=\Re(E\overline{h_NF})=\Re(e^{2i\tau N}\overline h_N).\]''',r'''\[\begin{gathered}
A=b_{00}-b_{01}<0,\quad B=b_{10}+b_{11}>0,\\
C=b_{00}+b_{01}>0,\quad D=b_{10}-b_{11}<0,\\
R_N=\Re(E\overline{h_NF})=\Re(e^{2i\tau N}\overline h_N).
\end{gathered}\]''')
rep(r'''\[0\le K_{a,N}(x)\le C_A\frac{a}{a^2+d^2},\qquad
 |K_{a,N}'(x)|\le C_A\frac{a d}{(a^2+d^2)^2},\qquad
 \int d_N(t,0)K_{a,N}(t)dt\le C_A a\log(1+N/a).                \tag{14}\]''',r'''\[\begin{gathered}
0\le K_{a,N}(x)\le C_A\frac{a}{a^2+d^2},\qquad
|K_{a,N}'(x)|\le C_A\frac{a d}{(a^2+d^2)^2},\\
\int d_N(t,0)K_{a,N}(t)dt\le C_A a\log(1+N/a).
\end{gathered}\tag{14}\]''')
rep(r'''\[Y'(t)=[-s\bar G+\mathcal E(t)]Y(t),\quad
 \begin{split}
 \mathcal E(t)={}&s\int_0^1(e^{usF}F'e^{-usF}-F')du\\
              &-s(e^{sF}G(t)e^{-sF}-G(t)),\
 \|\mathcal E(t)\|\le{}& Cs^2 d^3 M_N(L).
 \end{split}\tag{11}\]''',r'''\[\begin{gathered}
Y'(t)=[-s\bar G+\mathcal E(t)]Y(t),\\
\begin{aligned}
\mathcal E(t)={}&s\int_0^1(e^{usF}F'e^{-usF}-F')du\\
 &-s(e^{sF}G(t)e^{-sF}-G(t)),\\
\|\mathcal E(t)\|\le{}& Cs^2 d^3 M_N(L).
\end{aligned}\end{gathered}\tag{11}\]''')
s=s.replace('⇒',r'\ensuremath{\Rightarrow}')
p.write_text(base+s)
