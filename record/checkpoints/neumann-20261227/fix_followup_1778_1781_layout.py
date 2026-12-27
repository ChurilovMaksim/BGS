#!/usr/bin/env python3
"""Narrow reviewed generated TeX-only fixes. No source proof or claim edits."""
from pathlib import Path
import argparse,hashlib,difflib
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--diff',type=Path,required=True);a=p.parse_args()
f=a.root.resolve()/'manuscript/unified_sections/fixed_map_frontier.tex';s=f.read_text();i=s.index('\\label{bgs-1778-');prefix=s[:i];part=s[i:]
fixes=[
 (r"qM\_N\^{}\{\pm1\}",r"\(qM_N^{\pm1}\)"),
 (r"\textbar{}\sigma\textbar\ensuremath{\le}L\ensuremath{\le}N/2",r"\(|\sigma|\le L\le N/2\)"),
 (r"\ensuremath{\ge}8\textbar{}\tau\textbar",r"\(\ge8|\tau|\)"),
 (r"\texttt{native-symbolic-prime-orbit-frobenius.md}",r"\nolinkurl{native-symbolic-prime-orbit-frobenius.md}"),
 (r"im A\_C\textsuperscript{T=K}\ensuremath{\perp}",r"\(\operatorname{im}A_C^T=K^\perp\)"),
 (r"\ensuremath{\chi}\ensuremath{\in}C\B",r"\(\chi\in C\setminus B\)"),
 (r"\ensuremath{\chi}\ensuremath{\in}U\C",r"\(\chi\in U\setminus C\)"),
 (r"(T\_\{a\textsuperscript{y\}(z)\ensuremath{-}I)}\{\ensuremath{\otimes}j\}",r"\((T_{a^y}(z)-I)^{\otimes j}\)"),
 (r"I\_j(a)=\textbar H\textbar\ensuremath{{}^{-1}}\ensuremath{\sum}\_yF\_N(a\textsuperscript{y)}\{\ensuremath{\otimes}j\}",r"\(I_j(a)=|H|^{-1}\sum_y F_N(a^y)^{\otimes j}\)"),
 (r"(L\_N\textsuperscript{\ensuremath{\dagger})}\{\ensuremath{\otimes}j\}",r"\((L_N^\dagger)^{\otimes j}\)"),
 (r"Assume e\_\emph{\ensuremath{\le}1. Expand F\_N(a)\textsuperscript{\{\ensuremath{\otimes}j\}\ensuremath{-}a}\{\ensuremath{\otimes}j\} as 2\^{}j\ensuremath{-}1 tensor products with at least one E. Compare each product at a and b by telescoping j slots. Every term has an e\_} factor",r"Assume \(e_*\le1\). Expand \(F_N(a)^{\otimes j}-a^{\otimes j}\) as \(2^j-1\) tensor products with at least one E. Compare each product at a and b by telescoping j slots. Every term has an \(e_*\) factor"),
 (r"e\_\emph{\ensuremath{\le}1 and C\_inv B\_D e\_}\ensuremath{\le}1/2",r"\(e_*\le1\) and \(C_{\rm inv}B_D e_*\le1/2\)"),
]
old='''r(q)=(1-\\cos14\\pi q)(1+\\cos2\\pi q),\\quad
 a(q,p)=\\cos14\\pi q+r(q)/10+r(q)\\sin2\\pi q/100
                  +r(q)\\cos(2\\pi p-\\alpha)/100-1/10,
 \\quad e^{i\\alpha}=(-3+4i)/5 .'''
new='''\\begin{aligned}
 r(q)&=(1-\\cos14\\pi q)(1+\\cos2\\pi q),\\\\
 a(q,p)&=\\cos14\\pi q+r(q)/10+r(q)\\sin2\\pi q/100\\\\
 &\\qquad+r(q)\\cos(2\\pi p-\\alpha)/100-1/10,\\\\
 e^{i\\alpha}&=(-3+4i)/5 .
\\end{aligned}'''
fixes.append((old,new))
for old,new in fixes:
 assert part.count(old)>=1,(old,part.count(old))
 part=part.replace(old,new)
assert '\\textsuperscript' not in part
out=prefix+part
f.write_text(out)
a.diff.write_text(''.join(difflib.unified_diff(s.splitlines(keepends=True),out.splitlines(keepends=True),fromfile='before/fixed_map_frontier.tex',tofile='after/fixed_map_frontier.tex')))
print('Generated-only layout repairs',len(fixes),'old SHA256',hashlib.sha256(s.encode()).hexdigest(),'new',hashlib.sha256(out.encode()).hexdigest())
