"""Build optional combined 1778--1781 local integration script from exact reviewed
1778--1780 dry-tested script plus independently reviewed 1781. No repo edits."""
from pathlib import Path
import hashlib,pprint,ast
D=Path(__file__).parent
p=D/'neumann_integrate_native_followup_1778_1780.py';s=p.read_text();tree=ast.parse(s)
vals={}
for node in tree.body:
 if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in {'PRIMARY_SHAS','SPEC','COMPANIONS','VERIFIERS','AUDITS','LEAN'}:
  vals[node.targets[0].id]=ast.literal_eval(node.value)
proof='elementary-abelian-deck-circuit-inverse.md';auds=['audit-elementary-abelian-deck-circuit-inverse.md','audit-elementary-abelian-deck-circuit-inverse-gibbs.md'];source_note='elementary-abelian-deck-source-attribution.md';lean='ElementaryAbelianDeckCircuitFinite';v=[('elementary-abelian-deck-circuit-replay.py','verify_neumann_elementary_abelian_deck_circuit.py'),('audit-elementary-abelian-deck-circuit-replay.py','verify_neumann_elementary_abelian_deck_circuit_independent.py'),('audit-elementary-abelian-metric-replay.py','verify_neumann_elementary_abelian_metric.py')]
manifest=(D/'registry-native-followup-1781.md').read_text()
for f in [proof,*auds,source_note,lean+'.lean',*(x for x,_ in v)]:
 h=hashlib.sha256((D/f).read_bytes()).hexdigest()
 if f not in manifest or h not in manifest:raise RuntimeError('No matching reviewed input '+f)
 vals['PRIMARY_SHAS'][f]=h
vals['SPEC'].append(('1781',proof,proof,'Exact binary relation orbit fibres, anchored linear metric criterion and uniform physical quantum response inverse for elementary abelian deck signs',['522','1740','1770','1777'],
 'Real orthogonal sign blocks H=F2^d, active set C, K character relation kernel and K_{<=D} span of weight<=D relations: ideal moment fibre has 2^(dim K-dim K_{<=D}) deck orbits. Cubic full-support and universal sparse d+1 sharp separating degree already known. Anchored linear ideal inverse requires full relation generation and each inactive permitted character sum of <=D-1 active characters; explicit constants and necessary local quadratic inactive obstruction. If inactive character outside active span, actual analytic one-step moment families all even along that perturbation, so no anchored linear inverse, an explicit stabilizer obstruction. Given actual uniform signed input one-step law and common bare, exact algebraic comparison gives ideal identities via qualitative LW; metric small fixed physical tau gives uniform-N linear inverse under stated amplitude, character and perturbation gates (all wrapped Weyl words controlled). Abstract phase dimension q, fibre n=N^q, natural Heisenberg m~n: calibrated coefficient Duhamel gives sqrt O(N n^(3/2) eps), additive O(N n^2 eps), unfolded W1 O(N n eps). No generic invariant-degree novelty, no direct full-adjoint individual-atom recovery, no rank>d native cover assertion and no Heisenberg-to-pin transfer or pinned limit.',
 [y for _,y in v],[lean],auds+[source_note],['EXT-POPESCU-2023']))
