#!/usr/bin/env python3
"""Independent Følner transference and native localized-packet checks (finite, not limit proofs)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations
from math import pi
import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import expm_multiply


def foelner():
    S3=list(permutations(range(3)))
    def mul(g,h): return (tuple(g[0][i] for i in h[0]),g[1]+h[1])
    def inv(g): return (tuple(g[0].index(i) for i in range(3)),-g[1])
    def V(g):
        return 1j**(g[1]%4)*np.eye(3,dtype=complex)[:,list(g[0])]
    cnt=bad=0
    for R in range(1,7):
        F=set((s,k) for s in S3 for k in range(-R,R+1))
        for s in [(S3[2],0),(S3[3],1),(S3[4],-2),(S3[1],1)]:
            sF=set(mul(s,h) for h in F)
            err=np.zeros((3,3),complex)
            err_wrong=np.zeros_like(err)
            for h in F|sF:
                h0=mul(inv(s),h)
                lhs=V(inv(h0)) if h in sF else np.zeros_like(err)
                rhs=V(inv(h))@V(s) if h in F else np.zeros_like(err)
                dif=lhs-rhs
                err+=dif.conj().T@dif
                left=V(h0) if h in sF else np.zeros_like(err)
                right=V(h)@V(s) if h in F else np.zeros_like(err)
                d0=left-right
                err_wrong+=d0.conj().T@d0
            assert np.array_equal(err,len(F^sF)*np.eye(3))
            bad+=not np.array_equal(err_wrong,err)
            cnt+=1
    assert bad>0
    # Regular Z moments do not imply norm control of a relation q=e:
    # add a rank-one character defect to Fourier clock of dimension N.
    for n in (13,25,61):
        z=np.exp(2j*pi*np.arange(n)/n); q=np.ones(n);q[0]=-1
        for a in range(-4,5):
            for b in range(-4,5):
                x=(q**a*z**b).mean()
                assert abs(x-(b==0))<=2/n+1e-12
        assert np.max(abs(1-q))/2==1.
    return cnt,bad


def sym():
    q=np.arange(41)/41;p=np.arange(5)/5
    def r(a):return (1-np.cos(14*pi*a))*(1+np.cos(2*pi*a))
    g=np.broadcast_to((np.cos(14*pi*q)+r(q)/10+r(q)*np.sin(2*pi*q)/100-0.1)[None,:],(5,41)).copy()
    a0=np.angle((-3+4j)/5)
    g+=(np.cos(2*pi*p-a0)[:,None]*r(q+0.5)[None,:])/100
    co=np.fft.fft2(g)/(41*5)
    dic={(u,b):co[u,b] for u in (-1,0,1) for b in range(-18,19) if abs(co[u,b])>1e-13}
    assert abs(sum(dic.values())-.9)<1e-13
    assert abs(sum(u*v for (u,b),v in dic.items()))+abs(sum(b*v for (u,b),v in dic.items()))<1e-11
    return dic


def kick(n,j):
    coeff=sym()
    for _ in range(j): coeff={(3*u+4*b,2*u+3*b):z for (u,b),z in coeff.items()}
    row,col,val=[],[],[]
    x=np.arange(n)
    for (u,b),a in coeff.items():
        row.append(x);col.append((x+u)%n)
        val.append(a*np.exp((2j*pi/n)*((((2*x+u)*b+n)%(2*n)-n)/2)))
    A=coo_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),shape=(n,n)).tocsr()
    assert np.max(abs((A-A.conj().T).data),initial=0)<2e-14
    return A


def packet():
    # Confirm conjugate symbol and half-Weyl conventions against literal raw metaplectic M.
    for n in (17,31,41):
        x=np.arange(n)
        e=(-pow(8,-1,n)*(3*x[:,None]**2-2*x[:,None]*x+3*x**2))%n
        M=np.exp(2j*pi*e/n)/np.sqrt(n)
        mats=[kick(n,j).toarray() for j in (0,1,2)]
        for j in (0,1):
            assert np.linalg.norm(M@mats[j]@M.conj().T-mats[j+1])<2e-13
    # Fixed disjoint smooth packets, actual unitary exponentials. No Gaussian ansatz.
    pcount=0
    for n in (1001,4101,16381):
        y=((np.arange(n)+n//2)%n-n//2)/np.sqrt(n)
        B=np.zeros((n,3),dtype=complex)
        for i,c in enumerate((-1.4,0.,1.4)):
            v=(y-c)/.6; mask=abs(v)<1
            B[mask,i]=np.exp(-1/(1-v[mask]**2))
            B[:,i]/=np.linalg.norm(B[:,i])
        assert np.linalg.norm(B.conj().T@B-np.eye(3))<1e-12
        T=1e-4/np.log(n)
        As=[kick(n,j)-.9*eye(n,format="csr") for j in range(3)]
        res=np.array([np.linalg.norm(n*(A@B),ord=2) for A in As])
        def q(j,b,sgn):
            return expm_multiply((1j*sgn*n*T)*As[j],b)
        Cs=[q(j,q(j+1,B,-1),1)-B for j in range(2)]
        for j,c in enumerate(Cs):
            assert np.linalg.norm(c,ord=2) <= T*(res[j]+res[j+1])+1e-11
        H=np.eye(3)-sum(c.conj().T@c for c in Cs)/4
        low=np.linalg.eigvalsh(H)[0]
        assert low>=1-T*T*np.sum((res[:2]+res[1:])**2)/4-1e-11
        assert low>np.sqrt(3)/2   # actual certificate lambda_3 >= min of packet compression.
        pcount+=1
    return pcount


if __name__=="__main__":
    print('Finite nonabelian left Følner isometry error equals square-root boundary; wrong orientation detected:',foelner())
    print('Raw metaplectic midpoint conjugation; three true fixed-symbol packets certify variational outlier lower bound:',packet())
