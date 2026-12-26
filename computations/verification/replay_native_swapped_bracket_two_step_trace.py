"""No-argument exact swapped-fiber bracket separation replay in F_1009.
Reuses the audited Laurent reduction and polynomial arithmetic for both
specializations, computes full-rank Hankel and annihilation certificates,
and verifies coprimality of the first polynomial with the negated second.
"""
import numpy as np
from functools import reduce
from collections import defaultdict
def require(cond, message):
    if not cond:
        raise ArithmeticError(message)
p=1009
ii=469
require(ii*ii%p==p-1, 'ii*ii%p==p-1')
inv=lambda x: pow(int(x)%p,-1,p)
rat=lambda a,b=1:a*inv(b)%p
z=(-3+4*ii)*inv(5)%p
d=z*z%p
def trim(u):
    a=np.asarray(u,dtype=np.int64)%p
    z=np.flatnonzero(a)
    return a[:z[-1]+1] if len(z) else np.zeros(1,dtype=np.int64)
def add(a,b):
    c=np.zeros(max(len(a),len(b)),dtype=np.int64)
    c[:len(a)]+=a
    c[:len(b)]+=b
    return trim(c)
def scale(a,c):return trim(a*(c%p))
def mul(a,b):return trim(np.convolve(a,b))
def sh(a,u):return np.r_[np.zeros(u,dtype=np.int64),a]
def quo_rem(a,b):
    a=trim(a); b=trim(b)
    require(any(b), 'any(b)')
    if len(a)<len(b):return np.array([0]),a
    q=np.zeros(len(a)-len(b)+1,dtype=np.int64)
    r=a.copy(); ib=inv(b[-1]); n=len(b)
    for j in range(len(q)-1,-1,-1):
        q[j]=r[j+n-1]*ib%p
        r[j:j+n]=(r[j:j+n]-q[j]*b)%p
    return trim(q),trim(r)
def div(a,b):
    q,r=quo_rem(a,b)
    require(not any(r), 'not any(r)')
    return q
def gcd(a,b):
    while any(b):a,b=b,quo_rem(a,b)[1]
    return scale(a,inv(a[-1]))
def xgcd(a,b):
    u,v=np.array([1]),np.array([0])
    while any(b):
        q,r=quo_rem(a,b);a,b=b,r
        u,v=v,add(u,scale(mul(q,v),-1))
    return scale(a,inv(a[-1])),scale(u,inv(a[-1]))
def lin(a,b):
    c=defaultdict(int)
    for q,v in a.items():c[q]+=v
    for q,v in b.items():c[q]+=v
    return {q:v%p for q,v in c.items() if v%p}
def times(a,b):
    c=defaultdict(int)
    for (u,v),s in a.items():
        for (r,w),t in b.items():c[(u+r,v+w)]+=s*t
    return {q:v%p for q,v in c.items() if v%p}
def scl(a,c):return {q:v*c%p for q,v in a.items() if v*c%p}
one={(0,0):1}
c7={(7,0):inv(2),(-7,0):inv(2)}
c1={(1,0):inv(2),(-1,0):inv(2)}
s1={(1,0):inv(2*ii),(-1,0):-inv(2*ii)%p}
r=times(lin(one,scl(c7,-1)),lin(one,c1))
A=lin(lin(c7,scl(r,inv(10))),lin(scl(times(r,s1),inv(100)),scl(one,-inv(10))))
B=scl(times(lin(one,c7),lin(one,scl(c1,-1))),inv(100))
a=lin(A,times(B,{(0,1):inv(2*z),(0,-1):z*inv(2)%p}))
b_symbol={(3*u+2*v,4*u+3*v):t for (u,v),t in a.items()}
J=defaultdict(int)
for (u,v),s in a.items():
    for (r,w),t in b_symbol.items():J[(u+r,v+w)]+=s*t*(u*w-v*r)
J={q:v%p for q,v in J.items() if v%p}
def polyx(g):
    n=max(u+9 for u,v in g); out=np.zeros(n+1,dtype=np.int64)
    for (u,v),t in g.items():
        require(v==0 and u+9>=0, 'v==0 and u+9>=0')
        out[u+9]=t
    return trim(out)

