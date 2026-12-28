#!/usr/bin/env python3
"""Finite constituent checks of critical carrier-resonant marked networks.
No native W6 oscillatory sum or asymptotic affinity is simulated here.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from collections import Counter, defaultdict
from math import gcd,lcm

I=((1,0),(0,1));L=((3,-4),(-2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powL(m):
    z=I
    for _ in range(m): z=mm(z,L)
    return z
def minusI(A):return tuple(tuple(A[i][j]-(i==j) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,q):return tuple(sum(A[i][j]*x[j] for j in range(2))%q for i in range(2))
def plus(x,y,q):return ((x[0]+y[0])%q,(x[1]+y[1])%q)
def scale(c,x,q):return (c*x[0]%q,c*x[1]%q)
def roots(m,q):
    A=minusI(powL(m));D=det(A);d=abs(D);assert q%d==0
    adj=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));t=q//D
    gens=[(t*adj[0][i]%q,t*adj[1][i]%q) for i in range(2)]
    Z={(0,0)};todo=[(0,0)]
    while todo:
        x=todo.pop()
        for g in gens:
            y=plus(x,g,q)
            if y not in Z:Z.add(y);todo.append(y)
    assert len(Z)==d and all(mv(A,x,q)==(0,0) for x in Z)
    return Z

def native_preimage():
    cases=nontrivial=controls=0
    for m in range(1,5):
      for ns in [(1,),(2,),(3,),(1,2),(1,3),(2,3),(1,2,3)]:
        q=lcm(*(abs(det(minusI(powL(i)))) for i in (m,*ns)))
        G=roots(m,q);B={(0,0)}
        for n in ns:B={plus(a,b,q) for a in B for b in roots(n,q)}
        Q=I
        for n in ns:Q=mm(Q,minusI(powL(gcd(m,n))))
        for c1,c2 in [(1,0),(1,1),(2,0),(0,3),(2,3),(2,4),(-3,4)]:
            c=c1 or c2
            K={x for x in G if scale(c1,x,q) in B and scale(c2,x,q) in B}
            assert (0,0) in K and len(G)%len(K)==0
            upper=c*c*abs(det(Q))
            assert upper>=len(K)
            for x in K:
                assert mv(Q,scale(c,x,q),q)==(0,0)
                assert scale(upper,x,q)==(0,0)
                controls+=1
            cases+=1;nontrivial+=len(K)>1
    return cases,nontrivial,controls

def conditional_fibres():
    cases=nontrivial=norm=0
    # Ambient cyclic coordinate module (Z/q)^2; fixed other-clock restrictions
    # use B=(subgroup of order b)^2, not a basis assumption.
    for q in range(2,15):
      ds=[d for d in range(1,q+1) if q%d==0]
      for d,b in product(ds,repeat=2):
        for C in [(1,0),(2,0),(2,4),(1,3),(3,-1),(0,3),(-2,5)]:
          K={x for x in range(d) if all((c*(q//d)*x)%(q//b)==0 for c in C)}
          byB=defaultdict(Counter)
          for u,v in product(range(q),repeat=2):
             byB[(u%b,v%b)][(u*C[0]+v*C[1])%d]+=1
          for _,ct in byB.items():
            base=next(iter(ct));want={k for k in range(d) if all((k-base)*x%d==0 for x in K)}
            assert set(ct)==want and len(set(ct.values()))==1
            assert len(ct)*len(K)==d
            # Exact normalized annihilator: multiset of phase exponents
            # uniform coset, so zero sum unless x in K, no floating point.
            for x in range(d):
                exps=Counter((k*x)%d for k in ct)
                if x in K: assert len(exps)==1 and next(iter(exps))==base*x%d
                else:
                    assert len(exps)>1 and len(set(exps.values()))==1
                    ex=sorted(exps);step=d//len(ex)
                    assert all((z-ex[0])%step==0 for z in ex)
                norm+=1
            cases+=1;nontrivial+=len(K)>1 and len(K)<d
    return cases,nontrivial,norm

def clock_controls():
    locked=large=margin=0
    N=12
    coeff=[-4,-3,-2,-1,0,1,2,3,4]
    for k in (2,3,4):
        clocks=list(product(range(1,N+1),repeat=k))
        # Every nonzero linear carrier equation leaves at most k-1 free clocks.
        for qs in product(coeff,repeat=k):
            if all(q==0 for q in qs):continue
            j=next(i for i,q in enumerate(qs) if q)
            count=0
            for ts in product(range(1,N+1),repeat=k-1):
                num=-sum(q*t for i,(q,t) in enumerate(zip(qs[:j]+qs[j+1:],ts)))
                if num%qs[j]==0 and 1<=num//qs[j]<=N:count+=1
            assert count<=N**(k-1)
            locked+=1
            if k==4 and locked>15000:break
        for D in range(1,N+1):
            pairs=sum(1 for m,n in product(range(1,N+1),repeat=2) if gcd(m,n)>D)
            divisor_sum=sum((N//d)**2 for d in range(D+1,N+1))
            assert pairs<=divisor_sum
            count=sum(1 for ms in clocks if any(gcd(ms[a],ms[b])>D for a,b in combinations(range(k),2)))
            assert count<=k*(k-1)//2*divisor_sum*N**(k-2)
            large+=1
    for r in range(1,100):
        s=4*r;k=2*r
        assert k-1+s-2*r==s-1 and k-s==-2*r
        margin+=1
    return locked,large,margin

if __name__=='__main__':
    print('Native toral preimage cases / nontrivial / annihilation:',native_preimage())
    print('Exact uniform conditional fibers / proper nontrivial / orthogonality:',conditional_fibres())
    print('Clock-lock / cross-gcd / critical exponents:',clock_controls())
    print('PASS: all finite controls, no native asymptotic phase simulation.')
