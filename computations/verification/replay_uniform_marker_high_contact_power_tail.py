"""Exact finite controls for the uniform-marker high-contact power cutoff.

No floats, randomness, external packages or assert. The test checks only finite
marker/basis/cluster identities and rational constants, not physical asymptotics.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from collections import Counter

def ck(ok,label):
    if not ok: raise ArithmeticError(label)
def mm(A,B):
    C=list(zip(*B))
    return [[sum(x*y for x,y in zip(a,b)) for b in C] for a in A]
def ma(A,B): return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def dim(O,r,c):return [[O for _ in range(c)] for _ in range(r)]
def eye(n):return [[int(i==j) for j in range(n)] for i in range(n)]
def tr(A):return sum(a[i] for i,a in enumerate(A))
def sub(A,I,J):return [[A[i][j] for j in J] for i in I]
def hh(x):
    d=sum(z*z for z in x)
    return [[d*int(i==j)-2*u*v for j,v in enumerate(x)] for i,u in enumerate(x)],d
def prod_word(A,w):
    r=1
    for i,x in enumerate(w):r*=A[x][w[(i+1)%len(w)]]
    return r
def gaps(w,S):
    pos=[i for i,x in enumerate(w) if x in S]
    return [b-a for a,b in zip(pos,pos[1:]+[pos[0]+len(w)])] if pos else []
def keep_gap(g,J,k):
    if not g:return True
    long=[i for i,a in enumerate(g) if a>J]
    if not long:return False
    return all(b-a<=k for a,b in zip(long,long[1:]+[long[0]+len(g)]))
def polprod(A,B,M):
    C={}
    for (i,j),a in A.items():
        for (l,k),b in B.items():
            if i+l<=M:
                p=(i+l,j+k)
                X=mm(a,b)
                C[p]=ma(C[p],X) if p in C else X
    return C
def fixture(v,w,p,r,M):
    H,d=hh(v);Fh,e=hh(w)
    A=mm(H,Fh)
    n=len(A)
    G,h=hh(r)
    R=eye(n)
    for i in range(n): R[i][i]=h
    for i in range(len(r)):
        for j in range(len(r)):R[i][j]=G[i][j]
    ck(mm(R,list(zip(*R)))==[[h*h*z for z in row] for row in eye(n)],"exact rational basis rotation")
    B=mm(mm(R,A),list(zip(*R)))
    P=set(range(p)); Bright={0}; Dark=list(range(1,p)); Q=list(range(p,n))
    all_cases=list(product((1,2,3),repeat=2))
    direct={case:Counter() for case in all_cases}
    count=0
    magnitude=0
    for m in range(1,M+1):
        C=Counter(); D=Counter()
        for word in product(range(n),repeat=m):
            count+=1
            a=prod_word(A,word)
            b=prod_word(B,word)
            j=sum(x in P for x in word)
            C[j]+=a;D[j]+=b
            if Bright.intersection(word):continue
            g=gaps(word,set(Dark))
            for J,k in all_cases:
                if keep_gap(g,J,k):direct[J,k][m,len(g)]+=b
        ck(all(D[j]==h**(2*m)*C[j] for j in range(m+1)),"full marker polynomial before/after rotation")
        magnitude+=sum(x!=0 for x in C.values())
    CP=sub(B,Dark,Dark)
    E=sub(B,Dark,Q)
    Fd=sub(B,Q,Dark)
    D=sub(B,Q,Q)
    X=E
    ret={(1,1):CP}
    for j in range(2,M+1):
        ret[j,1]=mm(X,Fd)
        X=mm(X,D)
    qOnly=eye(len(Q))
    for m in range(1,M+1):
        qOnly=mm(qOnly,D)
        ck(all(direct[J,k][m,0]==tr(qOnly) for J,k in all_cases),"exact unchanged Q-only trace")
    L_count=0
    neg=0
    for J,k in all_cases:
        S={a:b for a,b in ret.items() if a[0]<=J}
        T={a:b for a,b in ret.items() if a[0]>J}
        A={(0,0):eye(len(Dark))}
        L={}
        for _ in range(k):
            for a,b in polprod(A,T,M).items():
                L[a]=ma(L[a],b) if a in L else b
            A=polprod(A,S,M)
        C={(0,0):eye(len(Dark))}
        total=Counter()
        for ell in range(1,M//(J+1)+1):
            C=polprod(C,L,M)
            for (m,j),b in C.items():
                ck(j<=k*ell and m>=(J+1)*ell,"termwise z/u degree budget")
                total[m,j]+=F(m*tr(b),ell)
        for m in range(1,M+1):
            for j in range(1,m+1):
                a=direct[J,k][m,j]
                ck(total[m,j]==a,"once-counted retained cyclic joint marker")
                if j>k*(m//(J+1)):ck(a==0,"hard retained degree")
                L_count+=1
                neg+=a<0
    return count,L_count,magnitude,neg
tests=[
    ((1,2,-1,1),(2,1,1,-2),3,(1,2,2),8),
    ((1,2,3,2),(2,-1,1,2),3,(1,1,2),8),
    ((1,-1,2,-1,2),(2,1,2,1,-2),3,(2,1,1),7),
]
out=[sum(xs) for xs in zip(*(fixture(*t) for t in tests))]
ck(out[3]>0,"nontrivial signed replay")
print("exact rooted words / joint kept shell checks / nonzero full marked coefficients / negative retained shells:",out)

# Exact one-sided constants in the asymptotic proof, not a finite-N conclusion.
def exp_partial(x,M):return sum(x**j/factorial(j) for j in range(M+1))
ck(exp_partial(F(53,10),20)>200,"log(200) < 5.3")
e2=exp_partial(F(2),12)+F(2**13,factorial(13))/(1-F(2,14))
ck(e2<8,"exp(2)<8")
ck(2*F(200,199)**2/(1-F(1,200**2))<3,"bright rank")
ck((32*F(22,7))**2*3<175**2,"arbitrary rank clock coefficient")
ck(4**2*224*625<1500**2,"damped clock L1")
ck(F(5,4)*F(5,3)*2<5,"relative-log op/nuclear guard")
ck(F(16)*2*F(1,4)*F(1,3)==F(8,3),"canonical area")
print("exact rational guards: log(200), exp(2), rank 3, rank-clock 175, damped clock 1500, relative inverse 5, area 8/3")
