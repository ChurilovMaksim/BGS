"""Independent necessary-options classifier design; not full Lean proof."""
from itertools import combinations,product
from pathlib import Path
import re,ast,sys
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
candidate=Path(sys.argv[1]).read_text()
for m in range(5,13):
    all_classes=0;total_candidates=0;compatible_other=0;support_counts={}
    for a,b,c,d in combinations(range(m),4):
      support=(a,b,c,d);support_counts[support]=0
      for C,D in [((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]:
        all_classes+=1
        S=set(C+D);outside=set(range(m))-S;t={C[0]:C[1],C[1]:C[0],D[0]:D[1],D[1]:D[0]}
        def ok(A,head,partner):
            def rp(x):
                z=t[x];z=partner if z==head else z;z=(z-1)%m;return t.get(z,z)
            return any(rp(x)==(x-1)%m for x in A)
        def arcs(a,b):
            l,r=sorted((a,b));return any(l<x<r for x in outside) and any(x<l or r<x for x in outside)
        opts=[]
        for A in (C,D):
            o=[]
            if ok(A,None,None):o.append(None)
            for h in A:
                for b in range(m):
                    if b not in A and ok(A,h,b):o.append((h,b))
            opts.append(o)
        cand=[]
        for p,q in product(*opts):
            if p is None and q is None:
                compatible_other+=1
            elif p is None or q is None:
                h,b=(p or q)
                if b in outside and arcs(h,b):compatible_other+=1
            else:
                h,b=p;g,d=q
                if b==g and d==h:
                    if arcs(h,g):compatible_other+=1
                elif b in outside and d in outside and b!=d:
                    l,r=sorted((h,b));u,v=sorted((g,d))
                    if l<u<r<v or u<l<v<r:cand.append(tuple(sorted((h,b,g,d))))
        require(len(cand)==len(set(cand)),f'duplicate candidate {m,C,D}')
        total_candidates+=len(cand)
        support_counts[support]+=len(cand)
        for H in cand:
            require(len(set(H)&set(C))==len(set(H)&set(D))==1,'invalid input labels')
            p={H[0]:H[2],H[2]:H[0],H[1]:H[3],H[3]:H[1]}
            def rp(x):
                z=t.get(x,x);z=p.get(z,z);z=(z-1)%m;return t.get(z,z)
            HP=tuple(x for x in range(m) if rp(x)!=(x-1)%m)
            require(len(HP)==4 and len(set(HP)&set(C))<=1 and len(set(HP)&set(D))<=1,'invalid output labels')
            q={HP[0]:HP[2],HP[2]:HP[0],HP[1]:HP[3],HP[3]:HP[1]}
            require(all(rp(x)==(q.get(x,x)-1)%m for x in range(m)),'invalid conjugated crossing')
            require(H!=HP,'not directed')
            valid=False
            for x in range(m):
                a,b,c,d,e=[(x+j)%m for j in range(5)]
                if S!={a,b,c,d} or not ((a in C and c in C and b in D and d in D) or (a in D and c in D and b in C and d in C)):continue
                for z in range(m):
                    h1={a,b,e,z};h2={a,d,e,z}
                    if len(h1)==len(h2)==4 and ((set(H)==h1 and set(HP)==h2) or (set(H)==h2 and set(HP)==h1)):valid=True
            require(valid,'not local')
    require(compatible_other==0,'non-two-external option survives')
    require(total_candidates=={5:0,6:12,7:28,8:48,9:72,10:100,11:132,12:168}[m],'wrong candidate count')
    blocks=[]
    for hit in re.finditer(r'^private def pairBlock'+str(m)+r'_(\d+) : List \(List Nat\) := (.+)$',candidate,re.M):
        i=int(hit[1]);ss=[tuple(u) for u in ast.literal_eval(hit[2])]
        require(i==len(blocks),f'block order {m}:{i}')
        stats=re.search(r'^private theorem pairBlock'+str(m)+'_'+str(i)+r'_stats : fastBlock '+str(m)+r' pairBlock'+str(m)+'_'+str(i)+r' = ⟨(\d+),(\d+),true⟩ := by rw \[fastBlock_compact\]; decide \+kernel$',candidate,re.M)
        require(stats is not None,f'missing block theorem {m}:{i}')
        require((int(stats[1]),int(stats[2]))==(3*len(ss),sum(support_counts[u] for u in ss)),f'bad block result {m}:{i}')
        blocks.append(ss)
    require([u for block in blocks for u in block]==list(combinations(range(m),4)),f'block coverage {m}')
    print(f'm={m}: {len(blocks)} exact support blocks; {all_classes} classes, {total_candidates} distinct two-external candidate heads, every candidate is exact directed local match; no other compatible option')
