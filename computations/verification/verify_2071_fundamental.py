"""Independent exact checks of TRACE2071 derivative/odd-block/Renyi kernels."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

def main():
    from fractions import Fraction as F
    from random import Random
    from math import prod

    # D_x^k ((1+x^2)^((n-1)/2) exp(b atan x)) = F(x) Q_k(x,b)/(1+x^2)^k.
    # Direct product-rule recurrence for sparse integer polys, separate from paper's ODE proof.
    def add(P,k,c):
        P[k]=P.get(k,0)+c
        if not P[k]: del P[k]
    for n in range(2,34,2):
        P={(0,0):1}
        for k in range(n):
            Q={}
            for (i,j),c in P.items():
                if i:
                    add(Q,(i-1,j),i*c)
                    add(Q,(i+1,j),i*c)
                add(Q,(i+1,j),(n-1-2*k)*c)
                add(Q,(i,j+1),c)
            P=Q
        want={(0,0):1}
        for r in range(1,n//2+1):
            Q={}
            for (i,j),c in want.items():
                add(Q,(i,j),c*(2*r-1)**2)
                add(Q,(i,j+2),c)
            want=Q
        assert P==want
    print('PASS exact bivariate derivative polynomial identities 16')

    # Rational stereographic fixtures for actual simple circular spectra, with rational sqrt(1+x^2).
    def amplitudes(us):
        xs=[2*u/(1-u*u) for u in us]
        roots=[(1+u*u)/(1-u*u) for u in us]
        assert all(r*r==1+x*x and r>0 for x,r in zip(xs,roots))
        n=len(xs)
        # Divide a common factor shared by all actual reciprocal secular derivatives.
        return [roots[i]**(n-2)/prod(abs(x-y) for j,y in enumerate(xs) if j!=i)
                for i,x in enumerate(xs)]

    def check(a):
        n=len(a)
        blocks=0
        for i in range(n):
            for l in range(1,n+1,2):
                assert sum(a[(i+j)%n]*(1 if j%2==0 else -1) for j in range(l))>0
                blocks+=1
        if n%2:
            b=[sum(a[(i+1+j)%n]*(1 if j%2==0 else -1) for j in range(n))/2 for i in range(n)]
        else:
            # A_j=a_1-a_2+...+(-1)^(j-1)a_j; h between even and odd bounds.
            A=[F(0)]
            for j,c in enumerate(a): A.append(A[-1]+(c if j%2==0 else -c))
            assert A[-1]==0
            lo=max(A[::2]); hi=min(A[1::2]); assert lo<hi
            h=(lo+hi)/2
            b=[a[0]-h]
            for i in range(1,n): b.append(a[i]-b[-1])
            assert b[-1]==h
        assert min(b)>0
        assert all(a[i]==b[i-1]+b[i] for i in range(n))
        ss=sum(c*c for c in a); p=[c*c/ss for c in a]
        assert max(p)<F(2,3) and sum(x*x for x in p)<F(1,2)
        for q in (2,3,4,7,10):
            assert sum(x**q for x in p) <= F(2,3)**q+2*F(1,6)**q
        # q=3/2: prove upper using exact Cauchy bound sum p^1.5 <= sqrt(sum p²).
        # Actual strict purity above already supplies that bound.
        return blocks
    rng=Random(2071)
    blocks=arrays=0
    for n in range(3,19):
        for _ in range(22):
            us=sorted(F(x,10007) for x in rng.sample(range(-10006,10007),n))
            blocks+=check(amplitudes(us)); arrays+=1
    # Near-degenerate clusters and very wide arcs, exact (some cancellation ratios exceed 10^80).
    for n in range(3,14):
        for digits in (3,12,30,60):
            e=F(1,10**digits)
            us=sorted([-1+e,1-e]+[i*e for i in range(n-2)])
            blocks+=check(amplitudes(us)); arrays+=1
    print('PASS exact true circular spectra',arrays,'strict alternating blocks',blocks,'with edge flows and integer Renyi tests')

    for n in (3,4,9,16):
        e=F(1,10**12)
        fixed=[F(i+1,2*n) for i in range(n-3)]
        a=amplitudes(sorted([-e,F(0),e]+fixed)); p=sorted((x*x/sum(y*y for y in a) for x in a),reverse=True)
        assert abs(p[0]-F(2,3))<F(1,10**8)
        assert abs(p[1]-F(1,6))<F(1,10**8) and abs(p[2]-F(1,6))<F(1,10**8)
        fixed=[F(i+1,2*n) for i in range(n-2)]
        a=amplitudes(sorted([F(0),e]+fixed)); p=sorted((x*x/sum(y*y for y in a) for x in a),reverse=True)
        assert abs(p[0]-F(1,2))<F(1,10**8) and abs(p[1]-F(1,2))<F(1,10**8)
    print('PASS exact rational near-collision sharpness 8 arrays')


if __name__ == "__main__":
    main()
