if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt
F=[0,1];L=[2,1]
for _ in range(150):F.append(F[-1]+F[-2]);L.append(L[-1]+L[-2])
x=[Q(L[n],F[n]) for n in range(1,101)]
assert len(set(x))==len(x)
assert min(x)==1 and max(x)==3
cnt=0
for m in range(1,75):
    for n in range(1,75):
        assert L[m]*F[n]+L[n]*F[m]==2*F[m+n]
        assert abs(L[m]*F[n]-L[n]*F[m])==2*F[abs(m-n)]
        if n>=m:assert 5*F[m]*F[n]==L[m+n]-(-1)**m*L[n-m]
        cnt+=1
print("exact Fibonacci/Lucas identities",cnt)
# exact bounded residue, track all contributing pair indices independently.
for N in [3,4,5,6,12,13,25,50,100]:
    S={sign*x[i]:i+1 for i in range(N) for sign in [-1,1]}
    D=Counter(a-b for a in S for b in S if a!=b)
    assert sum(z*z for z in D.values())==8*N*N-6*N+32
    assert {d:z for d,z in D.items() if z>2}=={Q(1):4,Q(-1):4,Q(2):3,Q(-2):3,Q(4):3,Q(-4):3}
    assert all(S[a]<=3 and S[b]<=3 for a in S for b in S if a!=b and D[a-b]>2)
print("exact Fibonacci ratio energy N=3,4,5,6,12,13,25,50,100; residue N12=1112")
# finite Cayley centered energy checks on prime-order subgroup designs, no extrapolation
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
cnt=0
for p in range(5,402,2):
    if not prime(p):continue
    for K in range(3,p,2):
        if (p-1)%K or not prime(K):continue
        h=next(i for i in range(2,p) if pow(i,K,p)==1)
        H={pow(h,i,p) for i in range(1,K)};A={(a+1)*pow(a-1,-1,p)%p for a in H};n=K-1
        assert len(A)==n and A=={(-a)%p for a in A}
        D=Counter((a-b)%p for a in A for b in A);E=sum(z*z for z in D.values())
        assert E>=n*n+n*(2*n-3) and p*E>=n**4 and p*E-n**4<=4*p*n*(p-n)
        if p>12**(K-1):assert E==3*n*n-3*n
        cnt+=1
print("exact Cayley energy finite controls",cnt)
p,K=461,23;h=next(i for i in range(2,p) if pow(i,K,p)==1)
A={(a+1)*pow(a-1,-1,p)%p for a in [pow(h,i,p) for i in range(1,K)]}
D=Counter((a-b)%p for a in A for b in A)
assert sum(z*z for d,z in D.items() if d)==1190 and (K-1)*(2*K-5)==902
print("below-cutoff nonuniform witness",p,K,1190-902)
# INFO001: verify exact block determinant and all algebraic constants for explicit rare phase pair, no full minimax claim
cnt=0
for den in range(16,42):
    for n in range(1,10):
        u=Q(1,den)
        for e0 in range(1,11):
            eta=Q(e0,10);e=eta**n;z=(1-eta)**n;q=u*e;s=1-u+u*z+q
            a=1-u+u*z;b=q;cc=u*(1-u)*e
            d=a*b-cc;r2=(a-b)**2+4*cc
            assert d==u*u*(eta*(1-eta))**n and r2>=(1-2*u)**2
            delta=4*cc/r2
            assert delta<=5*q and abs(delta-4*q)<=16*u*q
            # −log(1−delta)−delta ≤delta²/(2(1−delta))
            assert abs(delta-4*q)+delta**2/(2*(1-delta))<=35*u*q
            assert delta/(1-delta)<=8*q
            assert 1-u<=s<=1
            cnt+=1
print("explicit two-state pure-loss rational block/slope inequalities",cnt)
