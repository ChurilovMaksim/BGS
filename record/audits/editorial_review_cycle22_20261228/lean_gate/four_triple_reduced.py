"""Independent reduced finite certificate design. No Lean promotion."""
from itertools import combinations
nclasses=none=one=admissible=0
for m in range(5,11):
    for a,b,c in combinations(range(m),3):
        S={a,b,c}
        for cl in ((a,b,c),(a,c,b)):
            nclasses+=1
            t={x:cl[(i+1)%3] for i,x in enumerate(cl)}
            inv={v:k for k,v in t.items()}
            outside=set(range(m))-S
            def changed(replace):
                total=0
                for x in S:
                    z=inv[x]
                    v=replace[1] if replace is not None and z==replace[0] else z
                    rp=t.get((v-1)%m,(v-1)%m)
                    total+=rp!=(x-1)%m
                return total
            none+=1
            if changed(None)<2:raise RuntimeError((m,cl,None))
            for head in S:
                for partner in outside:
                    one+=1
                    lo,hi=sorted((head,partner))
                    if not any(lo<x<hi for x in outside):continue
                    if not any(x<lo or x>hi for x in outside):continue
                    admissible+=1
                    if changed((head,partner))<2:raise RuntimeError((m,cl,head,partner))
print(f'PASS {nclasses} oriented triple classes; {none} zero-head and {one} candidate one-head cases ({admissible} both-arc admissible); all admissible cases have >=2 actual class changes; diagnostic only')
