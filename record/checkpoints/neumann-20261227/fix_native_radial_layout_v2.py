#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys
W=Path(sys.argv[1]);p=W/'manuscript/unified_sections/fixed_map_frontier.tex';base=subprocess.check_output(['git','-C',str(W),'show','HEAD:manuscript/unified_sections/fixed_map_frontier.tex']).decode();whole=p.read_text();assert whole.startswith(base);s=whole[len(base):]
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
rep(r'''\begin{verbatim}
P_{j+1}=(X-d_j)P_j-b_j^2P_{j-1},    P_0=1, P_{-1}=0,
partialP_{j+1}=(X-d_j)partialP_j-(partiald_j)P_j-b_j^2partialP_{j-1}-2b_j(partialb_j)P_{j-1}.
\end{verbatim}''',r'''\[\begin{aligned}
P_{j+1}&=(X-d_j)P_j-b_j^2P_{j-1},\quad P_0=1,\quad P_{-1}=0,\\
\partial P_{j+1}&=(X-d_j)\partial P_j-(\partial d_j)P_j\\
&\qquad-b_j^2\partial P_{j-1}-2b_j(\partial b_j)P_{j-1}.
\end{aligned}\]''')
rep(r'(z\ensuremath{-}D\ensuremath{-}E)\^{}\{-1\}E\_\{\hat i,i\}',r'\((z-D-E)^{-1}E_{\hat i,i}\)')
p.write_text(base+s)
