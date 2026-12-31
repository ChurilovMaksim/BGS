"""Finite algebra and adversarial checks, not an asymptotic proof."""
import itertools as it
import json
import math
import sys
import numpy as np
if not __debug__: raise RuntimeError("scientific assertions required")
rng=np.random.default_rng(20261231)
counts=dict(geometry=0,coefficients=0,scalar=0,complex_jacobi=0,positive=0,adverse=0)
worst=dict()
def check(key,err,tol=2e-9):
    counts[key]+=1
    worst[key]=max(worst.get(key,0.),float(err))
    assert err<=tol,(key,err,tol)
def frame(n):
    j=np.arange(n); k=(j+n//2)%n-n//2
    g=sum(np.exp(-np.pi*(k+l*n)**2/n) for l in range(-2,3))
    g=g/np.linalg.norm(g)
    out=np.array([np.roll(g,a)*np.exp(2j*np.pi*b*j/n) for a in range(n) for b in range(n)])
    check("geometry",np.linalg.norm(out.T@out.conj()/n-np.eye(n)))
    return out
def blocks(n,d):
    k=n//d; r=n-k*d
    assert k>=r
    edges=np.cumsum([0]+[d+(i<r) for i in range(k)])
    return [[a*n+b for a in range(edges[i],edges[i+1]) for b in range(edges[j],edges[j+1])] for i in range(k) for j in range(k)]
def coloring(n,d):
    q=d*d; c=np.full(n*n,-1,dtype=int)
    for block in blocks(n,d):
        choices=rng.permutation(block)[:q]; c[choices]=np.arange(q)
    return c
def E(g,ids):
    return g[ids].T@g[ids].conj()/g.shape[1]
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(z); return q*np.exp(-1j*np.angle(np.diag(r)))
for n,d in [(17,2),(27,3),(41,4),(61,5),(81,5),(101,6)]:
    g=frame(n); q=d*d; L=n/q; c=coloring(n,d); c2=coloring(n,d)
    Bs=[E(g,np.where(c==i)[0]) for i in range(q)]
    Bstar=E(g,np.where(c<0)[0])
    check("geometry",np.linalg.norm(sum(Bs)+Bstar-np.eye(n)))
    # Direct Gram/synthesis comparison for arbitrary different colorings.
    for i in range(min(q,7)):
        x=np.array([next(a for a in b if c[a]==i) for b in blocks(n,d)])
        y=np.array([next(a for a in b if c2[a]==i) for b in blocks(n,d)])
        gx=g[x]; gy=g[y]; phase=np.einsum("ij,ij->i",gy.conj(),gx)
        gy=gy*np.exp(1j*np.angle(phase))[:,None]
        delta=(gx-gy)/np.sqrt(n)
        nr=np.linalg.norm(delta,2); exact=np.linalg.norm(E(g,x)-E(g,y),2)
        assert exact <= nr*(np.linalg.norm(gx/np.sqrt(n),2)+np.linalg.norm(gy/np.sqrt(n),2))+1e-10
        assert nr**2 <= np.max(np.sum(abs(delta@delta.conj().T),axis=1))+1e-10
        counts["geometry"]+=2
    eta=math.sqrt(math.log(2*L)/L)+1/d
    assert max(np.linalg.norm(B-np.eye(n)/q,2) for B in Bs)<=5*eta/q
    assert np.linalg.norm(Bstar,2)<=5/d
    counts["geometry"]+=2
    # Geometrically concentrated nonbalanced colored selection is not near-tight.
    if n==101:
        # contiguous a-strip of roughly the same cardinality as a complete color
        b=E(g,np.arange(len(blocks(n,d))))
        good=max(np.linalg.norm(B-np.eye(n)/q,2) for B in Bs)
        assert np.linalg.norm(b-np.eye(n)/q,2)>5*good
        counts["adverse"]+=1

# Exact finite degree comparison, including the uncolored residual labels.
n=5; d=2; q=d*d; L=n/q; g=frame(n); c=coloring(n,d)
U=unitary(n); W=g.conj()@U@g.T/n
A=.55; C=.72; ck=[None,(A-C),(A*A-C*C)/2,(A**3-C**3)/3]
def coeff(T):
    T1=np.trace(T); T2=np.trace(T@T); T3=np.trace(T@T@T)
    return np.array([ck[1]*T1,ck[2]*T2+ck[1]**2*T1**2/2,
                     ck[3]*T3+ck[1]*ck[2]*T1*T2+ck[1]**3*T1**3/6])
def graphs(mult):
    result=np.zeros(3,complex)
    for i in range(n*n):
        result[0]+=ck[1]*W[i,i]*mult((i,))
        for j in range(n*n):
            result[1]+=(ck[2]*W[i,j]*W[j,i]+ck[1]**2/2*W[i,i]*W[j,j])*mult((i,j))
            for k in range(n*n):
                result[2]+=(ck[3]*W[i,j]*W[j,k]*W[k,i]+ck[1]*ck[2]*W[i,i]*W[j,k]*W[k,j]+ck[1]**3/6*W[i,i]*W[j,j]*W[k,k])*mult((i,j,k))
    return result
for xi in [.1,.24,.18+.12j]:
    for K in [1,2]:
        subsets=list(it.combinations(range(q),K)); v=1-xi*K/n
        actual=np.mean([coeff(W@np.diag([(1-xi/L if x in S else 1)/v for x in c])) for S in subsets],axis=0)
        def wt(ids):
            return sum((1-xi/L)**sum(c[x] in S for x in ids) for S in subsets)/len(subsets)/v**len(ids)
        check("coefficients",np.max(abs(actual-graphs(wt))))
        bad=graphs(lambda ids:wt(ids)*v**sum(c[x]<0 for x in ids))
        assert np.max(abs(actual-bad))>1e-7
        counts["adverse"]+=1
    p=.15; v=1-p*xi/L
    actual=np.zeros(3,complex); scalar=np.zeros(3,complex)
    for bits in it.product([0,1],repeat=q):
        K=sum(bits); probability=p**K*(1-p)**(q-K)
        weights=[(1-xi/L*bits[x] if x>=0 else 1)/v for x in c]
        actual+=probability*coeff(W@np.diag(weights))
        scalar+=probability*coeff(W*((1-xi*K/n)/v))
    def wt(ids):
        return math.prod(1-p+p*(1-xi/L)**sum(c[x]==i for x in ids) for i in range(q))/v**len(ids)
    check("coefficients",np.max(abs(actual-graphs(wt))))
    expected=coeff(W)*np.array([sum(math.comb(q,K)*p**K*(1-p)**(q-K)*((1-xi*K/n)/v)**m for K in range(q+1)) for m in (1,2,3)])
    check("scalar",np.max(abs(scalar-expected)))
    bad=graphs(lambda ids: math.prod(1-p+p*(1-xi/L)**ids.count(i) for i in set(ids) if c[i]>=0)/v**len(ids))
    assert np.max(abs(actual-bad))>1e-7
    counts["adverse"]+=1

# Complex noncommuting derivative and Herglotz positivity over random matrices.
for n in [3,5,8]:
    for _ in range(8):
        U=unitary(n)
        Z=lambda: rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        T0=.8*np.eye(n)+.04*Z()/n; T1=.82*np.eye(n)+.04*Z()/n
        assert np.linalg.norm(T0@T1-T1@T0)>1e-6
        inc=T1-T0
        for s in [.15,.5,.85]:
            T=T0+s*inc; Wrel=np.linalg.solve(T,inc)
            for theta in [0,.9,2.1,3.8,5.2]:
                z=np.exp(1j*theta)
                G=lambda r:np.linalg.inv(np.eye(n)-r*z*U@T)
                ga,gc=G(A),G(C)
                der=np.trace((ga-gc)@Wrel)
                def logratio(S):
                    return np.sum(np.log(1-C*z*np.linalg.eigvals(U@S)))-np.sum(np.log(1-A*z*np.linalg.eigvals(U@S)))
                fd=(logratio(T+1e-5*inc)-logratio(T-1e-5*inc))/(2e-5)
                check("complex_jacobi",abs(der-fd),1e-8)
                for r,gr in [(A,ga),(C,gc)]:
                    V=r*z*U@T; H=(2*gr-np.eye(n)); Re=(H+H.conj().T)/2
                    check("positive",np.linalg.norm((np.eye(n)-V.conj().T)@Re@(np.eye(n)-V)-(np.eye(n)-V.conj().T@V)))
                    assert np.linalg.eigvalsh(Re)[0]>0
                wrong=np.trace((ga-gc)@(inc@np.linalg.inv(T)))
                if abs(wrong-der)>1e-6: counts["adverse"]+=1
                assert abs(np.exp(logratio(T))) <= (C/A)**(n/2)+1e-10
                counts["positive"]+=1
assert counts["adverse"]>=10
# Singleton clustered versus balanced: finite controls at sub-Planck color scale.
for N in [10001,100001,1000001]:
    d=int(np.sqrt(N)/np.log(N)); q=d*d; L=N/q; m=N
    xi=.1
    clustered=(1-1/q+(1-xi/L)**m/q)/(1-xi/N)**m
    z,r=divmod(m,q)
    balanced=((q-r)*(1-xi/L)**z+r*(1-xi/L)**(z+1))/q/(1-xi/N)**m
    assert clustered>1.02 and abs(balanced-1)<.01
    counts["scalar"]+=2
print(json.dumps(dict(counts=counts,worst=worst),indent=2,sort_keys=True))
