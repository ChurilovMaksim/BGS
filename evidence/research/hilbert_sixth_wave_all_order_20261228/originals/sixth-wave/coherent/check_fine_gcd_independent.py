"""Independent exact finite counterexample search: fine-gcd encoding and pair determinants."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import itertools as I
import math
from fractions import Fraction
cases=connected=0
for n,s,cut in [(7,2,1),(8,3,2),(8,4,2),(8,5,3),(10,4,4),(12,4,5),(12,3,2)]:
    seen=set()
    for ms in I.product(range(1,n+1),repeat=s):
        adj=[[j for j in range(s) if j!=i and math.gcd(ms[i],ms[j])>cut] for i in range(s)]
        cases+=1
        if any(not a for a in adj):
            continue
        roots=[];edges=[];marked=set()
        for i in range(s):
            if i in marked:
                continue
            roots.append((i,ms[i]));queue=[i];marked.add(i)
            while queue:
                a=queue.pop(0)
                for b in sorted(adj[a]):
                    if b in marked:
                        continue
                    ratio=Fraction(ms[b],ms[a])
                    assert max(ratio.numerator,ratio.denominator)<=Fraction(n,cut)
                    edges.append((a,b,ratio));queue.append(b);marked.add(b)
        q=len(roots)
        assert 1<=q<=s//2 and len(edges)==s-q
        vals=dict(roots)
        for a,b,ratio in edges:
            vals[b]=ratio*vals[a]
        assert all(vals[j]==ms[j] for j in range(s))
        code=tuple(roots),tuple(edges)
        assert code not in seen;seen.add(code)
        connected+=1
print('PASS',cases,'clock tuples;',connected,'nonisolated injective spanning-forest encodings')
T=[2,6]
for j in range(2,81):
    T.append(6*T[-1]-T[-2])
check=0
for m in range(8,81):
    for a,b in I.product(range(-3,4),repeat=2):
        if not (a or b):
            continue
        zeros=[]
        for d in range(-(m//2),m//2+1):
            det=a*a+b*b+a*b*T[abs(d)]
            assert abs(det)<=18+9*T[m//2]
            assert 18+9*T[m//2]<T[m]-2
            if det==0:
                zeros.append(d);assert d==0 and a+b==0
            check+=1
        assert len(zeros)<=1
print('PASS',check,'shortest-lag bounded-monomial determinant and unique-zero-lag cases')
