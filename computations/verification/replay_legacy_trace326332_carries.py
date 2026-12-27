if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import deque
from pathlib import Path
from fractions import Fraction as F
import json
root=Path(__file__).resolve().parents[2] / 'evidence/executions/20261101/lineNgas/N20/logs'
def enumerate_graph(B,m,sign):
    # coefficient a-mb+sign*c, sign ±1. Work by interval endpoints, independent
    # backward reach by algebraic inversion.
    def next_(a,b,forward):
        if forward:
            center=sign*(m*b-a)
            return [(b,c) for c in range(max(-B,center-60),min(B,center+60)+1)]
        center=m*a-sign*b
        return [(c,a) for c in range(max(-B,center-60),min(B,center+60)+1)]
    def bfs(f):
        S={(0,0)};q=deque(S)
        while q:
            a,b=q.popleft()
            for v in next_(a,b,f):
                if v not in S:S.add(v);q.append(v)
        return S
    Fw,Bw=bfs(1),bfs(0);S=Fw&Bw
    edges={p:[v for v in next_(*p,True) if v in S] for p in S}
    print('graph',m,sign,'fw,bw,closed',len(Fw),len(Bw),len(S),'maxcarry',max(max(map(abs,p)) for p in S),'edges',sum(map(len,edges.values())))
    return S,edges
S,E=enumerate_graph(15,6,1);assert len(S)==633 and max(max(map(abs,p)) for p in S)==14
c=json.load(open(root/'carry_graph_cert.json'));x={tuple(p):int(v) for p,v in zip(c['states'],c['x'])};assert set(x)==S and min(x.values())>0
assert all(sum(x[v] for v in E[p])>=20*x[p] for p in S)
print('CW exact min ratio',float(min(F(sum(x[v] for v in E[p]),x[p]) for p in S)))
S,E=enumerate_graph(51,2,-1);assert len(S)==6145 and max(max(map(abs,p)) for p in S)==51 and sum(map(len,E.values()))==307935
