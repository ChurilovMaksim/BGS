"""Conservative co-reading schedule, not a proof-dependency registry. No external dependencies."""
from collections import defaultdict
from graphlib import TopologicalSorter
from pathlib import Path
import json
Q=json.loads(Path('1241/admission-queue-80plus/QUEUE.json').read_text())['records']; graph={r['key']:set(r['proposed_after']+r['named_other_sources']) for r in Q}
# R is the transitive closure of provisional directed inputs. Mutual reachability is precisely a component.
R={k:{k,*v} for k,v in graph.items()}; changed=True
while changed:
 changed=False
 for k in sorted(R):
  v=set().union(*(R[x] for x in R[k]));
  if v!=R[k]: R[k]=v;changed=True
sets={tuple(sorted(s for s in R[k] if k in R[s])) for k in R};ids={s:'G%02d'%i for i,s in enumerate(sorted(sets),1)};isl={k:gid for s,gid in ids.items() for k in s};node={gid:{isl[v] for k in members for v in graph[k] if isl[v]!=gid} for members,gid in ids.items()};sort=TopologicalSorter(node);sort.prepare();layers=[]
while sort.is_active():
 picks=sorted(sort.get_ready());layers.append(picks);sort.done(*picks)
pos={k:i for i,row in enumerate(layers) for k in row};
if any(pos[isl[d]]>=pos[isl[k]] for k,edges in graph.items() for d in edges if isl[k]!=isl[d]):raise RuntimeError('unscheduled forward reference');
report={'scope':'Conservative co-reading schedule from union of Hilbert editorial edges and explicit same-wave references as indexed. A reference can be illustrative or a reverse citation from a review. No logical dependency claim. Verify every scientific dependency before promotion. Bundles are not indivisible PRs.','input_edges_unique':sum(map(len,graph.values())),'bundles':{gid:sorted(s) for s,gid in sorted(ids.items(),key=lambda x:x[1])},'conditional_order_layers':layers,'for_each_actual_pr':'Retain own exact base and independent gates; no conclusion about semantic novelty from fresh paths.'};print(json.dumps(report,indent=2,sort_keys=True));
