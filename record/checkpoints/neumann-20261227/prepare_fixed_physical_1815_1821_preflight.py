#!/usr/bin/env python3
import json,importlib.util,sys
from pathlib import Path
w=Path(__file__).resolve().parent;p=json.loads((w/(sys.argv[1] if len(sys.argv)>1 else 'fixed-physical-1815-1821-unfrozen-inputs.json')).read_text())
def load(name):
 s=importlib.util.spec_from_file_location(name,w/(name+'.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
r=load('neumann_integrate_fixed_physical_1815_1821');old=load('neumann_integrate_native_followup_1778_1781_a359_base');wrap=str(w/'pandoc_harmonic_literal_wrapper.sh');parts=[];out=w/'1821-preflight';out.mkdir(exist_ok=True)
for x in p['claims']:
 f=x['proof'];key=x['id'];raw=old.header((w/x.get('source_file',f)).read_text(),key);s=r.render_latex(old,raw,key,wrap);(out/f'{key}.tex').write_text(s);parts.append(s)
 for i,q in enumerate(x['companions']):
  raw=old.header((w/q['file']).read_text(),key,q['scope']);s=r.render_latex(old,raw,key+'-companion-'+Path(q['dest']).stem,wrap);(out/f'{key}-companion{i+1}.tex').write_text(s);parts.append(s)
head=(w/'1814-preflight/prefight.tex').read_text().split('\\begin{document}',1)[0]+'\\begin{document}\n';(out/'preflight.tex').write_text(head+'\n'.join(parts)+'\n\\end{document}\n')
print('Rendered',len(parts),'proofs standalone')