def check(E,Ep,expected_det):
    C=polyx(lin(A,scl(one,-E)))
    D=polyx(scl(B,inv(2*z)))
    def reduce_y(g):
        U=max(0,-min(u for u,v in g)); V=max(abs(v) for u,v in g)
        R={0:np.array([1])}; S={0:np.array([0])}
        dp=[np.array([1])]
        for k in range(1,V+1):
            dp.append(mul(dp[-1],D))
            Rp,Sp=R[k-1],S[k-1]
            R[k]=scale(mul(D,Sp),-d)
            S[k]=add(mul(D,Rp),scale(mul(C,Sp),-1))
            Rp,Sp=R[1-k],S[1-k]
            R[-k]=add(mul(D,Sp),scale(mul(C,Rp),-inv(d)))
            S[-k]=scale(mul(D,Rp),-inv(d))
        G0=np.array([0]);G1=np.array([0])
        for (u,v),t in g.items():
            w=V-abs(v)
            G0=add(G0,scale(sh(mul(dp[w],R[v]),u+U),t))
            G1=add(G1,scale(sh(mul(dp[w],S[v]),u+U),t))
        return G0,G1,sh(dp[V],U)
    G0,G1,den=reduce_y(lin(b_symbol,scl(one,-Ep)))
    raw=add(add(mul(D,mul(G0,G0)),scale(mul(C,mul(G0,G1)),-1)),scale(mul(D,mul(G1,G1)),d))
    R=raw; xD=sh(D,1)
    while True:
        h=gcd(R,xD)
        if len(h)==1:break
        R=div(R,h)
    R=scale(R,inv(R[-1]))
    n=len(R)-1
    require(n==1296, 'n==1296')
    require(len(gcd(R,np.arange(1,n+1,dtype=np.int64)*R[1:]%p))==1, 'len(gcd(R,np.arange(1,n+1,dtype=np.int64)*R[1:]%p))==1')
    require(len(gcd(R,G1))==1 and len(gcd(R,den))==1, 'len(gcd(R,G1))==1 and len(gcd(R,den))==1')
    require(len(gcd(R,xD))==1 and len(raw)-len(R)==71, 'len(gcd(R,xD))==1 and len(raw)-len(R)==71')
    J0,J1,denJ=reduce_y(J)
    g,v=xgcd(mul(denJ,G1),R)
    require(len(g)==1, 'len(g)==1')
    H=quo_rem(mul(v,add(mul(J0,G1),scale(mul(J1,G0),-1))),R)[1]
    # Reversed monic reciprocal, accelerated exact polynomial remainder.
    rev=R[::-1]; rinv=np.zeros(n+1,dtype=np.int64);rinv[0]=1
    for k in range(1,n+1):rinv[k]=-int(np.dot(rev[1:k+1],rinv[:k][::-1]))%p
    require(np.all(np.convolve(rev,rinv)[:n+1]%p==np.r_[1,np.zeros(n,dtype=np.int64)]), 'np.all(np.convolve(rev,rinv)[:n+1]%p==np.r_[1,np.zeros(n,dtype=np.int64)])')
    def remfast(t):
        e=len(t)-1
        if e<n:return t
        q=trim((np.convolve(t[::-1],rinv)[:e-n+1]%p)[::-1])
        return trim(add(t,scale(mul(q,R),-1))[:n])
    seq=[];Z=np.array([1])
    for k in range(2*n):
        seq.append(int(Z[0]));Z=remfast(mul(Z,H))
    # Berlekamp--Massey for scalar sequence s_k.
    c=[1];b=[1];L=0; m=1; delta_prev=1
    for k in range(len(seq)):
        delta=(seq[k]+sum(c[j]*seq[k-j] for j in range(1,L+1)))%p
        if delta==0:m+=1;continue
        old=c.copy()
        if len(c)<len(b)+m:c += [0]*(len(b)+m-len(c))
        f=delta*inv(delta_prev)%p
        for j in range(len(b)):c[j+m]=(c[j+m]-f*b[j])%p
        if 2*L<=k:
            L=k+1-L;b=old;delta_prev=delta;m=1
        else:m+=1
    require(L==n, 'L==n')
    print('degrees D,C,G0,G1,den,raw,R,H,BM:',*[len(z)-1 for z in (D,C,G0,G1,den,raw,R,H)],L)
    import hashlib
    for name,v in [('R',R),('H',H),('BM',c)]:
        print(name,hashlib.sha256(np.asarray(v,dtype='<u2').tobytes()).hexdigest())

    # Independent exact full-rank verification via scalar moment Hankel matrix.
    Hankel=np.asarray(seq,dtype=np.int64)[np.arange(n)[:,None]+np.arange(n)[None,:]]
    det=1
    for k in range(n):
        piv=k+int(np.flatnonzero(Hankel[k:,k])[0])
        if piv!=k:
            Hankel[[k,piv]]=Hankel[[piv,k]];det=-det%p
        d0=int(Hankel[k,k]);det=det*d0%p
        if k+1<n:
            f=Hankel[k+1:,k]*inv(d0)%p
            Hankel[k+1:,k+1:]=(Hankel[k+1:,k+1:]-f[:,None]*Hankel[k,k+1:][None,:])%p
            Hankel[k+1:,k]=0
    require(det==expected_det, 'exact Hankel determinant')
    print('E, Eprime, scalar moment Hankel determinant mod p:',E,Ep,det)
    Z=np.array([c[0]],dtype=np.int64)
    for coeff in c[1:]:
        Z=add(remfast(mul(Z,H)),np.array([coeff],dtype=np.int64))
    require(not any(Z),'minimal polynomial annihilates bracket element')
    return np.asarray(c[::-1],dtype=np.int64)


def main():
    first=check(7,11,143)
    swapped=check(11,7,274)
    swapped[1::2]=(-swapped[1::2])%p
    common=gcd(first,swapped)
    require(len(common)==1 and int(common[0])==1,'swapped negative-bracket coprimality')
    print('swapped negative-bracket gcd:',common.tolist())

if __name__=='__main__':
    main()
