#!/usr/bin/env python3
"""Finite controls for the native fixed-word jet diagram. Exact integer
polynomial matrices / lamp arithmetic and small literal dense matrices.
Not a proof of a semiclassical limiting law or BGS universality."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
import json
import numpy as np


I = (1, 0, 0, 1)
O = (0, 0, 0, 0)
E = (0, 0, 1, 0)
S = (3, 4, 2, 3)
SI = (3, -4, -2, 3)


def mm(x, y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def plus(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(k,a): return tuple(k*x for x in a)
def diff(a,b): return plus(a,sc(-1,b))
def bracket(a,b): return diff(mm(a,b),mm(b,a))


def pmul(a,b):
    # Both series modulo x^(len(a)); independently multiply, no Lie truncation.
    r=[O]*len(a)
    for i,ai in enumerate(a):
        if ai==O: continue
        for j in range(len(r)-i):
            if b[j]!=O: r[i+j]=plus(r[i+j],mm(ai,b[j]))
    return r


def pinv(a):
    # Formal inversion of I+h. No assumption on nilpotence.
    assert a[0]==I
    r=[I]
    for j in range(1,len(a)):
        c=O
        for k in range(1,j+1): c=plus(c,mm(a[k],r[j-k]))
        r.append(sc(-1,c))
    return r


def pcomm(a,b): return pmul(pmul(a,b),pmul(pinv(a),pinv(b)))


def jet_checks(depth=12):
    B=mm(mm(S,E),SI)
    assert mm(S,SI)==I and mm(B,B)==mm(E,E)==O
    assert mm(E,mm(B,E))==sc(-16,E)
    assert bracket(E,bracket(B,E))==sc(-32,E)
    q=[I,E]+[O]*(depth-1)
    p=[I,B]+[O]*(depth-1)
    identity=[I]+[O]*depth
    assert pmul(q,pinv(q))==pmul(pinv(p),p)==identity
    w=q
    for d in range(1,depth+1):
        assert w[0]==I and all(c==O for c in w[1:d])
        predicted=(sc((-32)**((d-1)//2),E) if d%2 else
                   sc((-32)**((d-2)//2),bracket(B,E)))
        assert w[d]==predicted!=O
        w=pcomm(p if d%2 else q,w)
    # Negative: iterating one and the same nilpotent direction need not give
    # a nonzero leading derivative at the common point in the naive degree.
    assert bracket(E,bracket(E,bracket(E,B)))==O
    # Distinct signs and inverse-cat convention do not change the witness.
    C=mm(mm(SI,E),S)
    assert mm(E,mm(C,E))==sc(-16,E)
    return depth


def lamplighter(word):
    h=0; lamps=Counter()
    for c in word:
        if c in 'qQ': lamps[h]+=1 if c=='q' else -1
        elif c in 'mM': h+=1 if c=='m' else -1
        else: raise ValueError(c)
    return h,dict(sorted((i,x) for i,x in lamps.items() if x))


def inverse(word):
    return word.swapcase()[::-1]


def lamp_checks():
    p='mqM'
    c=p+'q'+inverse(p)+'Q'
    assert lamplighter('qmQM')==(0,{0:1,1:-1}) # both total exponents zero
    assert lamplighter(c)==(0,{}) and lamplighter('mqqMMMM')==(-3,{1:2})
    # Random signed arrays compared with direct multiplication of Laurent
    # integer polynomials and a protected outermost coefficient.
    rng=np.random.default_rng(20261228)
    for _ in range(500):
        w=''.join(rng.choice(list('qmQM'),size=38))
        v=''.join(rng.choice(list('qmQM'),size=24))
        a,x=lamplighter(w); b,y=lamplighter(v)
        xy=Counter(x)
        for k,val in y.items(): xy[a+k]+=val
        assert lamplighter(w+v)==(a+b,{i:q for i,q in xy.items() if q})
        assert lamplighter(w+inverse(w))==(0,{})
        if x:
            g={-3:4,-1:-7,2:2,5:9}
            prod=Counter()
            for u,gu in g.items():
                for j,aj in x.items(): prod[u+j]+=gu*aj
            assert prod[max(g)+max(x)]==g[max(g)]*x[max(x)]!=0
    return 500


def r(q): return (1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))


def a(q): return np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-.1


def native(n):
    x=np.arange(n); q=x/n
    A=np.diag(a(q)).astype(complex)
    A[x,(x+1)%n]+=(r(q+0.5+0.5/n)/200)*(-3-4j)/5
    A[x,(x-1)%n]+=(r(q+0.5-0.5/n)/200)*(-3+4j)/5
    M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x[:,None]**2-
                             2*x[:,None]*x+3*x**2))%n)/n)/np.sqrt(n)
    assert np.linalg.norm(M@M.conj().T-np.eye(n),2)<1e-12
    assert np.linalg.norm(A-A.conj().T,2)<1e-14
    return A,M


def dense_controls():
    n=41; A,M=native(n); ev,V=np.linalg.eigh(A)
    def comm(x,y): return x@y@x.conj().T@y.conj().T
    def probe(delta):
        q=(V*np.exp(1j*delta*ev))@V.conj().T
        p=M@q@M.conj().T
        c=comm(p,q); d=comm(q,c)
        return np.array([np.linalg.norm(v-np.eye(n),'fro')
                         for v in (q,c,d)])
    ratios=probe(.025)/probe(.0125)
    assert max(np.abs(ratios-np.array([2,4,8])))<.006
    # Finite critical-order-one trace comparison to a fine torus quadrature.
    # This is not a rigorous enclosure or a numerical test at fixed 10^-80.
    q=np.arange(1024)/1024
    cos_alpha=(-3*np.cos(2*np.pi*q)+4*np.sin(2*np.pi*q))/5
    gv=a(q)[:,None]+(r(q+.5)/100)[:,None]*cos_alpha
    c=1.3
    target=np.exp(1j*c*gv).mean()
    errs=[]
    for n in (41,83,127):
        A,_=native(n)
        errs.append(float(abs(np.exp(1j*c*np.linalg.eigvalsh(A)).mean()-target)))
    assert max(errs)<.002 and errs[-1]<errs[0]
    return [float(x) for x in ratios],errs


def main():
    depth=jet_checks(); samples=lamp_checks(); ratios,errors=dense_controls()
    print(json.dumps({'jet_depth_exact':depth,'lamp_tests':samples,
        'finite_order_ratios_N41':ratios,'bounded_critical_trace_errors':errors,
        'scope':'finite kernels and native small matrices only'},sort_keys=True))


if __name__=='__main__':
    main()
