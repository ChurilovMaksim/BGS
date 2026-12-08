if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations, product
import numpy as np

def oracle(U, q, g):
    n=len(U); m=q*g; total=0j
    def weight(word):
        return np.prod([U[word[(i+1)%m], word[i]] for i in range(m)])
    for x in product(range(n),repeat=m):
        choices=[set(permutations(x[t::g])) for t in range(g)]
        for a in product(*choices):
            y=sum((tuple(a[t][j] for t in range(g)) for j in range(q)),())
            total+=weight(y)*weight(x).conjugate()
    return total

def transfer(U,q,g):
    n=len(U); A=list(product(range(n),repeat=q))
    labels=sorted([(a,b) for a in A for b in A if sorted(a)==sorted(b)])
    ncols=np.array([list(a+b) for a,b in labels])
    G=np.ones((len(labels),len(labels)), dtype=complex)
    for i in range(2*q):
        M=U[ncols[:,i,None],ncols[None,:,i]]
        G*=M if i<q else M.conj()
    H=np.linalg.matrix_power(G,g)
    d=dict(zip(labels,range(len(labels))))
    def rot(a): return a[1:]+a[:1]
    return sum(H[d[(rot(a),rot(b))],k] for k,(a,b) in enumerate(labels))

rng=np.random.default_rng(20261207)
errors=[]
for n,q,g in [(2,2,2),(2,2,3),(3,2,2),(2,3,1),(2,3,2),(3,3,1),(3,3,2),(2,4,2),(2,5,1)]:
    U0=np.fft.fft(np.eye(n))/np.sqrt(n)
    Us=[U0]+[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for _ in range(2)]
    for U in Us:
        err=abs(oracle(U,q,g)-transfer(U,q,g))
        assert err<1e-10,(n,q,g,err)
        errors.append(err)
print('fold and cyclic seam cases:',len(errors),'maximum error:',max(errors))

forest_checks=0
for g in range(2,8):
    for d in range(1,g):
        import math
        order=g//math.gcd(g,d)
        for mask in range(1<<(2*g)):
            parent=list(range(2*g))
            def root(i):
                while parent[i]!=i:
                    parent[i]=parent[parent[i]]
                    i=parent[i]
                return i
            rank=0
            for i in range(g):
                for flag,j in [(i,g+i),(g+i,g+(i+d)%g)]:
                    if mask>>flag&1:
                        a,b=root(i),root(j)
                        if a!=b:
                            parent[a]=b
                            rank+=1
            assert 2*order*rank>=(2*order-1)*mask.bit_count()
            forest_checks+=1
print('exact bipartite selected-edge forests:',forest_checks)

def cycles(p):
    seen=set(); k=0
    for i in range(len(p)):
        if i not in seen:
            k+=1
            while i not in seen:
                seen.add(i);i=p[i]
    return k
checked=0
for n,q in ((2,2),(2,3),(2,4),(2,5),(3,2),(3,3),(3,4),(4,3)):
    modes=list(product(range(n),repeat=q))
    ps=list(permutations(range(q)))
    for U in [np.fft.fft(np.eye(n))/np.sqrt(n),np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]]:
        P=n*np.max(abs(U)**2)
        for gamma in ps[1:]:
            p=np.asarray(modes)
            B=U[p[:,0,None],p[None,:,0]]*U[p[:,0,None],p[None,:,gamma[0]]].conj()
            for i in range(1,q):
                B*=U[p[:,i,None],p[None,:,i]]*U[p[:,i,None],p[None,:,gamma[i]]].conj()
            actual=np.linalg.svd(B,compute_uv=False)[0]
            bound=(P/n)**((q-cycles(gamma))/2)
            assert actual<=bound+2e-13,(n,q,gamma,actual,bound)
            checked+=1
print('cycle-resolved exchange operator checks:',checked)
