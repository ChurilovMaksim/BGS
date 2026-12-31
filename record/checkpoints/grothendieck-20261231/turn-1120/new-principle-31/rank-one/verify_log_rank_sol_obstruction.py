from fractions import Fraction as F
import numpy as np
from math import sqrt, pi
rng=np.random.default_rng(20261231)
L=((3,-4),(-2,3));T=((3,-2),(-4,3))
lam=3+2*sqrt(2)
H=np.array([[1,1],[1,-1]],complex)/sqrt(2)
I=np.eye(2,dtype=complex)
def req(v,msg):
    if not v: raise RuntimeError(msg)
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][k]*x[k] for k in range(2)) for i in range(2))
def power(A,k):
    if k<0:
        A=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));k=-k
    B=((1,0),(0,1))
    for _ in range(k):B=mul(B,A)
    return B
def periodic(M):
    m=2*M;A=power(T,m);B=((A[0][0]-1,A[0][1]),(A[1][0],A[1][1]-1));v=mv(power(T,M),(1,0))
    det=B[0][0]*B[1][1]-B[0][1]*B[1][0]
    p=(F(B[1][1]*v[0]-B[0][1]*v[1],det),F(-B[1][0]*v[0]+B[0][0]*v[1],det))
    req(all(a.denominator==1 for a in mv(B,p)),'periodic exact')
    req(mv(power(T,M),p)[0]%1==F(1,2),'exact Pauli midpoint')
    x=[]
    for j in range(m):x.append(tuple(y%1 for y in mv(power(T,j),p)))
    return p,np.array(x,dtype=float)
def blk(x,k,d):
    m=len(x);out=np.empty((m,2,2),complex)
    for j in range(m):
        q,idx=divmod(j+k,m);U=H if q%2 else I
        phase=np.exp(2j*pi*(x[idx]@np.array(d)))
        out[j]=U@np.diag([1,phase])@U.conj().T
    return out
def word(x,start,digits):
    a=np.tile(I,(len(x),1,1))
    for k,d in enumerate(digits,start):a=a@blk(x,k,d)
    return a
def err(A,B):return max(np.linalg.norm(a-b,2) for a,b in zip(A,B))
def exact_sum(start,ds):
    v=(0,0)
    for k,d in enumerate(ds,start):
        x=mv(power(L,k),d);v=tuple(a+b for a,b in zip(v,x))
    return v
count=0;worst_rel=0;worst_carry=0;worst_gap=1
for M in (3,5,8,12,16,20):
    m=2*M;p,x=periodic(M)
    req(max(abs(float(v)) for v in p)<10*lam**(-M),'pseudoorbit small')
    for i in (0,1):
        d=(int(i==0),int(i==1));dl=mv(L,d)
        e=err(blk(x,1,d),blk(x,0,dl))
        req(e<100*lam**(-M)+2e-14,'relator')
        worst_rel=max(worst_rel,e*lam**M)
    i=int(np.argmax(np.sin(pi*x[M])**2));theta=2*pi*x[M,i]
    req(np.sin(theta/2)**2>.01,'nontrivial phase')
    c=np.cos(theta);s=np.sin(theta)
    Rz=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    Rx=np.array([[1.,0,0],[0,c,-s],[0,s,c]])
    norm=np.linalg.norm((np.eye(3)+Rz)@(np.eye(3)+Rx)/4,2)
    gap=(1-norm)/2
    req(gap>np.sin(theta/2)**2/32,'two axis gap')
    worst_gap=min(worst_gap,gap)
    # random bounded carries; exact same integer label, approximate same ordered word
    for _ in range(30):
        ds=rng.integers(-2,3,size=(2*m,2)).tolist()
        carries=[(0,0)]+[tuple(d) for d in rng.integers(-1,2,size=(2*m-1,2)).tolist()]+[(0,0)]
        ds2=[tuple(int(ds[j][i]+mv(L,carries[j+1])[i]-carries[j][i]) for i in range(2)) for j in range(2*m)]
        req(exact_sum(-m,ds)==exact_sum(-m,ds2),'carry exact')
        e=err(word(x,-m,ds),word(x,-m,ds2));worst_carry=max(worst_carry,e)
        req(e<=1000*m*lam**(-M)+1e-10,'word tolerance')
        count+=1
    # finite random word fidelity for distinct block concentration and distributed u
    for _ in range(4):
        base=rng.integers(-2,3,size=(2*m,2));u=rng.normal(size=(m,2))+1j*rng.normal(size=(m,2));u/=np.linalg.norm(u)
        vals=[]
        for _ in range(100):
            ds=base.copy();ds[:,i]+=rng.integers(0,2,size=2*m)
            W=word(x,-m,ds)
            vals.append(abs(np.vdot(u,np.einsum('kij,kj->ki',W,u)))**2)
        req(np.mean(vals)<1-gap/10,'word average gap')
    print('M',M,'rank',2*m,'axis gap',gap,'relator scale',worst_rel)
print('Sol approximate rep PASS',count,'max carry error',worst_carry,'min axis gap',worst_gap)
