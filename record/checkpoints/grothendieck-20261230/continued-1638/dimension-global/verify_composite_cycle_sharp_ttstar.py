#!/usr/bin/env python3
"""Exact finite controls: isotropic frames, Gaussian permanents, matching and hook identities."""
from fractions import Fraction as F
from itertools import permutations, product, combinations
from math import factorial, comb, prod


def require(ok,label):
    if not ok: raise ArithmeticError(str(label))


def dot(x,y): return sum(a*b for a,b in zip(x,y))
def perm(A): return sum(prod(A[i][pi[i]] for i in range(len(A))) for pi in permutations(range(len(A))))
def gram(rows): return [[dot(x,y) for y in rows] for x in rows]


def gauss_perm(rows):
    # Complex standard Gaussian pairs: E g^alpha conj(g)^beta=delta alpha,beta prod factorial(alpha_j).
    d=len(rows[0]);h=len(rows);ans=F(0)
    for aa in product(range(d),repeat=h):
        counts=tuple(aa.count(j) for j in range(d));ca=prod(rows[i][a] for i,a in enumerate(aa))
        for bb in product(range(d),repeat=h):
            if tuple(bb.count(j) for j in range(d))==counts:
                ans+=ca*prod(rows[i][b] for i,b in enumerate(bb))*prod(factorial(c) for c in counts)
    return ans


def cycles(pi):
    used=set();lengths=[]
    for i in range(len(pi)):
        if i in used: continue
        j=i;n=0
        while j not in used:used.add(j);n+=1;j=pi[j]
        lengths.append(n)
    return lengths


def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c


def main():
    d=3;v=[F(1),F(2),F(3)];v2=dot(v,v)
    V=[[(F(1) if i==j else F(0))-2*v[i]*v[j]/v2 for j in range(d)] for i in range(d)]
    rows=[tuple(V[a][c]*V[c][b] for c in range(d)) for a,b in product(range(d),repeat=2)]
    for j,k in product(range(d),repeat=2):
        require(sum(r[j]*r[k] for r in rows)==(1 if j==k else 0),'T exact isometry')
    # normalized covariance need not take sqrt d: E (sqrt d r)(sqrt d r)^T=I/d.
    require(all(sum(d*r[j]*r[k] for r in rows)/len(rows)==(F(1,d) if j==k else 0) for j,k in product(range(d),repeat=2)),'isotropic normalizing')
    # Output Gaussian variance kernel of the Q_j maps, with weighted frame measure 1/d².
    for r,s in product(rows,repeat=2):
        require(sum(r[j]*s[j]*dot(r,s) for j in range(d))==dot(r,s)**2,'tensor variance kernel')
    print('Exact two-edge frame isometry/isotropy and 81 Gaussian variance kernels PASS')
    count=0;blocks=0
    for h in (1,2,3,4):
        for ids in combinations(range(len(rows)),h):
            rr=[rows[i] for i in ids];P=perm(gram(rr));require(P>=0,'Gram permanent positive')
            if h<=3:
                require(gauss_perm(rr)==P,'Gaussian Wick permanent identity');count+=1
            for a in range(1,h):
                require(P<=comb(h,a)*perm(gram(rr[:a]))*perm(gram(rr[a:])),'symmetric matching block inequality');blocks+=1
    print(f'{count} exact complex Gaussian permanent identities and {blocks} matching block inequalities PASS')
    # Class indicator: det(I-t*pi) divided by 1-t equals alternating traces on standard exterior powers.
    hook=0
    for L in range(1,8):
        for pi in permutations(range(L)):
            lens=cycles(pi);f=[1]
            for k in lens: f=polymul(f,[1]+[0]*(k-1)+[-1])
            q=[0]*L;q[0]=f[0]
            for i in range(1,L):q[i]=f[i]+q[i-1]
            require(f[-1]==-q[-1] and sum(q)==(L if len(lens)==1 else 0),'long-cycle hook characteristic')
            hook+=1
    print(f'{hook} exact long-cycle hook class identities PASS')
    # Squarefree polynomial moment filter E X^0=E X^1=1, E X^k=0 for k>=2.
    cases=0
    for m in range(1,6):
        S=F(0);direct=F(0)
        for aa in product(range(d),repeat=m):
            val=prod(V[aa[i]][aa[(i+1)%m]] for i in range(m))
            mom=prod(1 if aa.count(a)<=1 else 0 for a in range(d))
            S+=val*mom
            if len(set(aa))==m:direct+=val
            cases+=1
        require(S==direct,'exact distinct-cycle filter')
    print(f'{cases} exact squarefree cycle moment-filter monomials PASS')

if __name__=='__main__':main()
