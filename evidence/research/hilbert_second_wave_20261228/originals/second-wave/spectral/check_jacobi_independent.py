"""Independent finite adversarial tests of source jacobi_overcrowding_halo.md.
Does not constitute proof of the uniform large-k asymptotic or native BGS.
"""
from fractions import Fraction as Q
from math import comb, factorial,prod
import mpmath as mp
mp.mp.dps=180

def delta(x): return mp.fprod(x[j]-x[i] for j in range(len(x)) for i in range(j))

def orbital2(x,y):
    n=len(x)
    a=mp.matrix([[mp.exp(2j*mp.pi*u*v) for v in y] for u in x])
    val=abs(mp.det(a))*mp.fprod(factorial(i) for i in range(1,n))
    val/= (2*mp.pi)**(n*(n-1)//2)*abs(delta(x)*delta(y))
    return val**2

def variance(x):
    return sum((u-sum(x)/len(x))**2 for u in x)/len(x)

def hi(k):
    return Q(prod((j-i)**2 for j in range(k) for i in range(j)),
          prod(i+j+1 for i in range(k) for j in range(k)))

def run():
    # The exact monic Legendre product against independently evaluated Hilbert/Cauchy.
    for k in range(1,21):
        assert hi(k)==prod(Q(1,(2*j+1)*comb(2*j,j)**2) for j in range(k))
    print("Cauchy/Hilbert = monic-Legendre product, k=1..20, exact")
    # Include two distant frequency bands, unequal occupations, near collisions,
    # and tiny windows. Evaluate entire HCIZ determinant at high precision.
    for n in [4,8,16]:
        for b in [mp.mpf('.00001'), mp.mpf('.8'),mp.mpf('1.7')]:
            with mp.workdps(900):
                xs=[b*(mp.mpf(i)/(n-1))**2 for i in range(n)]
                ys=[mp.mpf('-.5')+mp.mpf('.02')*(mp.mpf(i)/n)**2 if i<n//3
                    else mp.mpf('.31')+mp.mpf('.11')*mp.mpf(i)/n for i in range(n)]
                o=orbital2(xs,ys)
                expected=mp.exp(-4*mp.pi**2*variance(xs)*variance(ys))
                assert 0<o<1+mp.mpf('1e-70')
                if b<mp.mpf('.0001'): assert abs(o-expected)<mp.mpf('1e-10')
                print(f"k={n}, b={mp.nstr(b,4)}: HCIZ²={mp.nstr(o,12)}, Gaussian={mp.nstr(expected,12)}, |error|={mp.nstr(abs(o-expected),6)}")
    # Direct Schur complement of a sine kernel at near-confluent nodes verifies
    # the divided-difference residual upper bound, even inside a tiny interval.
    sine=lambda z: mp.sin(mp.pi*z)/(mp.pi*z) if z else mp.mpf(1)
    for k in [1,3,7]:
        x=[mp.mpf('.00001')*(j+1)/(k+1) for j in range(k)]
        G=mp.matrix([[sine(a-b) for b in x] for a in x])
        for z in [mp.mpf('.000003'),mp.mpf('.015'),mp.mpf('.1')*k,-mp.mpf('.04')*k]:
            if z in x: continue
            g=mp.matrix([sine(z-a) for a in x])
            residual=1-(g.T*mp.lu_solve(G,g))[0]
            bound=mp.pi**(2*k)/factorial(k)**2 * mp.fprod((z-a)**2 for a in x)
            assert 0<=residual<=bound
    print("Near-coincident-node Schur residual bounds passed for k=1,3,7.")

if __name__=="__main__":run()
