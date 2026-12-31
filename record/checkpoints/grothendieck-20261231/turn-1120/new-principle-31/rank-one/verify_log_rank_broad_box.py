# Reuses the exact periodic orbit construction; no imports of the costly replay
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from math import sqrt,pi
mp.mp.dps=90
rng=np.random.default_rng(42)
L=((3,-4),(-2,3));T=((3,-2),(-4,3))
lam=mp.mpf(3)+2*mp.sqrt(2)
H=np.array([[1,1],[1,-1]],complex)/sqrt(2);I=np.eye(2,dtype=complex)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def powm(A,k):
    if k<0:A=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));k=-k
    B=((1,0),(0,1))
    for _ in range(k):B=mul(B,A)
    return B
def req(v,msg):
    if not v:raise RuntimeError(msg)
def periodic(M):
    m=2*M;A=powm(T,m);B=((A[0][0]-1,A[0][1]),(A[1][0],A[1][1]-1));v=mv(powm(T,M),(1,0));det=B[0][0]*B[1][1]-B[0][1]*B[1][0]
    p=(F(B[1][1]*v[0]-B[0][1]*v[1],det),F(-B[1][0]*v[0]+B[0][0]*v[1],det))
    return np.array([tuple(float(y%1) for y in mv(powm(T,j),p)) for j in range(m)])
def digits(l,R):
    J=int(mp.ceil(mp.log(2+R,lam)));ll=mv(powm(L,J),l)
    inv=1/lam;U=tuple((mv(L,ll)[i]-inv*ll[i])/(lam-inv) for i in range(2))
    rr=[];j=0
    while True:
        r=tuple(int(mp.nint(U[i]*lam**(-j))) for i in range(2));rr.append(r)
        if r==(0,0):break
        j+=1
        req(j<=4*J+20,'digit count')
    ds={}
    for k in range(len(rr)-1):
        a,b=rr[k],mv(L,rr[k+1]);ds[k-J]=tuple(a[i]-b[i] for i in range(2))
    ds[-J]=tuple(ds.get(-J,(0,0))[i]+ll[i]-rr[0][i] for i in range(2))
    total=[0,0]
    for k,d in ds.items():
        u=mv(powm(L,k),d);total=[total[i]+u[i] for i in range(2)]
        req(max(abs(a) for a in d)<=20,'bounded digit')
    req(tuple(total)==l,'exact digit sum')
    return ds
def word(x,ds):
    m=len(x);a=np.tile(I,(m,1,1))
    for k,d in sorted(ds.items()):
        if d==(0,0):continue
        for j in range(m):
            q,idx=divmod(j+k,m);U=H if q%2 else I
            a[j]=a[j]@U@np.diag([1,np.exp(2j*pi*(x[idx]@np.array(d)))])@U.conj().T
    return a
def err(A,B):return max(np.linalg.norm(a-b,2) for a,b in zip(A,B))
total=0
for M in (3,5,8):
    m=2*M;x=periodic(M);i=int(np.argmax(np.sin(pi*x[M])**2));R=int(100*lam**m)
    # sampled uniform full box, actual canonical words
    for _ in range(3):
        v=rng.normal(size=(m,2))+1j*rng.normal(size=(m,2));v/=np.linalg.norm(v)
        av=0
        for _ in range(120):
            l=tuple(map(int,rng.integers(-R,R+1,size=2)))
            W=word(x,digits(l,R));av+=2*(1-abs(np.vdot(v,np.einsum('kij,kj->ki',W,v))))
        av/=120;req(av>.02,'uniform box gap sample')
    # arbitrary base canonical word + digital noise vs independently canonical target
    worst=0
    for _ in range(30):
        l0=tuple(map(int,rng.integers(-R//2,R//2+1,size=2)));d=digits(l0,R);ll=list(l0)
        for k in range(-m,m):
            bit=int(rng.integers(0,2));e=(bit if i==0 else 0,bit if i==1 else 0);d[k]=tuple(d.get(k,(0,0))[j]+e[j] for j in range(2));z=mv(powm(L,k),e);ll=[ll[j]+z[j] for j in range(2)]
        req(max(abs(v) for v in ll)<=R,'noise support')
        e=err(word(x,d),word(x,digits(tuple(ll),R)));worst=max(worst,e)
        req(e<1000*m*float(lam**(-M))+1e-10,'canonical consistency')
        total+=1
    print('M',M,'uniform sampled defect',av,'canonical noise error',worst)
print('full broad box/canonical noise controls PASS',total)
