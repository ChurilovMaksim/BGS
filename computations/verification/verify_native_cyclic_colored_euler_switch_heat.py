#!/usr/bin/env python3
"""Finite discrete identities only. Does not verify a Poisson limit, BGS, or W6."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise SystemExit("REFUSED: verifier requires assertions; do not use -O or -OO")
from itertools import product, permutations, combinations
from collections import Counter,defaultdict
from functools import lru_cache
from math import comb, sinh, factorial, exp
from fractions import Fraction
import random,json

def cycle(p):
    idx=0; seen=set()
    while idx not in seen:
        seen.add(idx);idx=p[idx]
    return len(seen)==len(p)

def swap_values(p,a,b):
    return tuple(b if i==a else a if i==b else i for i in p)

def heat_checks():
    checks=transitions=0
    for k in range(2,8):
        tabs=list(combinations(range(k),2)); B=len(tabs)
        law=Counter({tuple(range(1,k))+(0,):1})
        for depth in range(8):
            exact=k*sum(c for p,c in law.items() if cycle(p))
            theory=sum((B-k*d)**depth for d in range(k))
            assert exact==theory
            assert sum(law.values())==B**depth
            if depth%2:assert not exact
            nxt=Counter()
            for p,c in law.items():
                for a,b in tabs:nxt[swap_values(p,a,b)]+=c
            transitions+=len(tabs)*len(law);law=nxt;checks+=1
    return checks,transitions

def keys(w,k):
    m=len(w); H=m//k
    ed=tuple(tuple(sorted((w[t],w[(t+1)%m]) for t in range(h,m,H))) for h in range(H))
    od=tuple(tuple(sorted(w[h:m:H])) for h in range(H))
    return ed,od

def canon(a):
    return min(a[j:]+a[:j] for j in range(len(a)))

def hits_and_count(x,k):
    m=len(x);H=m//k;c=[]
    for u in range(H):
        e=[(a,b) for a,b in combinations(range(k),2) if x[u+a*H]==x[u+b*H]]
        if len(e)>1:return None
        if e:c.append((u,*e[0]))
    hit={x[0] for x in c}
    if 0 in hit or any((t+1)%H in hit for t in hit):return None
    ids=tuple(range(k))
    poly=Counter()
    for mask in range(1<<len(c)):
        p=ids
        for u,(_,a,b) in enumerate(c):
            if (mask>>u)&1:p=swap_values(p,a,b)
        p=tuple((u+1)%k for u in p)
        if cycle(p):poly[mask.bit_count()]+=k
    return poly

def trail_count(x,k):
    # Independent exhaustive enumeration of rooted Euler continuations:
    # choose next STATE; parallel occurrences are indistinguishable.
    m=len(x);H=m//k;T=[Counter((x[t],x[(t+1)%m]) for t in range(h,m,H)) for h in range(H)]
    states=[{i for i,j in e} for e in T]
    def walk(t,cur,root):
        if t==m:return int(cur==root)
        edges=T[t%H];ret=0
        for a,b in edges:
            if a!=cur or not edges[a,b]:continue
            edges[a,b]-=1
            ret+=walk(t+1,b,root)
            edges[a,b]+=1
        return ret
    return sum(walk(0,r,r) for r in states[0])

def brute_classes():
    Ncounts=good=0; overlaps=0
    for n,k,h in [(2,2,2),(2,2,3),(2,2,4),(2,2,5),(3,2,3),(3,2,4),(2,3,3),(3,3,2)]:
        m=k*h; words=list(product(range(n),repeat=m))
        ke=[keys(w,k) for w in words]
        ce=Counter(e for e,o in ke);crot=Counter(canon(e) for e in ce.elements());co=Counter(canon(o) for e,o in ke)
        assert sum(v*v for v in crot.values())<=sum(v*v for v in co.values())
        # Factor-of-h failure on sources with genuine colored periods.
        per=sum(v*v for v in ce.values());union=sum(v*v for v in crot.values())
        assert union<=h*per
        if union<h*per:overlaps+=1
        for w,(e,o) in zip(words,ke):
            p=hits_and_count(w,k)
            if p is not None:
                assert sum(p.values())==ce[e];good+=1
            Ncounts+=1
    # Pure parallel edge example: distinguished-edge circuit count overcounts targets.
    x=(0,)*6
    assert trail_count(x,2)==1 and hits_and_count(x,2) is None
    return Ncounts,good,overlaps

def artificial_assemblies():
    rng=random.Random(938113);tests=even2=0
    for k in range(2,7):
        for _ in range(45):
            H=2*rng.randint(2,6)+2
            # Quiet phases distinguish slots; collisions never adjacent.
            x=[k*t+r for r in range(k) for t in range(H)]
            for t in range(1,H-1,2):
                if rng.randrange(5):
                    a,b=rng.sample(range(k),2); x[b*H+t]=x[a*H+t]
            p=hits_and_count(x,k);assert p is not None
            assert trail_count(x,k)==sum(p.values()),(k,H)
            assert all(i%2==0 for i in p)
            tests+=1
            if 2 in p:even2+=1
    return tests,even2

def exact_signed_masks():
    # 2x2 unitary U=diag(1,i)*Hadamard/sqrt(2).
    # Common normalization 2^(-m/2) is removed; every stored sum is Gaussian integral.
    ret=[]
    for k,H in [(2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(4,2)]:
        m=k*H;Ed=defaultdict(complex);Oc=defaultdict(complex);Oc0=defaultdict(complex);edges=Counter();TOT=0j
        for w in product(range(2),repeat=m):
            phase=sum(w)+2*sum(w[i]*w[(i+1)%m] for i in range(m))
            a=(1j)**(phase%4);TOT+=a;e,o=keys(w,k)
            Ed[canon(e)]+=a;Oc[canon(o)]+=a;Oc0[o]+=a;edges[canon(e)]+=1
        ne=sum(n*n for n in edges.values())
        E=sum(round(z.real)**2+round(z.imag)**2 for z in Ed.values())
        O=sum(round(z.real)**2+round(z.imag)**2 for z in Oc.values())
        assert E==ne
        assert O<=4*(2**m)*H + H*ne # weak finite sanity, no asymptotic sign assumption
        assert round(abs(TOT)**2)<=4*2**m
        ret.append([k,H,E,O,O-E])
    return ret

def tent(k, n=10000):
    a=1.25;b=1.75;h=(b-a)/n
    def f(s):return s*16*max(0,1-4*abs(s-1.5))**2*(1-sinh(k*s/2)/(k*sinh(s/2)))/k
    return h/3*(f(a)+f(b)+sum((4 if j%2 else 2)*f(a+j*h) for j in range(1,n)))
def run():
    t,j=heat_checks();b,g,o=brute_classes();a,c=artificial_assemblies();m=exact_signed_masks()
    vals=[tent(k) for k in range(2,8)]
    assert all(v<0 for v in vals)
    assert all(abs(v-tent(k,5000))<1e-10 for k,v in enumerate(vals,2))
    print(json.dumps(dict(status='PASS',scope='finite authored identities; toy unitary controls only',hook_depths=t,permutation_transitions=j,exhaustive_words=b,good_brute_classes=g,ambiguous_root_countercontrols=o,independent_trail_DFS_instances=a,with_nonzero_two_switch=c,exact_gaussian_integer_sector_controls=m,canonical_quadratures_k2_to_7=vals),indent=2))
if __name__=='__main__':run()
