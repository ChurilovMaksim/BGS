"""Finite exact ring and rational checks for the TRACE-2071 clock addendum."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')


def main():
    from functools import cache
    from fractions import Fraction as F
    from itertools import combinations
    from math import prod

    def divmod_poly(v, f):
        a=v[:]; q=[0]*max(1,len(a)-len(f)+1)
        while len(a)>=len(f):
            c=a[-1]; h=len(a)-len(f); q[h]=c
            for i, x in enumerate(f): a[h+i]-=c*x
            while a and not a[-1]: a.pop()
        return q,a
    @cache
    def cyclo(n):
        a=[-1]+[0]*(n-1)+[1]
        for k in range(1,n):
            if n%k==0:
                a,r=divmod_poly(a,cyclo(k)); assert not r
        return a
    slots=0
    for M in range(2,20):
        for d,q in ((2,1),(3,1),(5,2)):
            mod=M*d; w=[0]*mod; w[0]=-M*M
            for j in range(M):
                for a in range(M):
                    for b in range(M): w[((q-d*j)*(a-b))%mod]+=1
            assert not divmod_poly(w,cyclo(mod))[1]; slots+=1
    grid=[F(k,5) for k in (-4,-3,-2,-1,0,1,2,3,4)]
    tests=0
    for n in range(2,7):
        for old in combinations(grid,n):
            for u in set(grid)-set(old):
                def stere(t): return (2*t/(1-t*t),(1+t*t)/(1-t*t))
                def chord(t,s):
                    x,a=stere(t); y,b=stere(s); return 2*abs(x-y)/(a*b)
                L=[prod(chord(u,k)/chord(j,k) for k in old if k!=j) for j in old]
                ri=sum(t<u for t in old)%n; li=(ri-1)%n
                assert L[li]+L[ri]>1 and sum(x*x for x in L)>F(1,2)
                tests+=1
    print(f'PASS: exact cyclotomic Parseval and hence p*=1/2 at {slots} clock insertions; {tests} exact rational bracketing-cardinal tests including wrap.')

if __name__ == '__main__':
    main()
