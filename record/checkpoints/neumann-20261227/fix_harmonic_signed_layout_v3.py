#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys
W=Path(sys.argv[1]);p=W/'manuscript/unified_sections/fixed_map_frontier.tex';base=subprocess.check_output(['git','-C',str(W),'show','HEAD:manuscript/unified_sections/fixed_map_frontier.tex']).decode();whole=p.read_text();assert whole.startswith(base);s=whole[len(base):]
a=r'Thus E\_k{[}(Z/k\ensuremath{-}1)\^{}2{]}=O(1/k+\ensuremath{\varepsilon}\_N) uniformly in h,m. For the event I\_k=\{k(1\ensuremath{-}\ensuremath{\delta}/2)\ensuremath{\le}Z\ensuremath{\le}k(1+\ensuremath{\delta}/2)\}, Chebyshev implies';b=r'Thus \(\mathbb E_k[(Z/k-1)^2]=O(1/k+\varepsilon_N)\) uniformly in h,m. For the event \[I_k=\{k(1-\delta/2)\le Z\le k(1+\delta/2)\},\] Chebyshev implies';assert s.count(a)==1;s=s.replace(a,b);p.write_text(base+s)
