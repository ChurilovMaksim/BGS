#!/usr/bin/env python3
"""Exact cyclotomic tight-frame and midpoint anti-Wick checks. Optional actual
literal-tau finite edge/Birkhoff-matrix regression (mpmath, not directed
rounding). No CLT, pressure, or large-N claims follow from the finite checks.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import json
from math import isqrt
from pathlib import Path


def need(ok, what):
    if not ok:
        raise ArithmeticError(what)


def divmonic(a, b):
    a = list(a)
    out = [0] * (len(a)-len(b)+1)
    for k in range(len(out)-1,-1,-1):
        lead = a[k+len(b)-1]
        out[k] = lead
        for j,c in enumerate(b):
            a[k+j] -= lead*c
    need(not any(a), 'cyclotomic division')
    return out


@lru_cache(None)
def cyclotomic(n):
    p = [-1] + [0]*(n-1) + [1]
    for d in range(1,n):
        if n%d==0:
            p = divmonic(p, cyclotomic(d))
    return p


def vanishes(poly, mod):
    a = list(poly)
    for i in range(len(a)-1,len(mod)-2,-1):
        q = a[i]
        if q:
            for j,c in enumerate(mod):
                a[i-len(mod)+1+j] -= q*c
    return not any(a)


def frame_case(N):
    ph = cyclotomic(N)
    L = isqrt(N)
    u = [max(0,L-min(j,N-j)) for j in range(N)]
    D = sum(t*t for t in u)
    need(3*D==2*L**3+L and sum((u[(j+1)%N]-u[j])**2 for j in range(N))==2*L,'tent norms')
    half = pow(2,-1,N)
    native = [(k,l) for k,l in [(-2,3),(1,-1),(7,0),(0,0),(1,1),(3,-1),(0,1),(-9,0),
                                     (N,1),(1,N),(-N,2*N),(N+1,-N-1),(-13,-3)]]
    checked = 0
    for k,l in native:
        # gamma in unnormalized units D <v,W_m v>, principal midpoint means
        # exp(pi i kl/N)=(-1)^kl omega^(half*kl) for odd N.
        sg = -1 if (k*l)%2 else 1
        gamma = [0]*N
        for y in range(N):
            gamma[(k*y+half*k*l)%N] += sg*u[y]*u[(y+l)%N]
        for x in range(N):
            for y in range(N):
                # Full frame sum, with both denominator N and tent norm D cleared.
                diff = [0]*N
                for a in range(N):
                    z = u[(x-a)%N]*u[(y-a)%N]
                    if z:
                        for d in range(N):
                            diff[(k*a+d*(l+x-y))%N] += z
                if (y-x-l)%N==0:
                    for m,gm in enumerate(gamma):
                        # N D (conj gamma)*W -> inverse character m.
                        diff[(k*x+half*k*l-m)%N] -= N*sg*gm
                need(vanishes(diff,ph),f'anti-Wick exact N={N},m={(k,l)},xy={(x,y)}')
                checked += 1
        # Nontrivial displacements: test the individual expectation covariance
        # by native mode rather than only testing the summed anti-Wick map.
        for a,d in [(0,0),(1,2),(N-1,N-2),(N//2,N//2)]:
            p = [0]*N
            for y in range(N):
                p[(k*y+half*k*l+d*l)%N] += sg*u[(y-a)%N]*u[(y+l-a)%N]
            for m,gm in enumerate(gamma):
                p[(k*a+l*d+m)%N] -= gm
            need(vanishes(p,ph),'individual displaced expectation')
    return dict(N=N,tent_width=L,squared_integer_norm=D,
                native_modes=len(native),exact_frame_mode_entries=checked,
                cyclotomic_degree=len(ph)-1)


def coeff():
    # RAW modular Fourier coefficients. The helper Gen uses T_N(l,k), not
    # ordinary midpoint W (the frame identities above use ordinary W).
    r = {0:Q(1),1:Q(1,2),7:-Q(1,2),6:-Q(1,4),8:-Q(1,4)}
    def h(k): return r.get(abs(k),Q(0))
    c={}
    for k in range(-9,10):
        for l in (-1,0,1):
            if l:
                z=(-3*h(k)/1000,-4*l*h(k)/1000)
            else:
                z=(h(k)/10+(Q(1,2) if abs(k)==7 else 0)-(Q(1,10) if not k else 0),
                   -(h(k-1)-h(k+1))/200)
            if z!=(0,0):
                c[k,l]=z
    return c


def tail(c):
    mass=sum((abs(a)+abs(b))*(abs(k)+abs(l)) for (k,l),(a,b) in c.items())
    need(len(c)==32 and mass==Q(7491,1000),'physical kick derivative')
    need((2*Q(355,113)*mass)**2/2<34**2,'both arms times first derivative')
    # lambda>29/5 >5.  ||E-I||,||E_R-I||<=34 tau; their difference
    # <=34 tau lambda^-R; exact Re E identity squares the tau scale.
    need(Q(1414,1000)**2<2 and 3+2*Q(1414,1000)>Q(29,5),'lambda elementary floor')
    return Q(34**2)*Q(5,29)**10


def physical_matrices(c):
    import mpmath as mp
    mp.mp.dps = 215
    tau = mp.mpf('1e-80')
    rt = mp.sqrt(2); lam=3+2*rt
    u=(mp.mpf('.5'),-1/(2*rt)); v=(-1/(2*lam),-1/(2*rt*lam))
    alpha = mp.pi**2*(mpq(mp,Q(7,500000))+mpq(mp,Q(29967903,2000000))*rt)/2
    tol = mp.mpf('1e-35')
    T=3; rows=[]
    for N in (3,5,7):
        root = [mp.exp(2j*mp.pi*j/N) for j in range(N)]
        M=mp.matrix(N); ii=pow(2,-1,N); i8=pow(8,-1,N); I=mp.eye(N)
        for x in range(N):
            for y in range(N):
                M[x,y]=root[-i8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N)
        def Gen(w):
            A=mp.matrix(N)
            for (k,l),(a,b) in c.items():
                z=(mpq(mp,a)+1j*mpq(mp,b))*mp.exp(2j*mp.pi*(k*w[0]+l*w[1])/N)
                for x in range(N):
                    A[x,(x+l)%N]+=z*root[k*(x+ii*l)%N]
            return A
        def tr(X):return sum(X[j,j] for j in range(N))/N
        def hs(X):return mp.sqrt(max(0,mp.re(tr(X.H*X))))
        G=Gen((0,0)); U=mp.expm(1j*N*tau*G)*M
        need(hs(U*U.H-I)<mp.mpf('1e-205'),'unitary actual central step')
        Mpow={j:M**j for j in range(-10,11)}
        def finite(R):
            A=mp.matrix(N); H=alpha*I; jet=alpha*I
            for sign in (-1,1):
                early=I.copy();late=I.copy(); D=mp.matrix(N)
                for arm,w0 in enumerate((u,v)):
                    for l in range(R):
                        w=tuple(sign*z*lam**(-l) for z in w0)
                        Gw=Gen(w); Uw=mp.expm(1j*N*tau*Gw)*M
                        if arm==0:
                            early=early*Uw;j=l
                        else:
                            late=Uw*late;j=-(l+1)
                        D+=N*Mpow[j]*(Gw-G)*Mpow[-j]
                E=U**(-R)*late*early*U**(-R)
                DQ=(E-I)/tau
                H-=DQ.H*DQ/4
                A+=E/2
                jet-=D*D/4
            direct=((A+A.H)/2-I)/tau**2+alpha*I
            need(hs(H-direct)<tol,'independent Hermitian representation')
            need(hs(H-jet)<mp.mpf('1e-72'),'native finite quadratic edge jet')
            B=sum((U**(-j)*H*U**j for j in range(T)),mp.matrix(N))
            return H,(B+B.H)/2
        _,short=finite(5)
        H,B=finite(10)
        need(hs(B-short)<T*34**2*lam**(-5),'normalized two-arm truncation')
        vals,eig=mp.eighe(B)
        need(hs(eig.H*B*eig-mp.diag(vals))<mp.mpf('1e-200'),'B eigensystem')
        # A generic real pencil of U,U* gives an orthonormal U eigenbasis
        # in these small fibres; we verify its residual, not assume simplicity.
        z=mp.exp(mp.mpc(0,'.31')); C=(z*U+mp.conj(z)*U.H)/2
        _,ueig=mp.eighe(C)
        ud=ueig.H*U*ueig
        ures=hs(ud-mp.diag([ud[j,j] for j in range(N)]))
        need(ures<mp.mpf('1e-110'),'central eigenbasis off-diagonals')
        ds=[mp.re((ueig[:,j].H*H*ueig[:,j])[0]) for j in range(N)]
        need(max(abs(T*ds[j]-(ueig[:,j].H*B*ueig[:,j])[0]) for j in range(N))<mp.mpf('1e-100'),
             'invariant eigenbasis diagonals')
        jensen=[]
        for s in (-mp.mpf('.01'),mp.mpf('.01')):
            a=sum(mp.exp(s*T*d) for d in ds)/N; b=sum(mp.exp(s*x) for x in vals)/N
            need(a<=b+tol,'eigenbasis partition Jensen')
            jensen.append(mp.nstr(mp.log(b/a),16))
        # Conditional second moment identity for the genuine finite matrices,
        # all phase-space cells, jitter not needed for this identity.
        L=isqrt(N); w0=[max(0,L-min(j,N-j)) for j in range(N)]
        norm=mp.sqrt(sum(q*q for q in w0)); max_res=mp.mpf(0)
        for a in range(N):
            for d in range(N):
                w=mp.matrix([root[d*j%N]*w0[(j-a)%N]/norm for j in range(N)])
                mean=mp.re((w.H*B*w)[0])
                lhs=sum(abs((eig[:,j].H*w)[0])**2*(vals[j]-mean)**2 for j in range(N))
                rhs=mp.norm((B-mean*I)*w)**2
                max_res=max(max_res,abs(lhs-rhs))
        need(max_res<mp.mpf('1e-195'),'finite conditional spectral identity')
        rows.append(dict(N=N,T=T,R=10,tau='1e-80',scaled_by='tau^-2',
                     center='(1-mu)/tau^2 replaced by V/2, error <1e-31',
                     eigmin=mp.nstr(vals[0],20),eigmax=mp.nstr(vals[N-1],20),
                     mean=mp.nstr(mp.re(tr(B)),20),hilbert_schmidt=mp.nstr(hs(B),20),
                     log_jensen_gap_tilts_minus_plus_point01=jensen,
                     conditional_second_moment_max_residual=mp.nstr(max_res,4)))
    return dict(precision_decimal=mp.mp.dps,mpmath_version=mp.__version__,rows=rows,
                rigorous_truncation_and_center_cost_per_clock='1156*(5/29)^10+1e-31',
                non_claim='Matrix computations are high-precision regressions, not interval enclosures.')


def mpq(mp,x):
    return mp.mpf(x.numerator)/x.denominator


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--matrix',action='store_true',help='optional genuine small finite-edge matrices (requires mpmath)')
    opt=parser.parse_args()
    c=coeff(); tails=tail(c)
    rows=[frame_case(n) for n in (3,5,7,9,11,15)]
    obj=dict(status='PASS',frame=rows,total_exact_matrix_entries=sum(x['exact_frame_mode_entries'] for x in rows),
             exact_tent_invariants='sum u^2=(2L^3+L)/3, sum |Delta u|^2=2L',
             normalized_Hermitian_tail_per_clock_bound=str(tails),
             exclusions='No numerical test of mixing, CLT, LDP, or central BGS.')
    if opt.matrix:
        obj['physical_diagnostic']=physical_matrices(c)
    obj['self_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(obj,indent=2,sort_keys=True))


if __name__=='__main__':
    main()
