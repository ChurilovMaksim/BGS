"""Exact finite guard for visit shells and root-free short-return exclusions."""
from collections import defaultdict
from itertools import product
from math import comb

def require(test,label):
    if not test: raise ArithmeticError(label)

def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def zero(n): return [[0]*n for _ in range(n)]
def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def add(A,B): return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def tr(A): return sum(row[i] for i,row in enumerate(A))
def rotation(n,i,j):
    A=[[5*x for x in row] for row in eye(n)]
    A[i][i]=A[j][j]=3
    A[i][j]=-4; A[j][i]=4
    return A

def check_shells(n,d,M):
    A=eye(n)
    for i in range(n-1): A=mul(rotation(n,i,i+1),A)
    A=mul(rotation(n,0,n-1),A)
    P=eye(n)
    for i in range(d,n):P[i][i]=0
    Q=eye(n)
    for i in range(d):Q[i][i]=0
    PA,QA=mul(P,A),mul(Q,A)
    Aprev=eye(n)
    F=[zero(n)]
    for m in range(1,M+1):
        F.append(mul(mul(PA,Aprev),P))
        Aprev=mul(Aprev,QA)
    allchecks=0
    for radius in (0,1,2,3):
        Fp=[F[j] if j>radius else zero(n) for j in range(M+1)]
        powers=[[eye(n)]+[zero(n) for _ in range(M)]]
        for k in range(1,M+1):
            nxt=[zero(n) for _ in range(M+1)]
            for m in range(k,M+1):
                for j in range(radius+1,m-k+2):
                    nxt[m]=add(nxt[m],mul(Fp[j],powers[k-1][m-j]))
            powers.append(nxt)
        no_visits=eye(n)
        for m in range(1,M+1):
            sums=defaultdict(int)
            for x in product(range(n),repeat=m):
                hits=[i for i in range(m) if x[i]<d]
                k=len(hits)
                if k:
                    gaps=[hits[i+1]-hits[i] for i in range(k-1)]+[m+hits[0]-hits[-1]]
                    if min(gaps)<=radius: continue
                a=1
                for i in range(m): a*=A[x[(i+1)%m]][x[i]]
                sums[k]+=a
            no_visits=mul(no_visits,QA)
            require(sums[0]==tr(no_visits),('zero visit',n,d,m,radius))
            for k in range(1,m+1):
                require(k*sums[k]==m*tr(powers[k][m]),('cyclic shell',n,d,m,k,radius))
                allchecks+=1
    return allchecks

def check_pinning():
    count=0
    for k in range(1,16):
        for p in range(1,k+1):
            require(p*comb(k,p)==k*comb(k-1,p-1),('count',k,p))
            count+=1
        for p in range(1,k+1):
            actual=sum(comb(a+p-2,p-2) if p>1 else int(a==0) for a in range(k-p+1))
            require(actual==comb(k-1,p-1),('weak compositions',k,p))
            count+=1
    return count

def check_weak_sites():
    count=0
    for n in range(9,400,2):
        cuts=tuple((2*j*n+7)//14 for j in range(7))
        require(len(set(cuts))==7,('distinct cuts',n))
        require(all(2*abs(7*x-j*n)<=7 for j,x in enumerate(cuts)),('nearest cuts',n))
        sizes=[b-a for a,b in zip(cuts,cuts[1:]+(n,))]
        require(max(sizes)-min(sizes)<=1 and sum(sizes)==n,('exact slabs',n))
        for L in range(1,5):
            support=[x for x in range(n) if min(
                [2*abs(7*x-j*n) for j in range(8)]
                + [7*abs(2*x-n)])<=14*L]
            require(len(support)<=8*(2*L+2),('weak support count',n,L))
            count+=1
    return count

if __name__=='__main__':
    total=sum(check_shells(n,d,m) for n,d,m in ((3,1,7),(3,2,7),(5,1,6),(5,2,6)))
    print('exact root-free cyclic and unfiltered visit identities',total)
    print('exact pinned multiplicity/composition identities',check_pinning())
    print('exact weak-cut support checks',check_weak_sites())
