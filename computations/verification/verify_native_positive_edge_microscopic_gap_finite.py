"""Exact half-band identities and finite gap-localization stress.

The exact tests use rational circle points with rational half-angle
representatives and reciprocal derivatives. Numerical mpmath stresses
large-gap, clustered, and nonuniform odd arrays, and checks the
positive probe-integral inequalities. The proof of the analytic
bound is in the companion note; numerical tests do not establish it.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    import random

    import mpmath as mp

    rng=random.Random(2072)

    def gauss_add(a,b):
        return a[0]+b[0],a[1]+b[1]

    def gauss_mul(a,b):
        return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]

    def gauss_pow(a,m):
        if m<0:
            a=(a[0],-a[1])
            m=-m
        out=(F(1),F(0))
        for _ in range(m):
            out=gauss_mul(out,a)
        return out

    exact=0
    for n in (3,5,7,9,13,17):
        for fixture in range(10):
            # t=2r/(1-r²), sqrt(1+t²)=(1+r²)/(1-r²):
            # e^(i theta/2) is rational, along with every chord length.
            rs=sorted(F(k,61) for k in rng.sample(range(-56,57),n))
            ts=[2*r/(1-r*r) for r in rs]
            ss=[(1+r*r)/(1-r*r) for r in rs]
            half=[(1/s,t/s) for t,s in zip(ts,ss)]
            assert all(x*x+y*y==1 for x,y in half)
            a=[]
            for i in range(n):
                mult=F(1)
                for k in range(n):
                    if i!=k:
                        mult*=2*abs(ts[i]-ts[k])/(ss[i]*ss[k])
                a.append(1/mult)
            b=[sum((-1)**k*a[(i+1+k)%n] for k in range(n))/2 for i in range(n)]
            assert all(v>0 for v in b)
            assert all(a[i]==b[i-1]+b[i] for i in range(n))
            for ell2 in range(-(n-2),n-1,2):
                s=(F(0),F(0))
                # Frequency ell=ell2/2; half-angle pair raised to ell2.
                for j in range(n):
                    z=gauss_pow(half[j],ell2)
                    sign=(-1)**j
                    s=gauss_add(s,(sign*a[j]*z[0],sign*a[j]*z[1]))
                assert s==(0,0)
                # Edge integral numerator also vanishes by telescoping
                # anti-periodic sign factors across the wrap.
                si=(F(0),F(0))
                for j in range(n):
                    z=gauss_pow(half[j],ell2)
                    nxt=gauss_pow(half[(j+1)%n],ell2)
                    if j==n-1:
                        nxt=(-nxt[0],-nxt[1])
                    sign=(-1)**j
                    si=gauss_add(si,(sign*b[j]*(nxt[0]-z[0]),
                                     sign*b[j]*(nxt[1]-z[1])))
                assert si==(0,0)
                exact+=1

    # High-precision gap stress, including gaps large enough that the
    # bound is genuinely nontrivial. Finite tests only.
    numerical=0
    active=0
    min_margin=mp.inf
    for n in (17,65,161,257):
        with mp.workdps(min(180,2*n+40)):
            c=mp.log(4)/(32*mp.pi)
            C=12*mp.pi
            for kind in ('uniform','arc','irregular'):
                if kind=='uniform':
                    t=[2*mp.pi*i/n for i in range(n)]
                elif kind=='arc':
                    # Very large wrap gap, crowded elsewhere.
                    t=[mp.pi*i/(2*n) for i in range(n)]
                else:
                    t=[2*mp.pi*mp.mpf(i)**mp.mpf('1.7')/n**mp.mpf('1.7')
                       for i in range(n)]
                logs=[-sum(mp.log(2*abs(mp.sin((t[i]-t[j])/2)))
                           for j in range(n) if i!=j) for i in range(n)]
                maxlog=max(logs)
                a=[mp.exp(x-maxlog) for x in logs]
                norm=mp.sqrt(sum(x*x for x in a))
                a=[x/norm for x in a]
                b=[sum((-1)**k*a[(i+1+k)%n] for k in range(n))/2 for i in range(n)]
                for i in range(n):
                    gap=(t[(i+1)%n]-t[i])%(2*mp.pi)
                    bound=C*mp.exp(-c*n*gap)
                    assert b[i]>=-mp.mpf('1e-30')
                    assert b[i]<=bound+mp.mpf('1e-30')
                    assert abs(a[i]-b[i-1]-b[i])<mp.mpf('1e-30')
                    if n*gap>=32*mp.pi:
                        L=int(mp.ceil(4*mp.pi/gap))
                        m=(n-3)//(2*(L-1))
                        assert m>=1 and m*(L-1)<=(n-3)//2
                        assert L*gap>=4*mp.pi and L*gap<6*mp.pi
                        assert m+mp.mpf('1e-30')>=n*gap/(32*mp.pi)
                        inner=mp.quad(lambda x: mp.cos(x/2) *
                                      ((mp.sin(L*x/2)/(L*mp.sin(x/2)))**(2*m)
                                       if x else 1),[-1/(L*mp.mpf(m)),0,1/(L*mp.mpf(m))])
                        assert inner>=1/(2*L*mp.mpf(m))
                        tailbound=gap/(2*m-1)*(2*mp.pi/(L*gap))**(2*m)
                        assert tailbound<=gap/(2*m-1)*mp.mpf(4)**(-m)
                        active+=1
                    numerical+=1
    print("PASS exact odd half-band and edge-integral tests:",exact)
    print("PASS finite numerical edge bounds:",numerical,"nontrivial probe cases:",active)


if __name__ == "__main__":
    main()
