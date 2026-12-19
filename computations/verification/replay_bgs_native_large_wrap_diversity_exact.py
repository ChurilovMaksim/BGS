"""Exact finite checks of signed support and product identities, not of physical estimates."""
from itertools import combinations, product

Z = (0, 0, 0, 0)
I = (1, 0, 0, 1)
GATES = {
    # Two unrestricted gate types: no-wrap and small-jump wrap.
    '.': (2, -1, 1, 0),
    's': (-1, 3, 0, 1),
    # Four counted large-jump wrap types (noncommuting signed matrices).
    'a': (0, 1, 2, -1),
    'b': (1, 0, -2, 1),
    'c': (2, 0, 1, -3),
    'd': (-1, 3, -1, 2),
}
BASE = frozenset('.s')
VOCAB = tuple('abcd')
NAMES = tuple(GATES)

def plus(x, y):
    return tuple(a+b for a,b in zip(x,y))

def neg(x):
    return tuple(-a for a in x)

def mul(x, y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)

def total(xs):
    ans=Z
    for x in xs:
        ans=plus(ans,x)
    return ans

def chain(xs):
    ans=I
    for x in xs:
        ans=mul(x,ans)
    return ans

def subsets(xs):
    return (frozenset(y) for k in range(len(xs)+1) for y in combinations(xs,k))

def pattern(n, allowed, cond):
    alphabet=sorted(BASE|allowed)
    return total(chain(GATES[edge] for edge in word)
                 for word in product(alphabet,repeat=n) if cond(word))

def wrapped(word):
    return tuple(x for x in word if x not in BASE)

def check():
    nb=0
    for n in range(1,6):
        for E in subsets(VOCAB):
            for max_jumps in range(n+1):
                inc_exc=total((neg if (len(E)-len(D))%2 else tuple)(
                    pattern(n,D,lambda w:len(wrapped(w))<=max_jumps)) for D in subsets(sorted(E)))
                brute=pattern(n,E,lambda w:frozenset(wrapped(w))==E and len(wrapped(w))<=max_jumps)
                if inc_exc!=brute:
                    raise ValueError((n,E,max_jumps))
                nb+=1
    print(f'exact large-only support/occurrence Mobius: {nb} controls')
    nb=0
    full=frozenset(VOCAB)
    for blocks in [(1,2), (2,2), (3,1), (2,3), (2,2,2)]:
        for cap in range(3):
            running=0
            spans=[]
            for n in blocks:
                spans.append(slice(running,running+n)); running+=n
            few_types=lambda w:len(frozenset(wrapped(w)))<=cap
            few_events=lambda w:len(wrapped(w))<=cap+1
            filt=lambda w:few_types(w) or few_events(w)
            ts=[pattern(n,full,lambda w:True) for n in blocks]
            ds=[pattern(n,full,few_types) for n in blocks]
            rs=[pattern(n,full,few_events) for n in blocks]
            both=[pattern(n,full,lambda w:few_types(w) and few_events(w)) for n in blocks]
            exc=[plus(plus(d,r),neg(b)) for d,r,b in zip(ds,rs,both)]
            delta=plus(chain(ts),neg(chain(plus(t,neg(e)) for t,e in zip(ts,exc))))
            brute=pattern(running,full,lambda w:any(filt(w[s]) for s in spans))
            if delta!=brute:
                raise ValueError((blocks,cap))
            nb+=1
    print(f'exact disjoint-block abnormal union: {nb} controls')

if __name__=='__main__':
    check()
