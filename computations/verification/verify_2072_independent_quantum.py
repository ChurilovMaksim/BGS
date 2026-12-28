"""Independent rational half-integer moment and numerical inverse-continuation tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    import math
    import random
    import numpy as np

    def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
    def conj(z): return (z[0],-z[1])
    def cpow(z,k):
        y=(F(1),F(0))
        for _ in range(k): y=mul(y,z)
        return y
    def w_from_v(v): return ((1-v*v)/(1+v*v),2*v/(1+v*v))
    def column(w,n):
        return [v for k in range(1,n-1,2) for v in cpow(w,k)]
    def matrix_rank(columns):
        if not columns:return 0
        M=[list(row) for row in zip(*columns)]
        r=0
        for j in range(len(columns)):
            pivot=next((k for k in range(r,len(M)) if M[k][j]),None)
            if pivot is None:continue
            M[r],M[pivot]=M[pivot],M[r]
            lead=M[r][j]
            for k in range(r+1,len(M)):
                if M[k][j]:
                    f=M[k][j]/lead
                    M[k][j:]=[u-f*v for u,v in zip(M[k][j:],M[r][j:])]
            r+=1
            if r==len(M):break
        return r
    def amplitudes(w):
        a=[1/math.prod(2*abs(mul(wi,conj(wj))[1]) for j,wj in enumerate(w) if j!=i) for i,wi in enumerate(w)]
        return [u/sum(a) for u in a]

    rd=random.Random(2072)
    moments=ranks=cuts=collapse=0
    for n in (3,5,7,9,11):
        for fixture in range(4):
            # t=2 arg w, rational w lies in the upper half-circle, ordered from 1.
            if fixture==0: vs=[F(i) for i in range(n)]
            elif fixture==1: vs=sorted([F(0)]+[F(i,10**(i+2)) for i in range(1,n)])
            elif fixture==2:vs=[F(0)]+[F(10**i) for i in range(1,n)]
            else:
                vs=[F(0)]+sorted(set(F(rd.randint(1,100),rd.randint(1,100)) for _ in range(3*n)))[:n-1]
            assert len(set(vs))==n
            w=[w_from_v(v) for v in vs]; a=amplitudes(w)
            cols=[column(x,n) for x in w]
            assert all(sum((-1)**j*a[j]*cols[j][k] for j in range(n))==0 for k in range(n-1))
            moments+=n-1
            for omit in range(n):
                cs=[x for j,x in enumerate(cols) if j!=omit]
                assert matrix_rank(cs)==n-1
                ranks+=1
            # Exact derivative columns including nonzero half-frequency multipliers.
            jac=[]
            for j in range(1,n):
                jac.append([u for r in range((n-1)//2)
                           for u in (-F(2*r+1,2)*cols[j][2*r+1]*(-1)**j*a[j],
                                      F(2*r+1,2)*cols[j][2*r]*(-1)**j*a[j])])
            assert matrix_rank(jac)==n-1
            ranks+=1
            # Every cyclic cut, including wrapping half-integer sign correction.
            for cut in range(n):
                ww=[]; aa=[]
                for j in range(n):
                    x=mul(w[(cut+j)%n],conj(w[cut]))
                    if cut+j>=n:x=(-x[0],-x[1])
                    ww.append(x); aa.append(a[(cut+j)%n])
                cc=[column(x,n) for x in ww]
                assert all(sum((-1)**j*aa[j]*cc[j][k] for j in range(n))==0 for k in range(n-1))
                cuts+=1
            # Collapse partitions: all nontrivial consecutive compositions.
            # With one fixed positive edge vector, a boundary collision cannot
            # have all signed cluster coefficients zero.
            b=[F(i+1,2*sum(range(1,n+1))) for i in range(n)]
            av=[b[j-1]+b[j] for j in range(n)]
            for mask in range((1<<(n-1))-1):
                endpoints=[0]+[j+1 for j in range(n-1) if mask>>j&1]+[n]
                sizes=[r-l for l,r in zip(endpoints,endpoints[1:])]
                assert any(k%2 for k in sizes)
                ssum=[]
                for l,r in zip(endpoints,endpoints[1:]):
                    x=sum((-1)**(j-l)*av[j] for j in range(l,r))
                    if (r-l)%2:
                        assert x==b[l-1]+b[r-1]>0
                    ssum.append(x)
                assert any(ssum)
                collapse+=1

    # Numerical inverse from arbitrary edge target via uniform-clock homotopy,
    # keeping the strictly ordered angular chamber throughout.
    rng=np.random.default_rng(20261228)
    inversions=0; max_merr=0.; max_aerr=0.; max_position=0.
    def FJ(t,a):
        n=len(t); om=np.arange((n-1)//2)+.5
        aa=a*(-1.)**np.arange(n)
        v=om[:,None]*t[None,:]
        co=np.cos(v); si=np.sin(v)
        f=np.r_[co@aa,si@aa]
        J=np.vstack((-om[:,None]*si,om[:,None]*co))[:,1:]*aa[None,1:]
        return f,J
    def fwd(t):
        d=np.abs(np.sin((t[:,None]-t[None,:])/2))
        np.fill_diagonal(d,1)
        lp=-np.log(d).sum(axis=1); w=np.exp(lp-np.max(lp)); return w/w.sum()
    def solve(t,a):
        t=t.copy()
        for _ in range(70):
            f,J=FJ(t,a); err=np.linalg.norm(f,np.inf)
            if err<3e-13:return t
            try: d=np.linalg.solve(J,-f)
            except np.linalg.LinAlgError:return None
            u=1.
            for _ in range(60):
                tt=t.copy(); tt[1:]+=u*d
                if np.all(np.diff(tt)>0) and tt[-1]<2*np.pi:
                    ef=np.linalg.norm(FJ(tt,a)[0],np.inf)
                    if ef<err:
                        t=tt
                        break
                u*=.5
            else:return None
        return None
    def homotopy(a):
        n=len(a); t=np.arange(n)*2*np.pi/n
        uniform=np.ones(n)/n
        s=0.; step=.2
        for _ in range(500):
            if s==1.:return t
            u=min(1.,s+step)
            q=(1-u)*uniform+u*a
            tt=solve(t,q)
            if tt is not None:
                t=tt;s=u;step=min(.3,step*1.5)
            else:
                step*=.5
                if step<1e-10:break
        return None
    for n in (3,5,7,9,11,13):
        for r in range(10):
            if r<6:
                b=rng.uniform(.05,1.,n)
                if r==5:b[0]=1e-3
                b/=2*b.sum(); a=b+np.roll(b,1)
                known=None
            else:
                g=rng.uniform(.35,2.,n); g*=2*np.pi/g.sum()
                known=np.r_[0.,np.cumsum(g)[:-1]]; a=fwd(known)
            t=homotopy(a)
            assert t is not None,(n,r,a)
            er=np.linalg.norm(FJ(t,a)[0],np.inf)
            ae=max(abs(fwd(t)-a))
            max_merr=max(max_merr,er);max_aerr=max(max_aerr,ae)
            assert er<1e-11 and ae<2e-8
            if known is not None:
                pe=max(abs(t-known)); max_position=max(max_position,pe)
                assert pe<2e-7
            inversions+=1

    # Even-N exact nonuniqueness: all antipodal-pair rectangles carry same a.
    for v in (F(1,10),F(1,3),F(1,2),F(3,4)):
        # w is square root for z: opposite z corresponds to multiplication by i.
        w1=(F(1),F(0)); w2=w_from_v(v); i=(F(0),F(1))
        w3=mul(i,w1); w4=mul(i,w2)
        if w2[0]>0: # theta of w2<pi/2 for v<1, giving increasing t order.
            assert amplitudes([w1,w2,w3,w4])==[F(1,4)]*4
    print(f'PASS rational moments={moments}; full ranks={ranks}; cyclic cuts={cuts}; collapsed composition checks={collapse}; arbitrary-target homotopy inversions={inversions}; max moment residual={max_merr:.3g}; max amplitude error={max_aerr:.3g}; max source recovery position error={max_position:.3g}; even rectangles=4')


if __name__ == "__main__":
    main()
