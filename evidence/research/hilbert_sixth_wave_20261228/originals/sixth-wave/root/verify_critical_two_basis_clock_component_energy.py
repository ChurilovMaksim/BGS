#!/usr/bin/env python3
"""Finite constituent checks of actual-image conditioning and critical clock counts.
No native W6 oscillatory sum or asymptotic Hellinger estimate is simulated.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from collections import Counter, defaultdict
from math import gcd,lcm

I=((1,0),(0,1));L=((3,-4),(-2,3));Linv=((3,4),(2,3))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powL(m):
    z=I
    for _ in range(abs(m)): z=mm(z,L if m>=0 else Linv)
    return z
def minusI(A):return tuple(tuple(A[i][j]-(i==j) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,q):return tuple(sum(A[i][j]*x[j] for j in range(2))%q for i in range(2))
def plus(x,y,q):return tuple((a+b)%q for a,b in zip(x,y))
def scale(c,x,q):return tuple(c*a%q for a in x)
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

def dated_image(c1,t1,c2,t2,x,q):
    return scale(c1,mv(powL(t1),x,q),q)+scale(c2,mv(powL(t2),x,q),q)
def native_preimage():
    cases=nontrivial=controls=0
    for m in range(1,5):
      for ns in [(),(1,),(2,),(3,),(1,2),(1,3),(2,3)]:
        q=lcm(*(abs(det(minusI(powL(i)))) for i in (m,*ns)))
        G=roots(m,q);R=[roots(n,q) for n in ns]
        Q=I
        for n in ns:Q=mm(Q,minusI(powL(gcd(m,n))))
        for external in [((1,2,0,0),(0,0,1,-1)),((2,0,3,-2),(1,3,-1,2))]:
          B={(0,0,0,0)}
          for i,Ri in enumerate(R):B={plus(a,dated_image(*external[i],x,q),q) for a in B for x in Ri}
          for C in [(1,0,0,0),(1,2,1,-2),(2,-3,0,0),(0,0,3,2),(2,1,3,-1),(2,4,4,-3),(-3,-2,4,5)]:
            c=C[0] or C[2]
            K={x for x in G if dated_image(*C,x,q) in B}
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
    # Ambient cyclic coordinate module (Z/q)^2; condition on ACTUAL other
    # column images, often much smaller than the full other carrier square.
    for q in range(2,15):
      ds=[d for d in range(1,q+1) if q%d==0]
      for d,b1,b2 in product(ds,repeat=3):
        for C,Bcols in [((1,0),((1,1),(0,1))),((2,0),((2,2),(1,0))),((2,4),((1,0),(-2,1))),((1,3),((2,1),(1,4))),((3,-1),((0,1),(0,2))),((0,3),((1,1),(1,1))),((-2,5),((0,2),(3,0)))]:
          B={tuple((Bcols[0][i]*(q//b1)*x+Bcols[1][i]*(q//b2)*y)%q for i in range(2)) for x in range(b1) for y in range(b2)}
          K={x for x in range(d) if tuple(c*(q//d)*x%q for c in C) in B}
          byB=defaultdict(Counter)
          for u,v in product(range(q),repeat=2):
             sig=tuple((u*cc[0]+v*cc[1])%b for cc,b in zip(Bcols,(b1,b2)))
             byB[sig][(u*C[0]+v*C[1])%d]+=1
          for _,ct in byB.items():
            base=next(iter(ct));want={k for k in range(d) if all((k-base)*x%d==0 for x in K)}
            assert set(ct)==want and len(set(ct.values()))==1
            assert len(ct)*len(K)==d
            for x in range(d):
                exps=Counter((k*x)%d for k in ct)
                if x in K: assert len(exps)==1 and next(iter(exps))==base*x%d
                else:
                    assert len(exps)>1 and len(set(exps.values()))==1
                    ex=sorted(exps);step=d//len(ex)
                    assert all((z-ex[0])%step==0 for z in ex)
                norm+=1
            cases+=1;nontrivial+=1<len(K)<d
    return cases,nontrivial,norm

def clock_controls():
    ratio=large=margin=0
    for n,m,A,B,C,D in product(range(1,20),range(1,20),range(1,6),range(1,4),range(1,6),range(1,4)):
        if A*n%B or C*m%D:continue
        assert gcd(A*n//B,C*m//D)<=A*C*gcd(n,m)
        ratio+=1
    for N in (8,12,16):
      for k in (2,3,4):
        clocks=list(product(range(1,N+1),repeat=k))
        for D in range(1,N+1):
            pairs=sum(1 for m,n in product(range(1,N+1),repeat=2) if gcd(m,n)>D)
            divisor_sum=sum((N//d)**2 for d in range(D+1,N+1))
            assert pairs<=divisor_sum
            count=sum(1 for ms in clocks if any(gcd(ms[a],ms[b])>D for a,b in combinations(range(k),2)))
            assert count<=k*(k-1)//2*divisor_sum*N**(k-2)
            large+=1
    for r in range(1,45):
      for s in range(2*r,4*r+2):
        for p in range(s//2+1):
          u=s-2*p;b=max(0,2*r-2*p)
          for q in range(u//2+1):
            assert q<=2*r
            assert q-p-b<=s//2-2*r
            assert p+q+(u-2*q)-s==-p-q
            margin+=1
    return ratio,large,margin

if __name__=='__main__':
    print('Native dated-image preimages / nontrivial / exact order annihilations:',native_preimage())
    print('Exact uniform conditional fibres / proper nontrivial / orthogonality:',conditional_fibres())
    print('Rational-ratio gcd / cross-gcd count / primitive partition exponent:',clock_controls())
    print('PASS: all finite controls, no native asymptotic phase simulation.')
