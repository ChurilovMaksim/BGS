"""Exact finite kernels and adversarial stress tests for TRACE-2069.

The rational checks replay normalization, truncation variance budget,
finite Fejer-square moment identity, atom lower bound, rotation invariance,
and variance-moment separation. Numerical quadrature checks the two
truncated inverse-exponential integrals. These are not proofs of weak
limits or the imported critical-GMC reference identification.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from collections import defaultdict
    from fractions import Fraction as F
    import math
    import random

    import numpy as np
    from scipy.integrate import quad
    from scipy.special import exp1

    rng = random.Random(2069)

    def add(a,b):
        return (a[0]+b[0], a[1]+b[1])

    def mul(a,b):
        return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])

    def conjugate(a):
        return (a[0], -a[1])

    def scale(a,c):
        return (c*a[0], c*a[1])

    def normsq(a):
        return a[0]**2+a[1]**2

    def sumc(a):
        out=(F(0),F(0))
        for z in a:
            out=add(out,z)
        return out

    def geom(a,n):
        out=(F(0),F(0))
        z=(F(1),F(0))
        for _ in range(n):
            out=add(out,z)
            z=mul(z,a)
        return out

    def gp(a,n):
        z=(F(1),F(0))
        for _ in range(n):
            z=mul(z,a)
        return z

    def circle(t):
        return ((1-t*t)/(1+t*t), 2*t/(1+t*t))

    def B_pair(z,q,r):
        return sum(qi*qj*normsq(geom(mul(zi,conjugate(zj)),r))/r**2
                   for zi,qi in zip(z,q) for zj,qj in zip(z,q))

    def B_moment(z,q,r):
        return (r+2*sum((r-j)*normsq(sumc(scale(gp(zi,j),qi) for zi,qi in zip(z,q)))
                          for j in range(1,r)))/r**2

    exact=0
    for _ in range(100):
        n=rng.randrange(2,9)
        raw=[F(rng.randrange(1,100),rng.randrange(1,100)) for _ in range(n)]
        p=[v/sum(raw) for v in raw]
        E=[F(rng.randrange(1,30),rng.randrange(1,30)) for _ in range(n)]
        S=sum(pi/ei for pi,ei in zip(p,E))
        q=[pi/ei/S for pi,ei in zip(p,E)]
        assert sum(q)==1 and all(qi>0 for qi in q)
        k=max(range(n),key=lambda j:p[j])
        L=S+F(rng.randrange(1,50),13)
        K=E[k]+F(rng.randrange(1,50),17)
        assert q[k]*S*E[k]==p[k] and q[k]>=p[k]/(L*K)
        H=F(rng.randrange(1,100),7)
        assert sum(pi*pi*(H/pi) for pi in p)==H
        # Repeated locations are deliberate; atom lower uses merged masses.
        z=[circle(F(rng.randrange(-3,4),rng.randrange(1,5))) for _ in range(n)]
        assert all(normsq(zi)==1 for zi in z)
        mass=defaultdict(F)
        for zi,qi in zip(z,q):
            mass[zi]+=qi
        phase=circle(F(rng.randrange(-4,5),rng.randrange(1,6)))
        zr=[mul(phase,zi) for zi in z]
        for r in (2,3,6,9):
            pair=B_pair(z,q,r)
            assert pair==B_moment(z,q,r)==B_moment(zr,q,r)
            assert max(mass.values())**2<=sum(v*v for v in mass.values())<=pair<=1
            exact+=1
        # Exact reference variance arithmetic and universal variance-difference cap
        vals=[[F(rng.randrange(0,51),50) for _ in range(5)] for _ in range(2)]
        a,b=[sum(x)/len(x) for x in vals]
        u,v=[sum(t*t for t in x)/len(x) for x in vals]
        assert (u-a*a)-(v-b*b)==(u-v)-(a-b)*(a+b)
        assert abs((u-a*a)-(v-b*b))<=abs(u-v)+2*abs(a-b)
    assert F(1,3)-F(1,2)**2==F(1,12)

    # Integration checks: use exp1(1/T) for first moment and the positive
    # substitution y=T/u to avoid loss when T is large. More exactly
    # E[Y² 1_{Y≤T}]/T = ∫_0^1 exp(-1/(T*x)) dx.
    quadrature=0
    for T in np.logspace(0,12,61):
        first=exp1(1/T)
        second=quad(lambda x: math.exp(-1/(T*x)) if x else 0.0,0,1,
                    epsabs=1e-10)[0]
        assert abs(first-math.log(T))<=2
        assert 0<second<=1+1e-10
        quadrature+=1

    # Adversarial actual inverse-Exp normalization: uniform diffuse arrays,
    # bounded-entropy giant point plus tiny dispersed mass, highly skewed
    # soft tails, and duplicated positions. This finite stochastic stress
    # is intentionally not an attempted asymptotic verification.
    np_rng=np.random.default_rng(20261228)
    cases=[]
    for n in (33,257,4097):
        angles=2*np.pi*np.arange(n)/n
        for family in ('uniform','bounded_entropy','geometric','duplicate'):
            if family=='uniform':
                p=np.full(n,1/n)
            elif family=='bounded_entropy':
                tail=1/(1+math.log(n))
                p=np.full(n,tail/(n-1));p[0]=1-tail
            elif family=='geometric':
                p=np.exp(-np.linspace(0,40,n));p/=p.sum()
            else:
                p=np.full(n,1/n);angles=np.zeros(n)
            H=float(np.sum(-p*np.log(p)))
            e=np_rng.exponential(size=(320,n))
            yp=p[None,:]/e
            S=yp.sum(axis=1)
            w=yp/S[:,None]
            assert np.allclose(w.sum(axis=1),1)
            if family=='duplicate':
                assert np.allclose(abs(w@np.exp(1j*angles)),1)
            k=int(np.argmax(p))
            L=100*(1+H)**2
            event=(S<=L)&(e[:,k]<=2)
            assert np.all(w[event,k]+1e-15>=math.exp(-H)/(2*L))
            # This is deliberately loose; diagnostic only.
            event_floor=1-(H+math.log(L)+3)/L-math.exp(-2)
            assert event.mean()>event_floor-.12
            cases.append((n,family,round(H,5),round(float(event.mean()),4)))

    print("PASS TRACE-2069 exact Fejer/atom/rotation tests:",exact)
    print("PASS TRACE-2069 inverse-exponential truncated moment quadratures:",quadrature)
    print("PASS finite inverse-exp stress cases:",cases)


if __name__ == "__main__":
    main()