vals['VERIFIERS'].extend(v);vals['AUDITS'].extend(auds+[source_note]);vals['LEAN'].append(lean)
a=s.index('PRIMARY_SHAS =');b=s.index('GUARD =',a)
s=s[:a]+'\n'.join(k+' = '+pprint.pformat(vals[k],width=115,sort_dicts=False) for k in ('PRIMARY_SHAS','SPEC','COMPANIONS','VERIFIERS','AUDITS','LEAN'))+'\n\n'+s[b:]
s=s.replace('1778--1780','1778--1781').replace('1778–1780','1778–1781').replace('trace1780','trace1781').replace("{'BGS-TRACE-1778'} if rid=='EXT-POPESCU-2023'","{'BGS-TRACE-1778','BGS-TRACE-1781'} if rid=='EXT-POPESCU-2023'").replace("populations={'EXT-POPESCU-2023':{'BGS-TRACE-1778'}}","populations={'EXT-POPESCU-2023':{'BGS-TRACE-1778','BGS-TRACE-1781'}}")
s=s.replace('Reviews: audit-native-two-moment-cubic-inverse.md, audit-native-single-moment-exact-inverse.md, audit-two-single-moment-gibbs.md.', 'General elementary abelian finite signed input mixtures similarly give exact analytic operator identities, with ideal tensor recovery by centered commutator injection; no new transcendence claim. Reviews: audit-native-two-moment-cubic-inverse.md, audit-native-single-moment-exact-inverse.md, audit-two-single-moment-gibbs.md, audit-elementary-abelian-deck-circuit-inverse.md, audit-elementary-abelian-deck-circuit-inverse-gibbs.md.')
s=s.replace('no pinned scalar limit follows.', 'General elementary abelian deck orbit fibres and physical response stability are also stated abstractly without new native dynamics. No pinned scalar limit follows.')
s=s.replace('and [TRACE-1780](fixed-map/native-single-moment-metric-inverse.md)',', [TRACE-1780](fixed-map/native-single-moment-metric-inverse.md), and [TRACE-1781](fixed-map/elementary-abelian-deck-circuit-inverse.md)')
s=s.replace('and numerical threshold gates, not full formalizations', 'and numerical threshold gates, plus [ElementaryAbelianDeckCircuitFinite](Bgs/ElementaryAbelianDeckCircuitFinite.lean) for exact finite relation circuits, not full formalizations')
# Preserve contextual bibliography as a separate source note; source links in
# proof are already full citations and no context source is a proof dependency.
needle=" for f in LEAN:addnew(Path('formalization/Bgs')/(f+'.lean'),(w/(f+'.lean')).read_text())"
assert needle in s
s=s.replace(needle,needle+'''\n addnew('literature/elementary_abelian_deck_sources_20261227.md',(w/'elementary-abelian-deck-source-attribution.md').read_text())
 # Contextual citations: all four bibliographic entries and both surfaces are
 # edited together. None is added as an external proof dependency.
 note=(w/'elementary-abelian-deck-source-attribution.md').read_text()
 bibadd=note.split('```bibtex\\n',1)[1].split('```',1)[0].strip()
 # Use published journal/PDF author order here; the proof's pinned arXiv
 # landing citation preserves its recorded order as a metadata variant.
 bibadd=bibadd.replace('Perry, Amelia and Niles-Weed, Jonathan','Niles-Weed, Jonathan and Perry, Amelia').replace('Author order follows arXiv v4 consulted','Journal author order; arXiv v4 landing metadata lists Perry first')
 p='literature/references.bib';original=Path(p).read_text()
 keys=('Domokos2017Separating','Domokos2023Monomials','BandeiraEtAl2023Orbits','CahillIversonMixon2024Bilipschitz')
 assert all('{'+k+',' not in original for k in keys)
 edit(p,original.rstrip()+'\\n\\n'+bibadd+'\\n')
 p='manuscript/unified_bibliography.tex';original=Path(p).read_text()
 assert all('\\\\bibitem{'+k+'}' not in original for k in keys)
 texadd=r"""
\\bibitem{Domokos2017Separating}
M.~Domokos, \\emph{Degree bound for separating invariants of abelian groups}, Proc. Amer. Math. Soc. 145 (2017), 3695--3708, doi:10.1090/proc/13534; arXiv:1602.06597v1.

\\bibitem{Domokos2023Monomials}
M.~Domokos, \\emph{Separating monomials for diagonalizable actions}, Bull. London Math. Soc. 55 (2023), 205--223, doi:10.1112/blms.12722; arXiv:2202.07002v3.

\\bibitem{BandeiraEtAl2023Orbits}
A.~S.~Bandeira, B.~Blum-Smith, J.~Kileel, J.~Niles-Weed, A.~Perry and A.~S.~Wein, \\emph{Estimation under group actions: recovering orbits from invariants}, Appl. Comput. Harmon. Anal. 66 (2023), 236--319, doi:10.1016/j.acha.2023.06.001; arXiv:1712.10163v4.

\\bibitem{CahillIversonMixon2024Bilipschitz}
J.~Cahill, J.~W.~Iverson and D.~G.~Mixon, \\emph{Towards a bilipschitz invariant theory}, Appl. Comput. Harmon. Anal. 72 (2024), 101669, doi:10.1016/j.acha.2024.101669; arXiv:2305.17241v3.
"""
 assert original.count(r'\\end{thebibliography}')==1
 edit(p,original.replace(r'\\end{thebibliography}',texadd+r'\\end{thebibliography}'))
 p='literature/bibliography.md';original=Path(p).read_text()
 add='\\n## Elementary abelian deck sign circuit inverse: prior context\\n\\nDomokos (2017), [arXiv:1602.06597v1](https://arxiv.org/abs/1602.06597v1), doi:10.1090/proc/13534, Thms 2.1, 3.10; Domokos (2023), [arXiv:2202.07002v3](https://arxiv.org/abs/2202.07002v3), doi:10.1112/blms.12722, Thm 1.3, Cor 9.2; Bandeira et al. (2023), [arXiv:1712.10163v4](https://arxiv.org/abs/1712.10163v4), doi:10.1016/j.acha.2023.06.001, Thm 4.1 and §4.3.3; Cahill, Iverson and Mixon (2024), [arXiv:2305.17241v3](https://arxiv.org/abs/2305.17241v3), doi:10.1016/j.acha.2024.101669, Thm 21. These prior results contextualize separating monomials, generic bispectrum/list recovery and the stabilizer obstruction, not load-bearing new imported proof identities. See [exact source qualification](elementary_abelian_deck_sources_20261227.md).\\n'
 edit(p,original.rstrip()+'\\n'+add)
''')
# Add Unicode render handling for all four manuscripts. This only touches
# display TeX, not proof Markdown original hash. Layout must be rechecked.
needle=" # Render code-display notation with readable ASCII, not raw TeX control"
assert needle in s
s=s.replace(needle," mapping.update({'ξ':r'\\ensuremath{\\xi}','≫':r'\\ensuremath{\\gg}','…':r'\\ldots','⊥':r'\\ensuremath{\\perp}','↦':r'\\ensuremath{\\mapsto}','†':r'\\ensuremath{\\dagger}','⁴':r'\\ensuremath{{}^4}'})\n"+needle)
needle=" def convert_segment(seg):\n  if seg.startswith(r'\\begin{verbatim}'):\n"
assert needle in s
s=s.replace(needle," ascii_symbols.update({'ξ':'xi','≫':'>>','…':'...','⊥':'perp','↦':'|->','†':'dagger','⁴':'^4','⁻':'^-','§':'Sec. ','–':'--'})\n def convert_segment(seg):\n  if seg.startswith(r'\\begin{verbatim}'):\n   seg=seg.replace('Ĥ','Hhat').replace('⁻¹','^-1')\n")
s=s.replace("  seg=seg.replace('ū',r'\\ensuremath{\\bar u}')","  seg=seg.replace('ū',r'\\ensuremath{\\bar u}').replace('Ĥ',r'\\ensuremath{\\widehat H}').replace('⁻¹',r'\\ensuremath{{}^{-1}}').replace('⁻',r'\\ensuremath{{}^{-}}')")
out=D/'neumann_integrate_native_followup_1778_1781.py';out.write_text(s);compile(s,str(out),'exec');print(out.name,hashlib.sha256(out.read_bytes()).hexdigest())
