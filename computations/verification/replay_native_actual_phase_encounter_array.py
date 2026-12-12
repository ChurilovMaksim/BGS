"""Exact arithmetic and Boolean replay of the actual-phase encounter proof.
No finite test establishes the analytic sector asymptotics or the joint limit.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import comb
from itertools import product


def contraction():
    # 1<log(lambda)<2, 1-exp(-x) >= x/(1+x), 3<pi<22/7.
    gap = Q(1,10**30)
    rho = Q(1,10**4)
    tau = Q(1,10**80)
    # lambda+1/lambda=6, ||P||_infty <=3, ||S^j||_infty<=3*lambda^|j|.
    inverse = 9*6*(1+gap)/gap
    assert inverse < 10**33
    assert (1+2*Q(22,7)) < 8
    # 4j*(1+j)*(1+2*pi*j) <= 64*j^3, sum j^3 z^j <= 6/(1-z)^4.
    sub = 10**5*(1+384*((1+3*rho)/(3*rho))**4)
    assert sub < 10**25
    assert inverse*sub*tau < Q(1,10**21) < rho/4
    # Distinct offset and tree exponents; B<5.829, c0>1.76, H<1.77.
    # exp(1.77)>5.829 by a lower Taylor bound.
    x=Q(177,100); f=e=1
    for i in range(1,12):
        f*=x/i
        e+=f
    assert e>Q(5829,1000)
    assert Q(56,100)*x < Q(995,1000)
    assert (2*Q(56,100)+Q(4,100))*Q(176,100) > Q(203,100)
    assert 2*Q(25,100)*Q(176,100)-Q(8,100)*x > Q(70,100)
    assert 2*Q(1999,1000)/2>1


def bonferroni():
    count=0
    for a in range(33):
        for r in range(a+1):
            partial=0
            for j in range(1,34):
                partial+=(-1)**(j-1)*comb(a-r,j-1)
                assert abs(partial-(a==r))<=comb(a-r,j)
                assert comb(a,r)*comb(a-r,j)==comb(r+j,r)*comb(a,r+j)
                count+=1
    return count


def arrays():
    # Exhaust every binary m-by-m matrix for m<=4, not only physical arrays.
    count=good=0
    for m in range(1,5):
        d=range(m)
        for mask in range(1<<(m*m)):
            def edge(i,j):
                return 1 & (mask >> ((i%m)*m+j%m))
            full=any(all(edge(i,i+b) for i in d) for b in d)
            starts=[]
            rebuilt=0
            for i,j in product(d,d):
                if not edge(i,j) or edge(i-1,j-1):
                    continue
                k=1
                while edge(i+k,j+k):
                    k+=1
                    assert k<m
                starts.append((i,j,k))
                for a in range(k):
                    bit=1<<(((i+a)%m)*m+(j+a)%m)
                    assert not (bit&rebuilt)
                    rebuilt|=bit
            assert (rebuilt==mask)==(not full)
            assert all((rebuilt&(1<<(i*m+j)))==0 or edge(i,j) for i,j in product(d,d))
            assert sum(k for i,j,k in starts)==rebuilt.bit_count()
            count+=1
            good+=not full
    return count,good


if __name__=="__main__":
    contraction()
    count,good=arrays()
    assert count==66066 and good==sum((2**m-1)**m for m in range(1,5))
    print("weighted-Wiener and clustering parameters PASS")
    print("binary arrays:",count," reconstructed exactly:",good)
    print("Bonferroni triples:",bonferroni())
