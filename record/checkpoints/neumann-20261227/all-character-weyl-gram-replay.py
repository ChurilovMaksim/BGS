#!/usr/bin/env python3
"""Independent full-character cross-Gram seam test. The cut is a degree-one
midpoint-Weyl toy kick, not the native 32-mode Heisenberg-time system."""
import itertools, math
from collections import defaultdict,deque
from fractions import Fraction as Fr
import numpy as np
A=np.array([[3,2],[4,3]],int); S=A.T; I=np.eye(2,dtype=int)
def adj(B):
    a,b,c,d=map(int,B.flatten());return np.array([[d,-b],[-c,a]],int),a*d-b*c
def grp(B):
    ad,dt=adj(B);D=abs(dt);g=((1 if dt>0 else -1)*ad)%D
    queue=deque([(0,0)]); out={(0,0)}
    while queue:
        v=np.array(queue.popleft())
        for s in g.T:
            w=tuple((v+s)%D)
            if w not in out:out.add(w);queue.append(w)
    assert len(out)==D
    return np.array(sorted(out),int),D
def alias(v,N):
    x,y=map(int,v);a=x%N;b=y%N;i,j=(x-a)//N,(y-b)//N
    return (a,b),(-1 if (i*b+j*a+N*i*j)%2 else 1)
def sig(u,v):return int(u[0]*v[1]-u[1]*v[0])
def mark_factor(k,l,w,N):
    sig0=sig(k,w)+sig(k+w,-l)
    return np.exp(-1j*math.pi*(sig0%(2*N))/N)
def kick(v,w,N):
    if v==(0,0):return 1.
    return .34*math.sin(math.pi*(sig(v,w)%(2*N))/N)
def E(x):return np.exp(2j*np.pi*x)
def run(N,m):
    B=np.linalg.matrix_power(A,m)-I; ad,dt=adj(B); D=abs(dt);sgn=1 if dt>0 else -1
    pn,_=grp(B);xn,_=grp(B.T);u=xn/D
    # Distinct primary-characteristic points and their exact integer t_z.
    tz=(xn@B)//D;assert np.array_equal(tz*D,xn@B)
    chis=(pn@B.T)//D;assert np.array_equal(chis*D,pn@B.T)
    ex=E(-(u@chis.T))
    ids={tuple(v):i for i,v in enumerate(pn)}
    mid=N//2
    pairs=[((0,0),(0,0)),((2,0),(2,0)),((1,-1),(-1,0)),((mid,1),(-mid,-1))]
    er=0.;ea=0.;fails_scalar=0;greatd=0;shifts=0;allnz=0
    for ka,lb in pairs:
        k=np.array(ka);l=np.array(lb);d=k-l;greatd=max(greatd,max(abs(d)))
        # Direct twisted finite-chart traces, with terminal phase, external
        # mark phase, ordinary Weyl product, and representative alias.
        records=[]; full=np.zeros(D,complex); sc=np.zeros(D,complex)
        for w0 in itertools.product(range(N),repeat=2):
            w=np.array(w0); ext=tz@w/N
            for seq in itertools.product([(0,0),(1,0),(-1,0)],repeat=m):
                z=w.copy(); a=1.;nu=np.zeros(2,dtype=int)
                for v in seq:
                    bare=A@z; label,al=alias(bare+v,N); a*=kick(v,bare,N)*al;z=np.array(label)
                    nu=A@nu+v
                out,al=alias(z+d,N)
                if out!=w0 or abs(a)<1e-14:continue
                phys=a*mark_factor(k,l,z,N)*al
                # Uses independent cover expression, not an already binned b.
                term=phys*E(u@(nu+d)/N+ext)
                full+=term
                if w0==(0,0):sc+=term
                records.append((w.copy(),seq,nu,phys))
        assert np.max(abs(sc-(1 if ka==lb else 0)))<2e-12
        fft=(full@ex)/D
        out=np.zeros(D,complex)
        for w,seq,nu,phys in records:
            numerator=nu+d+B@w
            assert np.all(numerator%N==0)
            b=numerator//N; n=(sgn*ad@b)%D;zid=ids[tuple(n)];kap=chis[zid]
            numer2=ad@(kap-b); assert np.all(numer2%dt==0)
            y=numer2//dt;wstar=w+N*y
            if np.any(y):shifts+=1
            q=wstar.copy();amp=1.
            for v in seq:
                inp=A@q;amp*=kick(v,inp,N);q=inp+v
            assert np.array_equal(q+d,wstar+N*kap)
            outlabel,als=alias(q+d,N);initial,ali=alias(wstar,N)
            assert outlabel==initial
            raw=amp*mark_factor(k,l,q,N)*als*ali
            ea=max(ea,abs(raw-phys));out[zid]+=raw
        nonzero=[j for j,z in enumerate(pn) if any(z)]
        allnz+=sum(abs(out[j])>1e-8 for j in nonzero)
        er=max(er,max(abs(fft-out)))
    assert er<2e-10 and ea<2e-11
    print(f'N={N},m={m},|Γ|={D}, centered pairs={len(pairs)}, max |k−l|∞={greatd}, translated lifts={shifts}, nonzero modes={allnz}, max direct/lift Fourier diff={er:.3e}, max raw ordinary alias diff={ea:.3e}')
for case in [(7,2),(7,3),(11,3),(17,3)]:run(*case)
def impulse():
    # Exact rational toral periodization of a single macroscopic seam shock.
    # This guard uses Python arbitrary integers rather than overflowing NumPy.
    def mv(v):return (3*v[0]+2*v[1],4*v[0]+3*v[1])
    def add(x,y):return (x[0]+y[0],x[1]+y[1])
    def P(x,t):
        for j in range(t):x=mv(x)
        return x
    def solve(A11,A12,A21,A22,b):
        dt=A11*A22-A12*A21
        return Fr(A22*b[0]-A12*b[1],dt),Fr(-A21*b[0]+A11*b[1],dt)
    def norm(v):return max(abs(float(v[0])),abs(float(v[1]))/math.sqrt(2))
    la=3+2*math.sqrt(2); cases=0
    for m in (9,17,35,72):
        col=P((1,0),m);col2=P((0,1),m)
        for d in [(37,-21),(-100,80),(701,1),(23,145)]:
            # solution ell_m+d=ell_0, no bulk forcing
            l0=solve(1-col[0],-col2[0],-col[1],1-col2[1],d)
            l=l0
            for t in range(m):
                tail=norm(d)*(la**(-t)+la**(-(m-t)))/(1-la**(-m))
                assert norm(l)<=tail*(1+1e-12)
                cases+=1;l=mv(l)
            assert add(l,d)==l0
    print("macro seam Green exact closure and two-ended envelope, distinct time sites:",cases)
impulse()

