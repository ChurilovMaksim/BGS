from itertools import combinations,product
def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def direct(m,triple):
    stats=[0,0,True]
    size=3 if triple else 4
    U=set(range(m))
    heads=list(combinations(range(m),4))
    for s in combinations(range(m),size):
        if triple:
            a,b,c=s;all_cls=[((a,b,c),),((a,c,b),)]
        else:
            a,b,c,d=s;all_cls=[((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))]
        for cls in all_cls:
            stats[0]+=1
            t=list(range(m));ti=list(range(m));label=list(range(m))
            for cl in cls:
                for i,x in enumerate(cl):
                    t[x]=cl[(i+1)%len(cl)]
                    ti[x]=cl[(i-1)%len(cl)]
                    label[x]=cl[0]
            support=set(s)
            for H in heads:
                if len({label[x] for x in H})!=4:continue
                a,b,c,d=H
                cr={a:c,c:a,b:d,d:b}
                rp=[t[(cr.get(ti[x],ti[x])-1)%m] for x in range(m)]
                HP=tuple(x for x in range(m) if rp[x]!=(x-1)%m)
                if len(HP)!=4 or len({label[x] for x in HP})!=4:continue
                a,b,c,d=HP
                cr={a:c,c:a,b:d,d:b}
                if any(rp[x]!=(cr.get(x,x)-1)%m for x in U):continue
                stats[1]+=1
                okay=False
                if not triple and H!=HP:
                    hs,hps=set(H),set(HP)
                    for x in U:
                        a,b,c,d,e=[(x+j)%m for j in range(5)]
                        if support!={a,b,c,d} or label[a]!=label[c] or label[b]!=label[d] or label[a]==label[b]:continue
                        for z in U:
                            h1={a,b,e,z};h2={a,d,e,z}
                            if len(h1)==len(h2)==4 and ((hs==h1 and hps==h2) or (hs==h2 and hps==h1)):okay=True
                stats[2]=stats[2] and okay
    return tuple(stats)
triples=[direct(m,True) for m in range(4,11)]
require(triples==[(8,0,True),(20,0,True),(40,0,True),(70,0,True),(112,0,True),(168,0,True),(240,0,True)],'triple counts')
pairs=[direct(m,False) for m in range(4,13)]
require(pairs[0]==(3,0,True) and sum(s[0] for s in pairs[1:])==3858 and sum(s[1] for s in pairs[1:])==560 and all(s[2] for s in pairs),'pair counts')
# Independent reduced triple necessary condition; checks the class-domain only.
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
            require(changed(None)>=2,'no head case')
            for head in S:
                for partner in outside:
                    one+=1
                    lo,hi=sorted((head,partner))
                    if not any(lo<x<hi for x in outside):continue
                    if not any(x<lo or x>hi for x in outside):continue
                    admissible+=1
                    require(changed((head,partner))>=2,'one head case')
require((nclasses,none,one,admissible)==(650,650,11064,7164),'reduced counts')
print('PASS direct independent permutation enumeration: triples m=4..10',triples)
print('PASS direct independent permutation enumeration: pairs m=4..12',pairs)
print('PASS reduced 650 oriented triple classes, 650 zero-head and 11064 candidate one-head cases (7164 admissible), duplicate class labels')
