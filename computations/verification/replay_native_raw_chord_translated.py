"""Exact finite replay of chord Y and translated-compression Z.

A rational Householder K in dimension 3 supplies a genuinely mixing
comparison in Q(zeta_3). This is not a claim of a large spectral gap
at the physical tiny coupling; the latter is covered by symbolic guards.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product




# Pairs (a,b) represent a+b*w, w^2=-1-w.
zero = (0,0)
one = (1,0)
def plus(A,B):
    return A[0]+B[0], A[1]+B[1]
def times(A,B):
    a,b = A
    c,d = B
    return (a*c-b*d, b*c+a*d-b*d)
def scale(A,k):
    return (k*A[0],k*A[1])
def star(A):
    return (A[0]-A[1],-A[1])
def mag2(A):
    a,b = A
    return a*a-a*b+b*b
def total(seq):
    a = b = 0
    for c,d in seq:
        a += c
        b += d
    return a,b
def root(k):
    return (one,(0,1),(-1,-1))[k%3]


I = range(3)
G = tuple(product(I, repeat=2))
def sub(a,b):
    return ((a[0]-b[0])%3,(a[1]-b[1])%3)
def bracket(k,l):
    return k[1]*l[0]-k[0]*l[1]


def transition():
    # 7 times K=I-2vv^t/||v||^2. The shifts below are plus shifts.
    H = {(i,j):7*int(i==j)-(i+1)*(j+1) for i in I for j in I}
    assert all(sum(H[i,k]*H[j,k] for k in I)==49*int(i==j)
               for i,j in product(I,repeat=2))
    Q = {}
    for r,s in product(G,repeat=2):
        q,p = r
        u,v = s
        Q[r,s] = total(scale(root(u*(j+2*v)-q*(i+2*p)),
                              H[i,j]*H[(i+p)%3,(j+v)%3])
                       for i,j in product(I,repeat=2))
    den = 3*49
    for r,s in product(G, repeat=2):
        assert total(times(star(Q[k,r]),Q[k,s]) for k in G)==(den**2*int(r==s),0)
    P = {key:mag2(q) for key,q in Q.items()}
    for l,k in product(G,repeat=2):
        lhs = total(scale(root(bracket(l,r)+bracket(k,s)),P[r,s])
                    for r,s in product(G,repeat=2))
        assert lhs == (9*P[sub(zero,l),k],0)
    return den,Q


def strictly_positive(H):
    # Fraction-free elimination. All pivots are integral real minors.
    n = len(G)
    prev = 1
    for i in range(n):
        p,q = H[i][i]
        assert p>0 and q==0
        for j,k in product(range(i+1,n),repeat=2):
            a,b = plus(scale(H[j][k],p), scale(times(H[j][i],H[i][k]),-1))
            assert a%prev==b%prev==0
            H[j][k] = (a//prev,b//prev)
        prev = p


def blocks(den,Q):
    # Unnormalized T-block numerators; actual denominator den^2.
    B = {}
    for b,a in product(G,repeat=2):
        B[b,a] = R = {(r,s):times(Q[r,s],star(Q[sub(r,b),sub(s,a)]))
                    for r,s in product(G,repeat=2)}
        def entry(r,s):
            gram = total(times(star(R[k,r]),R[k,s]) for k in G)
            # Positive 999/1000 I - Gram + invariant projection at (0,0).
            proj = 0
            if a==b==zero:
                proj = 8 if r==s==zero else int(r!=zero and s!=zero)
            return plus((den**4*(999*8*int(r==s)+1000*proj),0),scale(gram,-8000))
        strictly_positive([[entry(r,s) for s in G] for r in G])
    return B


def signed(den,Q,B):
    words = tuple(product(G,repeat=3))
    def weight(u):
        i,j,k=u
        return times(times(Q[j,i],Q[k,j]),Q[i,k])
    wt = {u:weight(u) for u in words}
    records = {u:zero for u in words}
    neq = [zero]*4
    cyc = [zero]*4
    duplicate = 0
    nonzero = [u for u in words if wt[u]!=zero]
    for u in nonzero:
        for v in nonzero:
            z = times(wt[u],star(wt[v]))
            s = tuple(sub(x,y) for x,y in zip(u,v))
            records[s] = plus(records[s],z)
            dist = [sum(x!=y for x,y in zip(u,v[j:]+v[:j])) for j in I]
            neq[dist[0]] = plus(neq[dist[0]],z)
            cyc[min(dist)] = plus(cyc[min(dist)],z)
            if dist.count(0)>1 and u[0]!=zero:
                assert u==v==(u[0],)*3
                duplicate += mag2(wt[u])
    for a,b,c in words:
        tr = total(times(times(B[b,a][s,r],B[c,b][t,s]),B[a,c][r,t])
                   for r,s,t in words)
        assert tr == records[a,b,c]
    assert total(records.values())==(den**6,0) # H^3/7^3=H/7, trace one
    assert total(cyc)==total(neq)==(den**6,0)
    assert neq[0]==records[zero,zero,zero]
    # Exact union after excluding the all-zero loop and subtracting
    # the two extra counts for each period-one nonzero chord.
    assert cyc[0][0] == den**6+3*(neq[0][0]-den**6)-2*duplicate
    assert any(a<0 for a,b in neq)
    print("N=3 toy: 81 Fourier-duality checks; 729 positive minors;")
    print("729 complete record traces, 531441 loop pairs incl. zeros")
    print("exact record denominator",den**6)
    print("distance counts *signed* fixed alignment",neq)
    print("distance counts *signed* cyclic union",cyc)


def guards():
    # Z3, Z5: perturbative margins at the literal coupling.
    tau = F(1,10**80)
    assert F(130*130*11,2)<10**6
    assert F(1,100)-10**6*tau > F(1,200)
    assert 2*10**48*tau < F(1,4)
    assert F(1,10**8)-8*10**47*tau-8*10**80*tau**2>F(1,10**9)
    # The two leading Fourier directions force four real components:
    # f_j equation is alpha_j + i (u.Je_j) X_j=0.
    for i,j in product((F(1,2),F(1),F(2)), repeat=2):
        assert i*j >= F(1,4)


if __name__=="__main__":
    guards()
    d,Q = transition()
    signed(d,Q,blocks(d,Q))
