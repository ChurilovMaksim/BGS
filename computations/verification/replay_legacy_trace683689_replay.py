if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from collections import Counter
from itertools import product
# Exact fourth-root motif correlation masses and plateau average.
motifs=([0,5,10,15],[0,5,8,13])
for motif,expected in zip(motifs,([4]*4,[8,4,0,4])):
    bins=Counter((3*(x-y))%12//3 for x in motif for y in motif)
    # e(3(x-y)/12) = i^(x-y)
    assert [bins[i] for i in range(4)]==expected
print('exact motif masses', [4]*4,[8,4,0,4])
# For each additive order 7^s and every lag, full cyclic correlation.
# Real part of e(a/7^s) averaged over powers of u has cyclotomic coefficient
# vector reducible via x^(6*7^(s-1))+...+1.
def red(vec,s):
    n=7**s; block=n//7; v=list(vec)
    for k in range(6*block,n):
        c=v[k]
        if c:
            for l in range(6):v[k-(6-l)*block]-=c
            v[k]=0
    return v[:6*block]
c=0
for s in range(1,5):
    n=7**s; d=next(i for i in range(3,n,7) if i*i%n==2)
    u=(3+2*d)%n; T=3*n//7
    powers=[pow(u,j,n) for j in range(T)]
    assert len(set(powers))==T
    assert set(powers)=={i for i in range(n) if i%7 in (1,2,4)}
    for h in range(T):
        a=(powers[h]-1)%n
        v=[0]*n
        for p in powers:
            v[a*p%n]+=1;v[-a*p%n]+=1
        r=red(v,s)
        expected=2*T if a==0 else -T//3 if a%(n//7)==0 else 0
        assert r[0]==expected and not any(r[1:]),(s,h,r[:10],expected)
        c+=1
print('exact split correlations',c)
# Direct cyclic Fejer covariance and each real quadrature.
c=0
for T in range(2,10):
    ys=[(F((j*j+3*j)%7-3),F((j*j*j)%5-2)) for j in range(T)]
    for H in range(2,T+1):
        for k,l in product(range(2),repeat=2):
            mean_k=sum(y[k] for y in ys)/T;mean_l=sum(y[l] for y in ys)/T
            diag=sum(y[k]*y[l] for y in ys)/T
            short=[tuple(sum(ys[(j+r)%T][i] for r in range(H))/H for i in range(2)) for j in range(T)]
            var=sum((y[k]-mean_k)*(y[l]-mean_l) for y in short)/T
            p=sum(F(H-h,H*H*T)*sum(ys[(j+h)%T][k]*ys[j][l]+ys[(j+h)%T][l]*ys[j][k] for j in range(T)) for h in range(1,H))
            assert p==mean_k*mean_l+var-diag/H
            c+=1
print('exact real Fejer matrix entries',c)
# Scalar retuning derivative Gram for roots {1,i,-1,-i}, exact.
a,b=F(5,7),F(-2,3)
z=[(1,0),(0,1),(-1,0),(0,-1)]
th=[2*(b*x-a*y) for x,y in z]
assert sum(-y*t/4 for (x,y),t in zip(z,th))==a
assert sum(x*t/4 for (x,y),t in zip(z,th))==b
print('exact isotropic first derivative and chordal cost')
# Two-unitary spectral coupling C2 on diagonal and rotated 2x blocks: rational rotations, roots ±1,±i.
# Use real quadratic norm exactly via rational complex components.
from itertools import permutations
c=0
for a in permutations(z):
 for b in permutations(z):
    P=[[F(9,25),F(16,25),0,0],[F(16,25),F(9,25),0,0],[0,0,F(1),0],[0,0,0,F(1)]]
    left=1+1-2*sum(P[i][j]*(a[i][0]*b[j][0]+a[i][1]*b[j][1]) for i,j in product(range(4),repeat=2))/4
    right=sum(P[i][j]*((a[i][0]-b[j][0])**2+(a[i][1]-b[j][1])**2) for i,j in product(range(4),repeat=2))/4
    assert left==right;c+=1
print('exact coupling identity',c)
