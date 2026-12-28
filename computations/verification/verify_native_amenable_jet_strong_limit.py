#!/usr/bin/env python3
"""Exact finite extension boundary and independent matrix transference
controls; includes a sharp local-vector outlier check on the native matrices.
Does not certify an operator-algebraic or semiclassical limit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
import json
import numpy as np


def mul(a,b,p):
    return ((a[0]+b[0])%p,(a[1]+b[1])%p,(a[2]+b[2]+a[0]*b[1])%p)


def inv(a,p):
    return (-a[0]%p,-a[1]%p,(-a[2]+a[0]*a[1])%p)


def rep(a,p):
    x,y,z=a
    shift=np.roll(np.eye(p),-x,axis=0)
    return np.exp(2j*np.pi*((z+y*np.arange(p))%p)/p)[:,None]*shift


def extension_and_transference():
    cases=0;worst=0.
    for p,r,h in [(7,3,4),(11,4,7),(13,5,8)]:
        A=set(product(range(r),repeat=2))
        B=set(range(h));F={(x,y,z) for x,y in A for z in B}
        for s in [(1,0,0),(0,1,1),(p-1,0,0),(1,p-1,1),(0,0,1)]:
            sA={((s[0]+x)%p,(s[1]+y)%p) for x,y in A}
            sF={mul(s,g,p) for g in F}
            # Derive the right coset correction by actual nonabelian products,
            # including cases with negative representative wrap.
            inner=0
            for x,y in A:
                a=(x,y,0);new=mul(s,a,p);b=new[:2]
                if b not in A: continue
                coc=mul(inv(b+(0,),p),new,p)
                assert coc[:2]==(0,0)
                cB={(z+coc[2])%p for z in B}
                inner+=len(cB^B)
            assert len(F^sF)==len(A^sA)*len(B)+inner
            # Compute the Gram of (lambda(s) tensor I)J-J V(s) coordinatewise.
            vs=rep(s,p);gram=np.zeros((p,p),complex)
            for g in F|sF:
                block=np.zeros((p,p),complex)
                if g in sF:
                    pre=mul(inv(s,p),g,p)
                    block+=rep(inv(pre,p),p)
                if g in F:
                    block-=rep(inv(g,p),p)@vs
                gram+=block.conj().T@block/len(F)
            err=np.linalg.norm(gram-np.eye(p)*len(F^sF)/len(F),2)
            assert err<2.e-13;worst=max(worst,float(err));cases+=1
    return cases,worst


def passive_outlier_control():
    # Build literal A_N and M_N from the ordinary-half trigonometric
    # midpoint formula, retaining the nontrivial half-shifted p harmonic.
    n=127;x=np.arange(n);q=x/n
    def r(a): return (1-np.cos(14*np.pi*a))*(1+np.cos(2*np.pi*a))
    A=np.diag(np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-.1).astype(complex)
    A[x,(x+1)%n]+=r(q+.5+.5/n)*(-3-4j)/1000
    A[x,(x-1)%n]+=r(q+.5-.5/n)*(-3+4j)/1000
    assert np.linalg.norm(A-A.conj().T,2)<1.e-13
    M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*x[:,None]**2-
                           2*x[:,None]*x+3*x**2))%n)/n)/np.sqrt(n)
    ev,V=np.linalg.eigh(A)
    # Finite projections/translates as in minmax, without estimating
    # limiting constants from this very small integer dimension.
    y=((x+n//2)%n-n//2)/np.sqrt(n)
    pts=[-1.6,-.55,.55,1.6];vec=[]
    for z in pts:
        g=np.maximum(0,1-((y-z)/.45)**2)**3
        vec.append(g/np.linalg.norm(g))
    J=np.stack(vec,axis=1)
    assert np.linalg.norm(J.T@J-np.eye(len(vec)))<1.e-12
    T=[np.eye(n),M,M@M];ident=np.eye(n);C=[]
    for t in (2.e-4,9.e-4):
        k=(V*np.exp(1j*n*t*ev))@V.conj().T
        klist=[v@k@v.conj().T for v in T]
        en=[v@A@v.conj().T for v in T]
        bound=[n*abs(t)*np.linalg.norm((a-.9*ident)@J,2) for a in en]
        c=klist[0]@klist[1].conj().T
        d=klist[1]@klist[2].conj().T
        H=(c+c.conj().T+d+d.conj().T)/4
        mq=np.linalg.eigvalsh(J.T@H@J)[0]
        lb=1-((bound[0]+bound[1])**2+(bound[1]+bound[2])**2)/4
        assert np.linalg.eigvalsh(H)[-len(vec)]>=mq-1.e-13>=lb-1.e-12
        C.append(float(mq))
    return C


def main():
    c,e=extension_and_transference()
    print(json.dumps({'finite_extension_checks':c,'transference_gram_error_max':e,
                      'four_packet_native_min_quotients':passive_outlier_control(),
                      'scope':'finite tests only'},sort_keys=True))


if __name__=='__main__': main()
