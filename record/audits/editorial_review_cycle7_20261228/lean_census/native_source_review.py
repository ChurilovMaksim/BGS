"""Lexical review of native_decide token sites, not a transitive axiom proof."""
from pathlib import Path
import contextlib,gzip,io,json,re,runpy,sys
HERE=Path(__file__).parent
save=sys.argv[:]
try:
 sys.argv=[str(HERE/'census.py'),'--check']
 with contextlib.redirect_stdout(io.StringIO()):m=runpy.run_path(str(HERE/'census.py'))
finally:sys.argv=save
a=json.load(gzip.open(HERE/'axiom_receipt.json.gz'))
out=[]
for f in a['native_sources']:
 src=f['source']; raw=m['get'](src).decode(); lex=m['strip'](raw)
 declarations=m['names_source'](lex)
 named_by_line={d['line']:d for d in declarations if d['kind'] in ('theorem','lemma','def','opaque','instance','abbrev')}
 ex={i+1 for i,l in enumerate(lex.splitlines()) if re.match(r'^\s*(?:private\s+)?example\b',l)}
 positions=sorted(set(named_by_line)|ex)
 lines=lex.splitlines();rawlines=raw.splitlines()
 sites=[]
 for i,l in enumerate(lines,1):
  for match in re.finditer(r'\bnative_decide\b',l):
   prev=max((j for j in positions if j<=i),default=None)
   d=named_by_line.get(prev)
   cls='anonymous_example' if prev in ex else ('named_declaration' if d else 'unknown_nearest_context')
   sites.append(dict(line=i,raw=rawlines[i-1],nearest_lexical_kind=cls,nearest_lexical_name=d['name'] if d else None,nearest_lexical_start=prev,nearest_lexical_name_has_exact_native_print=bool(d and d['name'] in f['native_printed_names'])))
 if len(sites)!=f['lexical_native_tokens']:raise ValueError('token count mismatch')
 out.append({**f,'lexical_sites':sites})
import collections
counts=collections.Counter(x['nearest_lexical_kind'] for f in out if not f['native_printed_names'] for x in f['lexical_sites'])
print('Unprinted-module native token contexts (lexical nearest declaration):',dict(counts))
(HERE/'native_source_review.json').write_text(json.dumps(dict(scope='lexical preceding declaration context; not transitive proof dependence',unprinted_module_contexts=dict(counts),modules=out),ensure_ascii=False,indent=2)+'\n')
