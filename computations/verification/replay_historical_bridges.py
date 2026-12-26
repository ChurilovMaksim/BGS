"""Finite bridge tests over exact rings. No imported trace or limiting law."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product, combinations
from math import factorial, perm, prod
from sympy import symbols, expand, Matrix


def check(ok):
    if not ok:
        raise ArithmeticError('bridge identity failed')


def parts(k):
    if not k:
        yield ()
        return
    for blocks in parts(k-1):
        yield blocks+((k-1,),)
        for i, block in enumerate(blocks):
            yield blocks[:i]+(block+(k-1,),)+blocks[i+1:]


def bridge():
    # Integral group ring of Z/q before specialization to roots of unity.
    cases = 0
    for q, x in [(3,(0,0,1)), (4,(1,1,1,2)), (5,(0,1,2,3,4))]:
        for k in range(2, 6):
            rules = [(bs, prod((-1)**(len(b)-1)*factorial(len(b)-1)
                               for b in bs)) for bs in parts(k)]
            for ms in product(range(q), repeat=k-1):
                m = ms + (-sum(ms),)
                raw = Counter(sum(a*b for a,b in zip(m,t)) % q
                              for t in permutations(x,k))
                got = [0]*q
                for bs, mu in rules:
                    v = [mu]+[0]*(q-1)
                    for b in bs:
                        l = sum(m[i] for i in b)
                        v = [sum(v[(i-l*y) % q] for y in x) for i in range(q)]
                    got = [a+b for a,b in zip(got,v)]
                check(got == [raw[i] for i in range(q)])
                cases += 1
    print('TRACE-002/003 group-ring factorial Fourier coefficients', cases)


def occupation():
    # Half-unit grid on a circle of circumference N, with labelled repeats.
    cases = 0
    for n in (3,4,5):
        d = 2*n
        for x in combinations_with_replacement(range(d),n):
            counts = [sum(0 < (y-j) % d <= 4 for y in x) for j in range(d)]
            check(sum(counts)==4*n)
            for k in range(2, min(n,4)+1):
                total = 0
                for t in permutations(x,k):
                    options = [[a-t[-1]+d*l for l in (-1,0,1)
                                if abs(a-t[-1]+d*l)<4] for a in t[:-1]]
                    for y in product(*options):
                        total += max(0,4-max(0,*y)+min(0,*y))
                check(sum(perm(r,k) for r in counts)==total)
                cases += 1
    print('TRACE-004 window / anchored lift identity', cases)


def stability():
    r,c = symbols('r c')
    check(expand((1+r*r-2*r*c)**2-(1-r*r)**2*(1-c*c)
                 -(2*r-(1+r*r)*c)**2)==0)
    for k in range(1,21):
        a,b = (sum(r**(e*i) for i in range(k)) for e in (1,2))
        check(expand((1-r*r)*b-(1-r**(2*k)))==0)
        check(expand((1-r)*a-(1-r**k))==0)
    U=Matrix.diag(1,1,-1)
    E=Matrix([[0,1,0],[0,0,-1],[1,1,1]])/31
    B=U+E
    check(U*B != B*U)
    T=Z=delta=0
    for m in range(1,24):
        D=B**m-U**m
        check(D==sum((B**j*E*U**(m-1-j) for j in range(m)),Matrix.zeros(3)))
        u,d=(U**m).trace(),D.trace()
        w=(-1)**m*(24-m)
        T+=abs(w)*u*u
        Z+=abs(w)*d*d
        delta+=w*((u+d)**2-u*u)
        check(max(0,abs(delta)-Z)**2<=4*T*Z)
    print('TRACE-115/116 Poisson square, 20 geometric identities, 23 matrix powers')


def sieve():
    for ell in range(2,10):
        for n in range(16):
            val=sum((-1)**w.count('1') for w in map(''.join,product('01',repeat=n))
                    if '1'*ell not in w)
            j,k=divmod(n,ell+1)
            check(val==(-1)**((ell-1)*(j+(k==ell)))*int(k in (0,ell)))
    pairs=0
    for m in range(3,10):
        for L in range(1,m):
            def edges(i,j):
                return {((i+a)%m,(j+a)%m) for a in range(L)}
            for (i,j),(u,v) in combinations(product(range(m), repeat=2),2):
                e,f=edges(i,j),edges(u,v)
                if ((i-1)%m,(j-1)%m) in f or ((u-1)%m,(v-1)%m) in e:
                    continue
                check(not e&f)
                graph={}
                for a,b in e|f:
                    graph.setdefault(a,set()).add(m+b)
                    graph.setdefault(m+b,set()).add(a)
                overlap=max(sum(len(nb)==2 for a,nb in graph.items() if (a<m)==s)
                            for s in (True,False))
                cost=0
                while graph:
                    todo={next(iter(graph))}
                    size=0
                    while todo:
                        a=todo.pop()
                        if a in graph:
                            todo.update(graph.pop(a))
                            size+=1
                    cost+=size-2
                check(cost>=overlap)
                pairs+=1
    print('TRACE-1018 run sums 112, two-mark graph bounds',pairs)


if __name__=='__main__':
    bridge()
    occupation()
    stability()
    sieve()
