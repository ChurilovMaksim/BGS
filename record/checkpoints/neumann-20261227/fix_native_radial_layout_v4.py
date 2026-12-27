#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys,re
W=Path(sys.argv[1]);p=W/'manuscript/unified_sections/fixed_map_frontier.tex';base=subprocess.check_output(['git','-C',str(W),'show','HEAD:manuscript/unified_sections/fixed_map_frontier.tex']).decode();whole=p.read_text();assert whole.startswith(base);s=whole[len(base):]
def rep(a,b,n=1):
 global s
 assert s.count(a)==n,(a[:120],s.count(a));s=s.replace(a,b)
rep(r'covariance \ensuremath{\sum}\_v from (2)',r'covariance \(\Sigma_v\) from (2)')
rep(r'\ensuremath{\gamma}\_{sum_v}',r'gamma_{Sigma_v}') if r'\ensuremath{\gamma}\_{sum_v}' in s else rep(r'\ensuremath{\gamma}_{sum_v}',r'gamma_{Sigma_v}')
rep(r'\ensuremath{\gamma}\_\ensuremath{\sum} the centered normal density with covariance \ensuremath{\sum}',r'\(\gamma_\Sigma\) the centered normal density with covariance \(\Sigma\)')
rep('e^{-xi^Tsum_vxi/2}','e^{-xi^T Sigma_v xi/2}')
rep(r'Since \ensuremath{\sum}\_v=I/2+O(\textbar x\textbar\ensuremath{{}^2}/N)',r'Since \(\Sigma_v=I/2+O(|x|^2/N)\)')
# Render escaped literal commands added by Unicode normalization as ASCII inside
# verbatim code blocks (not TeX math controls). Actual source symbols preserved.
chunks=re.split(r'(\\begin\{verbatim\}.*?\\end\{verbatim\})',s,flags=re.S)
for i in range(1,len(chunks),2):
 for a,b in [(r'\ensuremath{\gamma}','gamma'),(r'\ensuremath{\int}','int'),(r'\ensuremath{\Rightarrow}','=>')]:chunks[i]=chunks[i].replace(a,b)
s=''.join(chunks);p.write_text(base+s)
