#!/usr/bin/env python3
"""Independent exact finite replay: actual Weyl-label permutation and first-return walks.
Angles are turns in the rational part. Dense optional check needs NumPy.
Usage: python dual_port_carrier_replay.py [--dense]
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
import argparse
from fractions import Fraction as F
import json

def cycles(perm, survivors):
    """Compute first return to each survivor by following actual one-step edges."""
    untouched = set(survivors)
    out = []
    while untouched:
        start = min(untouched)
        v = start
        vertices = []
        delays = []
        while v in untouched:
            vertices.append(v)
            untouched.remove(v)
            v = perm[v]
            delay = 1
            while v not in survivors:
                v = perm[v]
                delay += 1
                assert delay <= len(perm)
            delays.append(delay)
        assert v == start
        out.append((vertices, delays))
    return out

def profile(cs):
    return Counter((len(v), sum(d)) for v, d in cs)

def root_degrees(q):
    """Explicit SL(2,F_p) companion permutation. q here is a prime, not composite."""
    def orbit(g, start):
        seen = set()
        v = start
        while v not in seen:
            seen.add(v)
            v = g(v)
        assert v == start
        return len(seen)
    for tr in range(q):
        if pow((tr*tr-4)%q, (q-1)//2, q) != q-1:
            continue
        def g(v):
            x,y = v
            return (-y%q, (x+tr*y)%q)
        if orbit(g,(1,0)) == q+1:
            break
    else:
        raise AssertionError("no irreducible companion found")
    points = {(x,y) for x in range(q) for y in range(q)} - {(0,0)}
    line = {(0,y) for y in range(1,q)}
    perm = {v: g(v) for v in points}
    assert set(perm.values()) == points and all(perm[v] not in line for v in line)
    full,ext,dual = (cycles(perm,S) for S in (points,points-line,line))
    f,e,h = map(profile,(full,ext,dual))
    T,s = q+1,(q-1)//2
    assert f == {(T,T):q-1}
    assert e == {(T,T):s,(T-2,T):s}
    assert h == {(2,T):s}
    assert all(d == [T//2,T//2] for v,d in dual)
    assert all((sorted(d)==[1]*(T-4)+[2,2]) for v,d in ext if len(d) == T-2)
    # Independent consequences of the actual label powers: until the half period
    # every diagonal label leaves its line, and no canonical clock fixes a Weyl label.
    vl={v:v for v in line}
    for clock in range(1,T):
        vl={v:perm[u] for v,u in vl.items()}
        assert all((u in line)==(clock%(T//2)==0) for u in vl.values())
    assert sum(f.values())+1==q  # dimension of the one-body commutant
    band=range((5*q+3)//4,7*q//4+1)
    assert all(1+sum(c*L for (L,E),c in f.items() if m%L==0)==1 for m in band)
    return tr,f,e,h

def nroots(pr, a, l, r, left_closed):
    """For xi^ell=exp(2πi e a), count roots via integers k in ell*[l,r]-e*a."""
    def floor(x): return x.numerator//x.denominator
    def ceil(x): return -floor(-x)
    op = ceil if left_closed else floor
    return sum(c*(op(L*r-E*a)-op(L*l-E*a)) for (L,E),c in pr.items())

def direct(pr,a,l,r,left_closed):
    """Independent literal root evaluation on the oriented arc, checking endpoints."""
    width=r-l
    count=0
    for (L,E),c in pr.items():
        for k in range(L):
            p=((E*a+k)/L-l)%1
            count += c*int((0 <= p < width) if left_closed else (0 < p <= width))
    return count

def exact(q):
    tr,v,w,y = root_degrees(q)
    T=q+1
    half=F(1,T)
    t0=F(1,q)
    z=F(0)
    def pos(a,t):
        return nroots(v,a,z,t,False)-nroots(w,a,z,t,False)
    def neg(a,t):
        return nroots(v,a,-t,z,True)-nroots(w,a,-t,z,True)
    breaks={z,half}
    # Compute ALL possible discontinuities of the actual walk roots, not a pre-entered partition.
    for L,E in v.keys() | w.keys():
        assert E==T
        for endpoint in [z,t0]:
            breaks.add((L*endpoint%1)/E)
    b=sorted(breaks)
    mids=[(u+v)/2 for u,v in zip(b,b[1:])]
    atom, avg=F(0),F(0)
    for i,a in enumerate(mids):
        d=pos(a,t0)
        mass=(b[i+1]-b[i])*T
        atom+=mass*(d == (q-1)//2)
        avg+=mass*d
    assert atom==F(2,q) and avg==F(q-1,q)
    angles=set(b+mids+[F(k,3*q*T) for k in range(3*q)])
    times={t0,F(1,T),F(1,T-2),F(1,7),F(2,7)}
    wrong_endpoint=wrong_dual=wrong_exterior=False
    for t in times:
        # Force every positive/negative closed and exterior threshold; test at and between them.
        cut={z,half}
        for L,E in v.keys()|w.keys():
            for e in [z,t,-t]:
                cut.add(((L*e)%1)/E)
        cut=sorted(cut)
        aa=angles|set(cut)|{(u+v)/2 for u,v in zip(cut,cut[1:])}
        for a in aa:
            dp,dm=pos(a,t),neg(a,t)
            assert dp==nroots(y,a-t,-t,z,False)  # (-t,0], dual at far endpoint
            assert dm==nroots(y,a+t,z,t,True)   # [0,t), dual at far endpoint
            if a in cut or (q==5):
                assert dp==direct(v,a,z,t,False)-direct(w,a,z,t,False)
                assert dm==direct(v,a,-t,z,True)-direct(w,a,-t,z,True)
                assert dp==direct(y,a-t,-t,z,False)
            wrong_dual |= (dp!=nroots(y,a+t,-t,z,False))
            wrong_endpoint |= (dp!=nroots(y,a-t,-t,z,True))
            if t==t0:
                x=a%half
                expected=(q-1)//2*int(x<=F(1,q*T) or x>F(q-1,q*T))
                assert dp==expected
                invalid={(L,L):c for (L,E),c in w.items()}
                wrong_exterior |= (dp!=nroots(v,a,z,t,False)-nroots(invalid,a,z,t,False))
    assert wrong_endpoint and wrong_dual and wrong_exterior and pos(z,t0)==(q-1)//2
    return {"q":q,"trace":tr,"cycles":[sum(x.values()) for x in (v,w,y)],
            "exceptional_probability":str(atom),"mean":str(avg),"pinned":pos(z,t0)}

def dense():
    import numpy as np
    rng=np.random.default_rng(20261227)
    tested=0
    max_unit=0.
    max_mean=0.
    for n,d in [(5,2),(8,3),(9,4)]:
        Q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        Q=Q@np.diag(np.diag(r)/np.abs(np.diag(r)))
        A,B,C,D=Q[:d,:d],Q[:d,d:],Q[d:,:d],Q[d:,d:]
        def trans(a,A,B,C,D):
            u=np.exp(2j*np.pi*a)
            return u*D+u*u*C@np.linalg.solve(np.eye(len(A))-u*A,B)
        def angles(a): return (np.angle(np.linalg.eigvals(a))/(2*np.pi))%1
        def count(M,l,r): return int(np.count_nonzero(((angles(M)-l)%1)<r-l))
        for a in rng.random(51):
            V=np.exp(2j*np.pi*a)*Q
            W=trans(a,A,B,C,D)
            max_unit=max(max_unit,float(np.linalg.norm(W.conj().T@W-np.eye(n-d),2)))
            for t in [0.017,0.083,0.177,0.277]:
                # Random data here avoid endpoints; exact rational replay handles endpoints.
                upper=trans(a-t,D,C,B,A)
                lower=trans(a+t,D,C,B,A)
                assert count(V,0,t)-count(W,0,t)==count(upper,-t,0)
                assert count(V,-t,0)-count(W,-t,0)==count(lower,0,t)
                tested+=2
        for A1,B1,C1,D1 in [(A,B,C,D),(D,C,B,A)]:
            p=[np.zeros_like(D1) for _ in range(3)]
            nquad=2048
            for j in range(nquad):
                F1=trans(j/nquad,A1,B1,C1,D1)
                for k in range(3): p[k]+=np.linalg.matrix_power(F1,k+1)
            max_mean=max(max_mean,*[float(np.linalg.norm(x/nquad,2)) for x in p])
    assert max_unit < 1e-10 and max_mean < 1e-9
    return {"seed":20261227,"signed_reciprocity_tests":tested,"max_unitarity_error":max_unit,
            "max_operator_haar_fourier_error_k1_k2_k3":max_mean}

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument('--dense',action='store_true')
    a=p.parse_args()
    res={"exact_prime_fields":[exact(q) for q in (5,7,11,13,17,19,23,29,31,37,41)]}
    if a.dense: res["dense"]=dense()
    print(json.dumps(res,indent=2,sort_keys=True))
