#!/usr/bin/env python3
"""Apply exact editorial/traceability clarifications to the reviewed sources and canonical TeX, preflight all paths first."""
from pathlib import Path
import argparse,hashlib,json
P=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);a=p.parse_args();R=a.repo
source={
'w6_saturation_extremal_information_barrier.md':[
('**Candidate BGS-TRACE-1883; explicitly nonnative comparison, not a counterexample to the fixed-map conjecture.**','**Nonnative extremal comparison, not a counterexample to the fixed-map conjecture.**'),
('Thus the weak harmonic and stronger growing-transport moment hypotheses fail by polynomial scales.','Thus the weak harmonic and stronger growing-transport moment hypotheses of TRACE-1868 fail by polynomial scales for this nonnative comparison.'),
('The rephased actual ground sum differs in \\(H^2,H^4\\) by bounded norm from the logarithm of its comparison determinant (uniform absolute proper repeats and exponentially summable transverse singleton difference), exactly as in the actual native primitive-log reduction.','The rephased primitive-ground sum differs by a uniformly bounded \\(H^2\\) and \\(H^4\\) norm from the negative normalized logarithm of its comparison determinant, as in TRACE-1868. The absolute proper-repeat trace mass at clock \\(m\\) is bounded by \\(C\\sum_{d\\mid m,\\ d\\le m/2}.415^{m-2d}=O(1)\\) from the primitive square mass. After division by \\(m\\), this is \\(O(1/m)\\in\\ell^2\\cap\\ell^{4/3}\\); Parseval and Hausdorff--Young give the respective radial Hardy norm bounds. The transverse singleton error is exponentially summable.')],
'actual_w6_large_counting_fields.md': [('Companion candidate to TRACE-1879; not part of the already reviewed SHA.','Large real counting fields extend the finite factorial product of TRACE-1879.')],
'actual_w6_saturation_front.md': [('**Candidate companion; not the pin or the fixed-field count law.**','**Counting-field saturation, not the pin or the fixed-field count law.**')],
'native_rank_budget_transport.md': [('**Proposed TRACE-1884.**','**Finite rank robustness and a conditional asymptotic transport criterion.**'),('Observe \\(m\\) adjacent disjoint intervals of the specified length \\(b\\), with full integer counts.','Observe \\(m\\) adjacent disjoint intervals of the specified length \\(b\\), with \\(mb\\le N\\) on the common circle, and retain their full integer counts.'),('that coarsest remaining grid','that finest grid among the remaining coarser clocks')],
'literal_N41_clark.md':[('Replay: python3 literal_N41_clark.py, standard library only.','Replay from the repository root: `python3 computations/verification/literal_N41_clark.py` (standard library only).')]
}
# Canonical TeX currently mirrors the substantive source. Keep proof/source logical statements consistent.
tex=[
('\\textbf{Candidate BGS-TRACE-1883; explicitly nonnative comparison, not a counterexample to the fixed-map conjecture.}','\\textbf{Nonnative extremal comparison, not a counterexample to the fixed-map conjecture.}'),
('Thus the weak harmonic and stronger growing-transport moment hypotheses fail by polynomial scales.','Thus the weak harmonic and stronger growing-transport moment hypotheses of TRACE-1868 fail by polynomial scales for this nonnative comparison.'),
('The rephased actual ground sum differs in \\(H^2,H^4\\) by bounded norm from the logarithm of its comparison determinant (uniform absolute proper repeats and exponentially summable transverse singleton difference), exactly as in the actual native primitive-log reduction.','The rephased primitive-ground sum differs by a uniformly bounded \\(H^2\\) and \\(H^4\\) norm from the negative normalized logarithm of its comparison determinant, as in TRACE-1868. The absolute proper-repeat trace mass at clock \\(m\\) is bounded by \\(C\\sum_{d\\mid m,\\ d\\le m/2}.415^{m-2d}=O(1)\\) from the primitive square mass. After division by \\(m\\), this is \\(O(1/m)\\in\\ell^2\\cap\\ell^{4/3}\\); Parseval and Hausdorff--Young give the respective radial Hardy norm bounds. The transverse singleton error is exponentially summable.'),
('Companion candidate to TRACE-1879; not part of the already reviewed SHA.','Large real counting fields extend the finite factorial product of TRACE-1879.'),
('\\textbf{Candidate companion; not the pin or the fixed-field count law.}','\\textbf{Counting-field saturation, not the pin or the fixed-field count law.}'),
('\\textbf{Proposed TRACE-1884.}','\\textbf{Finite rank robustness and a conditional asymptotic transport criterion.}'),
('Observe \\(m\\) adjacent disjoint intervals of the specified length \\(b\\), with full integer counts.','Observe \\(m\\) adjacent disjoint intervals of the specified length \\(b\\), with \\(mb\\le N\\) on the common circle, and retain their full integer counts.'),
('that coarsest remaining grid','that finest grid among the remaining coarser clocks')]
changes={}
for f,repl in source.items():
 path=R/'mathematics/fixed-map'/f;s=path.read_text()
 for old,new in repl:
  if s.count(old)!=1:raise RuntimeError('unexpected source anchor '+str(path)+' '+old[:80])
  s=s.replace(old,new)
 changes[path]=s
path=R/'manuscript/unified_sections/fixed_map_frontier.tex';s=path.read_text()
for old,new in tex:
 if s.count(old)!=1:raise RuntimeError('unexpected TeX anchor '+old[:80])
 s=s.replace(old,new)
changes[path]=s
for f,s in changes.items():f.write_text(s)
print(json.dumps({'changed_paths':[str(f.relative_to(R))for f in changes],'source_shas':{str(f.relative_to(R)):hashlib.sha256(s.encode()).hexdigest()for f,s in changes.items() if f.suffix=='.md'}},indent=2,sort_keys=True))
