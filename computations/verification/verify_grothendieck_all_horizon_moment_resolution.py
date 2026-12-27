#!/usr/bin/env python3
"""Finite mechanisms for guarded all-lag synthesis, normalized observation and path minimax."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
import itertools
import math
import numpy as np


def main():
    stats = {}
    def count(k, n=1): stats[k] = stats.get(k, 0) + n
    # True ambient powers of a weighted cyclic shift of length L=T+delay.
    # Up to the actual terminal date the raw history is orthonormal. Later the
    # true operator norm is at most the initial wrap amplitude. Include phases.
    def monomial_date(L, amp, date):
        wraps, pos = divmod(date, L)
        return pos, amp**wraps
    for T in (6, 8, 11, 17):
        for delay in (1, 2, 4):
            L=T+delay; b=delay; n=T-b
            for amp in (Q(0), Q(1,31), Q(-3,40)):
                for s in (*range(2*L+1), 5*L+2, 8*L+1, 99*L+3):
                    # Every column of the error is a weighted partial
                    # permutation. Its operator norm is the largest weight.
                    ep={}
                    for j in range(n):
                        pos, weight=monomial_date(L,amp,b+j+s)
                        projected=pos-b if b<=pos<T else None
                        expected=j+s if j+s<n else None
                        if expected is not None:
                            assert projected==expected and weight==1
                        elif projected is not None and weight!=0:
                            assert abs(weight)<=abs(amp) and projected not in ep
                            ep[projected]=weight
                        for i in range(n):
                            if b+j+s<T+delay: assert abs((b+i)-(b+j+s))<=T+1
                    assert max((abs(v) for v in ep.values()),default=Q(0))<=abs(amp)
                    count('exact_guarded_all_lag_shift_compressions')
            # Dropping terminal escape makes the s=L model false even though
            # early Gram blocks are exactly orthogonal; the clock cutoff matters.
            assert monomial_date(L,Q(1),b+L)==(b,1) and L>=n
            count('negative_without_terminal_escape')
            if delay>2:
                assert (T+delay-1)-0>T+1
                count('negative_unguarded_metadata_uncovered_lag')
    # A two-coordinate compression skipping a real intervening shift register:
    # V*DV=0 need not imply V*D^2 V=0.
    E=np.eye(4)[:,[0,2]];J=np.diag(np.ones(3),-1)
    assert np.linalg.norm(E.T@J@E)==0 and np.linalg.norm(E.T@(J@J)@E)==1
    count('negative_power_of_compression')

    def matvec(A,x): return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
    def dot(x,y): return sum(a*b for a,b in zip(x,y))
    def trans(A): return tuple(zip(*A))
    def mm(A,B): return tuple(tuple(dot(row,col) for col in trans(B)) for row in A)
    def diag(a,b): return ((a,0),(0,b))
    # Rational, generally nonnormal, 2-by-2 contractions with an explicit
    # rational defect square root; a direct-sum exceptional unitary can
    # be removed by the long-power approximant without costing this vector.
    rots=[((Q(3,5),Q(-4,5)),(Q(4,5),Q(3,5))),
          ((Q(5,13),Q(-12,13)),(Q(12,13),Q(5,13)))]
    for U,V in itertools.product(rots,repeat=2):
        for (u,su),(v,sv) in [((Q(3,5),Q(4,5)),(Q(5,13),Q(12,13))),
                               ((Q(8,17),Q(15,17)),(Q(7,25),Q(24,25)))]:
            D=mm(mm(U,diag(u,v)),trans(V));F=mm(mm(V,diag(su,sv)),trans(V))
            G=mm(trans(D),D);FG=mm(trans(F),F)
            assert all(G[i][j]+FG[i][j]==(i==j) for i in range(2) for j in range(2))
            assert mm(trans(D),D)!=mm(D,trans(D)) if U!=V else True
            for x in ((Q(1),Q(0)),(Q(3,5),Q(-4,5))):
                for n in (2,4,7,9):
                    eps=max(u,v)**n
                    xs=[x]
                    for _ in range(5*n+1): xs.append(matvec(D,xs[-1]))
                    y=[matvec(F,z) for z in xs]; B=sum(dot(z,z) for z in y[:n])
                    assert B==1-dot(xs[n],xs[n]) and B>0 and dot(xs[n],xs[n])<=eps**2
                    for s in range(1,4*n+1):
                        coef=sum(dot(y[j],y[j+s]) for j in range(max(n-s,0)))/B
                        raw=dot(x,xs[s])
                        tail=dot(xs[n],xs[n+s])
                        assert raw==sum(dot(y[j],y[j+s]) for j in range(n))+tail
                        assert abs(raw-coef)<=eps+2*eps**2
                        if s<n:
                            miss=sum(dot(y[j],y[j+s]) for j in range(n-s,n))
                            assert abs(miss)<=eps and abs(tail)<=eps**2
                            assert abs((1-B)*coef)<=eps**2
                        else:
                            assert coef==0 and abs(raw)<=eps
                        count('exact_one_vector_all_lag_defect_moments')
    # Dense complex fixtures: produce a positive polynomial from one genuine
    # rank-obstruction vector and compare its Fourier coefficients across lags.
    rng=np.random.default_rng(202612271859)
    def unit(n):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        q,r=np.linalg.qr(X);return q*np.exp(-1j*np.angle(np.diag(r)))
    def norm(a): return float(np.linalg.norm(a,2))
    for n in (3,6,9,13):
        for amp in (0.,.002,.033):
            m=n+2;J=np.diag(np.ones(n-1),-1).astype(complex);J[0,-1]=amp*np.exp(.71j)
            B=np.zeros((m,m),complex);U=unit(2);B[:2,:2]=U;B[2:,2:]=J
            R=np.zeros_like(B);R[:2,:2]=np.linalg.matrix_power(U,n);Z=unit(m);D=Z@B@Z.conj().T;R=Z@R@Z.conj().T
            assert np.linalg.matrix_rank(R,tol=1e-10)==2 and norm(np.linalg.matrix_power(D,n)-R)<=amp+1e-11
            E=unit(m)[:,:3];X=R@E;_,ss,vh=np.linalg.svd(X,full_matrices=False)
            assert ss[1]>1e-6 and ss[2]<1e-10
            x=E@vh[-1].conj();assert norm(R@x)<1e-10 and abs(norm(x)-1)<1e-12
            lam,Qv=np.linalg.eigh(np.eye(m)-D.conj().T@D);F=(Qv*np.sqrt(np.maximum(0,lam)))@Qv.conj().T
            xx=[x]
            for _ in range(5*n+1):xx.append(D@xx[-1])
            yy=[F@v for v in xx];eb=sum(np.vdot(v,v).real for v in yy[:n])
            coeff=[sum(np.vdot(yy[j],yy[j+s]) for j in range(max(n-s,0)))/eb for s in range(4*n+1)]
            for s in range(4*n+1):
                assert abs(np.vdot(x,xx[s])-coeff[s])<=amp+2*amp**2+1e-10
                count('dense_positive_rank_true_moments')
            for t in np.arange(93)*2*math.pi/93:
                poly=1+2*sum((np.exp(1j*s*t)*coeff[s]).real for s in range(1,n))
                vector=sum(np.exp(1j*j*t)*yy[j] for j in range(n));assert abs(poly-np.vdot(vector,vector).real/eb)<2e-10 and poly>=-2e-10
                count('positive_trig_polynomial_values')
    # Fejer coefficient extrema: exact matched primal/dual certificate (n,h)=(3,2).
    # All principal minors of (4/9) I - [2/9 Re J + 7/9 Re J^2] are nonnegative.
    w=(Q(2,3),Q(1,3),Q(2,3));assert dot(w,w)==1
    rewards=tuple(sum(w[j]*w[j+s] for j in range(3-s)) for s in (1,2))
    assert rewards==(Q(4,9),Q(4,9))
    lam=Q(2,9);v=Q(4,9);a=lam/2;b=(1-lam)/2
    assert min(v,v*v-a*a,v*v-b*b)>=0 and v**3-2*a*a*v-b*b*v-2*a*a*b==0
    assert 1-v==Q(5,9);count('exact_nontrivial_primal_dual_sdp')
    # Direct minmax primal/dual inequalities, not a heuristic SDP optimizer.
    for n in range(2,26):
        u=np.sin(np.arange(1,n+1)*math.pi/(n+1));u=u/np.linalg.norm(u)
        for h in range(1,n+3):
            s=min(h,n)
            p=0 if s==n else float(u[:-s]@u[s:]);wp=math.cos(math.pi/(math.ceil(n/s)+1)) if s<n else 0
            dlow=1-wp;dupp=max(1-(float(u[:-j]@u[j:]) if j<n else 0) for j in range(1,h+1))
            assert dlow<=dupp+2e-12 and dupp<=min(1.,h*h*(1-math.cos(math.pi/(n+1))))+2e-12
            if h>=n: assert abs(dlow-1)+abs(dupp-1)<2e-12
            if h==1: assert abs(dlow-dupp)<2e-12
            Jhs=np.diag(np.ones(n-h),-h) if h<n else np.zeros((n,n));assert abs(np.linalg.eigvalsh((Jhs+Jhs.T)/2)[-1]-wp)<2e-12
            count('finite_variational_rank_path_bounds')
    # Stable two-sided mesoscopic envelope at moving clocks for h=1 and h~sqrt(t).
    # No cancellation in 1-cos for the fixed-h large-t case.
    for t0 in (211,1019,16381,262141,1048573):
        for frac in (Q(0),Q(2,7),Q(99,100)):
            t=t0+frac;tm=math.floor(t-6)-3;tp=2*math.ceil((t+7)/2);T=float(t)
            assert tm<t<tp and t-tm<11 and tp-t<9
            for h in sorted({1,2,7,math.isqrt(t0),max(1,t0//31)}):
                if h>tm:continue
                lower=2*math.sin(math.pi/(2*(math.ceil(tp/h)+1)))**2
                upper=h*h*2*math.sin(math.pi/(2*(tm+1)))**2
                scale=h*h/T**2;lim=math.pi**2/2;tol=120*(h+1)/T
                assert lower<=upper and lower/scale>=lim-tol and upper/scale<=lim+tol
                if T>100000 and h<=7:assert max(abs(lower/scale-lim),abs(upper/scale-lim))<.001
                count('moving_clock_pi_squared_over_two_envelopes')
    print('PASS: all-lag true-power synthesis, normalized positive observation history and mesoscopic extremal constant')
    print('; '.join(f'{k}={stats[k]}' for k in sorted(stats)))
    print('Exact rational/integer mechanisms and separately identified floating fixtures; no theorem about the native tower or its non-Hermitian spectrum is inferred numerically.')


if __name__=='__main__':main()
