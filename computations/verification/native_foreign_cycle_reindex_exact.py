#!/usr/bin/env python3
"""Exact abstract positive-gap composition and four-width replay.
No physical eigenphase, trace-log eligibility, or asymptotic estimate is tested.
All arithmetic is integral or rational, with fixed finite ranges k<=6 (one
charge) and k<=5 (two charges). These identities support the analytic proof.
"""

def require(x):
    if not x:
        raise AssertionError("exact reindex identity failed")

def replay_1():
    from itertools import product

    def compositions(s,n):
        if n==1:
            if s>0:
                yield (s,)
        else:
            for i in range(1,s-n+2):
                for rest in compositions(s-i,n-1):
                    yield (i,*rest)

    def change(x,i,d):
        y=list(x)
        y[i]+=d
        return tuple(y)

    def key(rows):
        return tuple(rows)

    def delta(x,y,u,l,f,r):
        n=max(u+l)+1
        d=[int(i==f)*r for i in range(n)]
        for i,a in zip(u,x): d[i]+=a
        for i,b in zip(l,y): d[i]-=b
        return key(d)

    count=[0,0,0]
    for k in range(3,7):
      for ids in product(range(3),repeat=k):
        if set(ids)!={0,1,2}: continue
        for p in range(1,k):
          u,l=ids[:p],ids[p:]
          for f in set(u):
            m=k+2
            a={(x,y) for x in compositions(m,len(u)) for y in compositions(m,len(l))}
            b={(x,y) for x in compositions(m,len(u)) for y in compositions(m+1,len(l))}
            if f in l:
              j=l.index(f)
              ab={(x,change(y,j,1)) for x,y in a}
              require(ab=={(x,y) for x,y in b if y[j]>=2})
              for x,y in a: require(delta(x,y,u,l,f,0)==delta(x,change(y,j,1),u,l,f,1))
              count[0]+=1
            elif set(u)&set(l):
              d=min(set(u)&set(l))
              i,j,h=u.index(f),u.index(d),l.index(d)
              ab={(change(change(x,i,-1),j,1),change(y,h,1)) for x,y in a if x[i]>=2}
              require(ab=={(x,y) for x,y in b if x[j]>=2 and y[h]>=2})
              for x,y in a:
                if x[i]>=2:
                  require(delta(x,y,u,l,f,0)==delta(change(change(x,i,-1),j,1),change(y,h,1),u,l,f,1))
              count[1]+=1
            else:
              i=u.index(f)
              bb={(change(x,i,1),y) for x,y in b}
              aplus={(x,y) for x in compositions(m+1,len(u)) for y in compositions(m+1,len(l)) if x[i]>=2}
              require(bb==aplus)
              for x,y in b: require(delta(x,y,u,l,f,1)==delta(change(x,i,1),y,u,l,f,0))
              count[2]+=1
    print("PASS: exact abstract colored composition reindexings",count,"total",sum(count))

def replay_2():
    from itertools import product
    from fractions import Fraction

    def C(s, minima):
        if len(minima)==1:
            if s>=minima[0]:
                yield (s,)
        else:
            for i in range(minima[0],s-sum(minima[1:])+1):
                for rest in C(s-i,minima[1:]):
                    yield (i,*rest)

    def W(m):
        return Fraction((m*m-11*m+17),13) if 4<=m<=11 else 0

    def f(x,y,u,l):
        ds=[0,0,0]
        for i,a in zip(u,x): ds[i]+=a
        for i,b in zip(l,y): ds[i]-=b
        return Fraction((17*ds[0]+5*ds[1]**2-3*ds[2]+1)**2,7+ds[0]**2)

    n=0
    for k in range(3,6):
      for ids in product(range(3),repeat=k):
        if set(ids)!={0,1,2}: continue
        for p in range(1,k):
          u,l=ids[:p],ids[p:]
          for i,j in product(range(len(u)),range(len(l))):
            if u[i]!=l[j]: continue
            direct=core=boundary=0
            for r_u,r_l in product(range(2),repeat=2):
              for M in range(4,12):
                K=M+r_u+r_l-1
                for x in C(M+r_u,(1,)*len(u)):
                  for y in C(M+r_l,(1,)*len(l)):
                    a=x[:i]+(x[i]-(1-r_l),)+x[i+1:]
                    b=y[:j]+(y[j]-(1-r_u),)+y[j+1:]
                    require(sum(a)==sum(b)==K and a[i]>=r_l and b[j]>=r_u)
                    t=(-1)**(r_u+r_l)*W(M)*f(a,b,u,l)
                    direct+=t
                    if a[i]==0 or b[j]==0: boundary+=t
            for K in range(3,13):
              for a in C(K,(1,)*len(u)):
                for b in C(K,(1,)*len(l)):
                  core+=(W(K+1)-2*W(K)+W(K-1))*f(a,b,u,l)
            require(direct-boundary==core)
            n+=1
    print("PASS: exact abstract same-source four-width identities",n)

if __name__ == "__main__":
    replay_1()
    replay_2()
