"""Build local-only TRACE1781 incremental integration on reviewed TRACE1780
worktree, no repository edits. Run resulting script without --apply first."""
from pathlib import Path
import ast,pprint,hashlib
D=Path(__file__).parent
p=D/'neumann_integrate_native_followup_1778_1781.py';s=p.read_text();tree=ast.parse(s);vals={}
for node in tree.body:
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in {'PRIMARY_SHAS','SPEC','COMPANIONS','VERIFIERS','AUDITS','LEAN'}:
  vals[node.targets[0].id]=ast.literal_eval(node.value)
vals['SPEC']=[x for x in vals['SPEC'] if x[0]=='1781']; vals['COMPANIONS']=[]
vals['VERIFIERS']=[x for x in vals['VERIFIERS'] if 'elementary' in x[0]];vals['AUDITS']=[x for x in vals['AUDITS'] if 'elementary' in x];vals['LEAN']=['ElementaryAbelianDeckCircuitFinite'];vals['PRIMARY_SHAS']={k:v for k,v in vals['PRIMARY_SHAS'].items() if 'elementary' in k.lower()}
a=s.index('PRIMARY_SHAS =');b=s.index('GUARD =',a);s=s[:a]+'\n'.join(k+' = '+pprint.pformat(vals[k],width=115,sort_dicts=False) for k in ('PRIMARY_SHAS','SPEC','COMPANIONS','VERIFIERS','AUDITS','LEAN'))+'\n\n'+s[b:]
s=s.replace('TRACE-1778--1781 after TRACE-1777','TRACE-1781 after TRACE-1780').replace('neumann_native_inverse_followup_20261227','neumann_elementary_abelian_deck_20261227')
s=s.replace('range(1770,1778)','range(1778,1781)').replace('Expected TRACE1770–1777 base absent','Expected TRACE1778–1780 base absent').replace("prior.endswith('registry_metadata_20261227_trace1777.json')","prior.endswith('registry_metadata_20261227_trace1780.json')").replace('Expected exact TRACE1777 frozen metadata base','Expected exact TRACE1780 metadata base')
s=s.replace("{'BGS-TRACE-1778','BGS-TRACE-1781'}","{'BGS-TRACE-1781'}")
s=s.replace('TRACE-1778--1781','TRACE-1781').replace('TRACE-1778–1781','TRACE-1781').replace('Independent actual native two-/single-moment inverse and finite symbolic prime budget','Independent elementary abelian deck relation circuit and physical quantum response inverse').replace('native two-/single-moment inverse and finite symbolic prime budget','elementary abelian deck relation circuit and physical quantum response inverse')
a=s.index(' snippets={');b=s.index('\n for p,snip in snippets.items():',a)
snippets={
 'RESEARCH.md':'**Elementary abelian deck circuit inverse:** TRACE-1781 gives exact ideal orbit fibre count and a sharp anchored linear criterion, with a true uniform physical-time complete quantum moment response inverse in a specified abstract sign mixture. Known invariant theory is credited; no new native deck or pinned limit inferred.',
 'mathematics/results.md':'[TRACE-1781](fixed-map/elementary-abelian-deck-circuit-inverse.md) gives exact binary relation orbit fibre count, sharp support-dependent ideal separation/anchored Lipschitz criterion, and dimension-uniform small fixed physical complete operator moment inversion conditional on the actual sign mixture. No literal BGS law.',
 'mathematics/open_questions.md':'**Abstract sign mixture versus native dynamics:** TRACE-1781 requires supplied complete one-step data, not inferred from Heisenberg conditional estimates. The actual native rank-two cover already has its stronger specific cubic/singleton witnesses; no additional native d>2 deck structure is asserted.',
 'formalization/README.md':'[ElementaryAbelianDeckCircuitFinite](Bgs/ElementaryAbelianDeckCircuitFinite.lean) checks exact finite relation/sign/orbit-type arithmetic controls in ranks 2–4; no full formalization of the general analytic proof.'}
s=s[:a]+' snippets='+pprint.pformat(snippets,width=115,sort_dicts=False)+s[b:]
# Direct existing source use only for the precise new general exact branch.
a=s.index(" scopes={'EXT-POPESCU-2023':");b=s.index('\n for k,description in scopes.items():',a)
s=s[:a]+" scopes={'EXT-POPESCU-2023':'Already pinned v2 Theorem 3.2 and Corollary 3.2: equality of complete finite algebraic-frequency adjoint moment families for a general elementary abelian finite signed input mixture at common nonzero algebraic dimensionless coupling implies entire analytic identity after collecting frequencies; ideal tensors follow by centered commutator injection. No numerical differentiation or quantitative transcendence. Reviews: audit-elementary-abelian-deck-circuit-inverse.md, audit-elementary-abelian-deck-circuit-inverse-gibbs.md.'}"+s[b:]
out=D/'neumann_integrate_native_1781_only.py';out.write_text(s);compile(s,str(out),'exec');print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
