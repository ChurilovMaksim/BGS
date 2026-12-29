import json,difflib,re
from pathlib import Path
root=Path('/workspace/shared/bgs-cycle54-integration')
p='record/manuscript_semantic_locators.json';old=(root/p).read_text();data=json.loads(old)
add=[
{'id':'BGS-CAYLEY-004','tex':'unified_sections/cayley_curve_uniform.tex','token':'label{thm:czu-cayley}','scope':'full uniform Cayley subgroup-curve bound, with stated Corvaja–Zannier input and energy estimate K^(8/3)+K^4/p'},
{'id':'BGS-RES-014','tex':'unified_sections/wiener_riesz.tex','token':'label{thm:full-riesz}','scope':'eventual two-variable resonance Riesz criterion and limiting lower tail edge under M_1(g)<infty'},
{'id':'BGS-RES-022','tex':'unified_sections/ch10_resonance_rigidity.tex','token':'label{pass1:ch10_resonance_rigidity-1}','scope':'fixed Pell matrix radius-eight nondegeneracy with arbitrary Fourier signs/phases, followed by finite certificate proof'},
{'id':'BGS-TRACE-359','tex':'unified_sections/november_fixed_map_continuation.tex','token':'359--360 in their seven-power scope','scope':'seven-power phase-rank scope summary only; quantitative selected count and complete proof remain in registered source'},
{'id':'BGS-TRACE-360','tex':'unified_sections/november_fixed_map_continuation.tex','token':'359--360 in their seven-power scope','scope':'seven-power simple-phase/splitting scope summary only; exact fraction and proof remain in registered source'}
]
ids={x['id'] for x in data['locators']}
for row in add:
 if row['id'] in ids:raise ValueError('already located')
 lines=[i for i,line in enumerate((root/'manuscript'/row['tex']).read_text().splitlines(),1) if row['token'] in re.split(r'(?<!\\\\)%',line,maxsplit=1)[0]]
 if len(lines)!=1:raise ValueError((row,lines))
 print(row['id'],row['tex'],lines[0],row['scope'])
data['locators']+=add
new=json.dumps(data,indent=2,ensure_ascii=False)+'\n'
# Preserve original formatting/bytes outside new appended rows.
if not old.endswith('\n  ]\n}\n'):raise ValueError('unexpected JSON ending')
block=json.dumps(add,indent=2,ensure_ascii=False).splitlines()[1:-1]
new=old[:-len('\n  ]\n}\n')]+',\n'+'\n'.join('  '+line for line in block)+'\n  ]\n}\n'
if json.loads(new)!=data:raise ValueError('patch semantic mismatch')
Path('five-missing-semantic-locators.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='a/'+p,tofile='b/'+p,n=3)))
