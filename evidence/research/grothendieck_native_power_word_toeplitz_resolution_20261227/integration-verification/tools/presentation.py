#!/usr/bin/env python3
"""Two audited projection-only font scopes; every byte of the enclosed equation is preserved."""
import re
def repair(tex,key):
    prefixes={'1856':r'Z^*D^s Z=(1-\tau_N)\gamma_{\ell,s}B^s',
              '1856-companion-hard-monitor-true-defect-registers':r'\big\|D\,\mathcal U_{<p}-\mathcal U\mathcal S_B\big\|'}
    if key not in prefixes:return tex
    matches=[m for m in re.finditer(r'\\\[(.*?)\\\]',tex,re.S) if m.group(1).lstrip().startswith(prefixes[key])]
    assert len(matches)==1,key
    m,=matches
    prefix = r'\begingroup\small\let\qquad\quad ' if key=='1856' else r'\begingroup\small '
    return tex[:m.start()]+prefix+m.group()+r'\endgroup{}'+tex[m.end():]
