"""Exact replay of the multiset collision and orbit comparison.

The n=5, r=4 example tests the combinatorics in a dense collision regime;
the n=64, r=2 example also obeys n>=16r^2. All arithmetic is integral.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd



def householder(u):
    n=len(u)
    I=range(n)
    d=sum(i*i for i in u)
    H=[[d*int(x==y)-2*u[x]*u[y] for y in I] for x in I]
    for x,y in product(I,repeat=2):
        assert sum(H[x][z]*H[y][z] for z in I)==d*d*int(x==y)
    W=[[sum(H[z][x]**2*H[z][y]**2 for z in I) for y in I] for x in I]
    D=d**4
    assert all(sum(row)==D for row in W)
    return W,D


def masks():
    n,r=5,4
    I=range(n)
    W,B=householder((1,1,1,1,2))
    def mass(S):
        return sum(W[x][y] for x in S for y in S if x!=y)
    a=F(mass(I),B*(n-1))
    def change(i,k,x):
        return i[:k]+(x,)+i[k+1:]
    entries=[]
    selected={}
    column=defaultdict(int)
    statistics=defaultdict(list)
    full=defaultdict(int)
    rejected=0
    for i in product(I,repeat=r):
        S=set(i)
        label={x:h for h,x in enumerate(dict.fromkeys(i))}
        y=next((t for t in i if i.count(t)>=2),None)
        D=i.count(y)
        for j in sorted(set(permutations(i))):
            entries.append((i,j))
            # A generic integer test on ordered, not necessarily symmetric,
            # balanced pairs. Construct every L(E_xy) directly on the basis.
            q=sum((1+t)*3**t*(1+p)*(2+j[t]) for t,p in enumerate(i))
            for pos in range(r):
                for x in I:
                    if x!=i[pos]:
                        full[x,i[pos],change(i,pos,x),j]+=q
                    if x!=j[pos]:
                        full[j[pos],x,i,change(j,pos,x)]-=q
            if not D:continue
            assert D>=2 and i.count(y)==j.count(y)
            vacant=sum(W[x][y] for x in I if x not in S)
            shape=tuple(label[t] for t in i+j)
            statistics[shape].append((len(S),mass(S),vacant))
            if mass(S)>B:
                rejected+=1
                continue
            for x in I:
                if x in S:continue
                for pos in range(r):
                    if i[pos]!=y:continue
                    ii=change(i,pos,x)
                    out=(x,y,ii,j)
                    assert out not in selected
                    assert ii.count(x)==1 and change(ii,ii.index(x),y)==i
                    C=[]
                    for h in range(r):
                        if j[h]!=y:continue
                        jj=change(j,h,x)
                        assert jj.count(x)==1 and y in jj
                        assert sorted(ii)==sorted(jj)
                        assert mass(set(ii))<=3*B
                        key=(x,y,ii,jj)
                        column[key]+=1
                        assert column[key]==1
                        C.append((ii,jj))
                    assert len(C)==D
                    selected[out]=((i,j),C,D)
    assert rejected>0 and len(selected)>0
    def vector(i,j):return sum((1+t)*3**t*(1+p)*(2+j[t]) for t,p in enumerate(i))
    L=R=C=F(0)
    charged=defaultdict(int)
    for out,((i,j),col,d) in selected.items():
        x,y=out[:2]
        q=vector(i,j);p=sum(vector(ii,jj) for ii,jj in col)
        assert full[out]==q-p
        w=F(W[x][y],d)
        R+=w*q*q;C+=w*p*p;L+=w*(q-p)**2
        for ii,jj in col:charged[ii,jj]+=W[x][y]
    assert L<=sum(W[x][y]*q*q for (x,y,i,j),q in full.items())
    assert R<=B*sum(vector(i,j)**2 for i,j in entries)
    assert C<=sum(f*vector(i,j)**2 for (i,j),f in charged.items())
    for (i,j),f in charged.items():assert f<=mass(set(i))<=3*B
    for stats in statistics.values():
        k=stats[0][0]
        assert F(sum(t[1] for t in stats),B*len(stats))==F(k*(k-1),n)*a
        assert F(sum(t[2] for t in stats),B*len(stats))==F(n-k,n)*a
    print("C6-C9 balanced entries",len(entries),"selected",len(selected),
          "column preimages",len(column),"rejected",rejected,
          "collision pattern orbits",len(statistics))


def orbit64():
    n=64;r=2
    I=range(n)
    W,B=householder((1,)*n)
    # P=(1-4/n)I+(4/n)J/n, hence W^L=J/n+(15/16)^(2L)(I-J/n).
    L=32
    assert n>=16*r*r and 32*15**(2*L)<16**(2*L)
    assert all(F(W[x][y],B)==F(1,n)+F(225,256)*(int(x==y)-F(1,n))
               for x,y in product(I,repeat=2))
    C=n*16**(2*L)
    V=[[16**(2*L)+15**(2*L)*(n*int(x==y)-1) for y in I] for x in I]
    assert max(map(max,V))*4*r*r<=C
    # Mean-zero orbit vector, zero extension to the collision diagonal.
    f={(x,y):(x-y)*(3+x+y+x*y) for x,y in product(I,repeat=2)}
    assert sum(f.values())==0
    mass=sum(z*z for z in f.values())
    product_energy=vacant=boundary=swaps=old=0
    for x,y,z in product(I,repeat=3):
        for p,q,a,b in (((x,y),(z,y),x,z),((x,y),(x,z),y,z)):
            sq=(f[p]-f[q])**2
            term=V[a][b]*sq
            product_energy+=term
            if p[0]!=p[1] and q[0]!=q[1]:
                vacant+=term
                old+=W[a][b]*sq
            else:boundary+=term
        if z==x and x!=y:
            sq=(f[x,y]-f[y,x])**2
            swaps+=V[x][y]*sq
            old+=W[x][y]*sq
    assert vacant+boundary==product_energy
    # product_energy has twice the traditional 1/2 Dirichlet normalization.
    assert 2*product_energy>=3*C*mass
    assert 2*boundary<=C*mass
    assert 2*(vacant+swaps)>=C*mass
    assert (vacant+swaps)*B<=4*L*L*old*C
    print("C5 ordered injections",n*(n-1),"zero-extended tuples",n*n,
          "weighted birth moves",2*n**3)


def flat():
    # M7: on a fixed label X^(-b)Z^b, exponent in units of 1/(2n).
    counts=[0,0,0,0]
    for n in range(2,501):
        phases=sorted((b*(3*b+1-int(n%2==0)))%(2*n)
                      for b in range(n) if 3*b%n==0)
        assert len(phases)==gcd(n,3)
        if n%3:
            assert phases==[0]
            counts[1]+=1
        elif n%2:
            assert phases==[0,2*n//3,4*n//3]
            counts[0]+=1
        else:
            assert phases==[0,0,0]
            counts[3]+=1
    print("M7 dimensions by exact |Tr B^m|^2=0,1,2,3",counts)


if __name__=="__main__":
    masks()
    orbit64()
    flat()
