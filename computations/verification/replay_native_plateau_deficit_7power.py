"""Finite exact checks for the post-Heisenberg bounded witness."""
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd
def req(b):
    if not b:
        raise ArithmeticError
def weight(t):
    return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
@lru_cache(None)
def exp_lower(a, n=128):
    term=total=Q(1)
    for k in range(1,n):
        term*=Q(a,k)
        total+=term
    return total
mean=2*16*Q(1,4)*Q(1,3)
req(mean==Q(8,3))
maxerr=Q(0)
checks=0
for N in range(3,256,2):
    weights={m:weight(Q(m,N)) for m in range(1,2*N)}
    req(all(N<m<2*N and m%N for m,w in weights.items() if w))
    for k in range(2,min(N,16)+1):
        # Test literal ordered root-difference multiplicities against
        # exact Fourier energy for a cluster and a k-fold root grid.
        d=gcd(k,N)
        direct=[0]*N
        # difference of j,l is uniform on Z/N, so one sum over the gap
        for j in range(N):
            direct[(j*k)%N]+=N
        req(all(c==(N*d if j%d==0 else 0) for j,c in enumerate(direct)))
        direct_energy=sum(w for m,w in weights.items() if (m*k)%N==0)
        exact_energy=sum(w for m,w in weights.items() if m%(N//d)==0)
        req(direct_energy==exact_energy)
        checks+=1
    V=sum(weights.values())/N
    r=1 if N%4==3 else -1
    req(V==mean-Q(32,3*N*N)-Q(8*r,N**3))
    checks+=1
    if N>=101:
        maxerr=max(maxerr,abs(V-mean))
for delta in [Q(1,2**k) for k in range(65)]+[Q(8,3),Q(1,1000)]:
    a=9
    while 2*(a+1)*4>=delta*exp_lower(a-7):
        a+=1
    # pi²>9; using radius 512a/(9delta) is sufficient.
    R=512*a/(9*delta)
    req(128*a/(9*R)==delta/4)
    checks+=1
print("exact finite checks",checks,"largest tested quadrature error N>=101",maxerr)
def matmul(x,y,n):
    return tuple(tuple(sum(x[i][k]*y[k][j] for k in range(2))%n
                       for j in range(2)) for i in range(2))
I=((1,0),(0,1))
L=((3,-4),(-2,3))
req(matmul(matmul(L,L,49),L,49)==((1,7),(28,1)))
bare_checks=0
for n in range(1,9):
    N=7**n
    vals={}
    for j in range(n):
        d=7**(j+1)
        if j<=4:
            lo,hi=(5*d+11)//12,7*d//12
            vals[j]=sum(weight(Q(3*k,d)) for k in range(lo,hi+1)
                        if j==0 or k%7)/49**j
    req(vals[0]==Q(32,49))
    if n>=2:
        req(vals[1]==Q(14496,16807))
    if n<=4:
        # The complete normalized trace band from L^m modulo N,
        # independent of the exact p-adic shell formula.
        X=I
        v=Q(0)
        for m in range(1,(7*N)//4+1):
            X=matmul(X,L,N)
            K=tuple((X[i][j]-I[i][j])%N for i in range(2) for j in range(2))
            fixed=gcd(N,*K)**2
            q=m//3
            val=gcd(N,7*q)**2 if m%3==0 else 1
            req(fixed==val)
            v+=weight(Q(m,N))*Q(fixed,N*N)
            bare_checks+=1
        req(v-sum(vals.values())>=0)
        req(v-sum(vals.values())<=Q(8,N)+Q(16,N*N))
req(Q(32,49)+Q(14496,16807)+Q(199,441)+Q(8,343)+Q(16,343**2)<2)
req(Q(17,12)**2>2 and Q(17,12)+Q(7,300)<Q(3,2))
req(7**36<=10**31<7**37)
print('direct modular power checks',bare_checks)
def exp_upper(x,n=20):
    term=total=Q(1)
    for k in range(1,n):
        term*=x/k
        total+=term
    term*=x/n
    return total+term/(1-x/(n+1))
req(exp_upper(Q(1001,1000))<Q(11,4))
req(exp_lower(6,64)>280)
req(Q(192,9*343**2)<Q(1,1000))
req(Q(8,3)-Q(32,3*343**2)-Q(8,343**3)>Q(53,20))
req(Q(1664,2000*9)<Q(1,10) and Q(1,5*169)==Q(1,845))
print('exact finite CUE clipping constants verified')
req(Q(79,50)**2*29<81 and 2*Q(79,50)*9<30)
req((7*49)//12+1==29)
req(Q(7,4)<Q(4,3)**2 and 20*Q(7,3)<47)
req(vals[2]==Q(30809888,282475249))
tail_3=16*(Q(7,6)*Q(1,294)+Q(1,115248))
req(Q(32,49)+Q(14496,16807)+vals[2]+tail_3+Q(8,343)+Q(16,343**2)<Q(16,9))
upper=Q(57,10000)
req(Q(7**92,10**80)<upper and 24*upper+47*upper**2<Q(1,6))
print('exact chronological constants verified')
for n in range(3,6):
    N=7**n
    orbit=lambda s: ((-4*s[1]+3*s[0])%N,(-2*s[0]+3*s[1])%N)
    def visits(b):
        z=(0,b%N); initial=z; result={z}
        z=orbit(z)
        while z!=initial and z not in result:
            result.add(z)
            z=orbit(z)
        req(z==initial and len(result)==3*N//49)
        return result
    req(visits(7).isdisjoint(visits(-7)))
    req({(a,b) for a in range(-1,2) for b in range(-9,10)
         if (a*a-2*b*b+98)%N==0}=={(0,-7),(0,7)})
req(2*Q(9,20)**2*Q(49,3)==Q(1323,200))
print('exact dominant-orbit lower bound controls verified')
