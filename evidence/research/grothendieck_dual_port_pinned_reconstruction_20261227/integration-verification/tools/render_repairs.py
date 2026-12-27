#!/usr/bin/env python3
"""Exact render-only repairs observed in preflight. Never alter original proof Markdown."""
def repair(tex,key):
    if key=='1827':
        a=r'**exact eigenphase count on the \(d\)-dimensional complementary port**'
        b=r'\textbf{exact eigenphase count on the \(d\)-dimensional complementary port}'
        assert tex.count(a)==1;tex=tex.replace(a,b)
    if key=='1829':
        assert tex.count('Erdős')==2
        tex=tex.replace('Erdős',r'Erd\H{o}s')
    if key=='1831':
        a=r'\(P(t)=\cos(2\pi at)F_{L_0}(t)F_{L_1}(t)^sF_N(t)\).'
        b=r'\[P(t)=\cos(2\pi at)F_{L_0}(t)F_{L_1}(t)^sF_N(t).\]'
        assert tex.count(a)==1;tex=tex.replace(a,b)
    return tex
