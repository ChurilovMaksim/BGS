"""Finite adversarial controls for common-charge exterior transport and raw/gated positive sensors.
These are exact combinatorics and generic finite operator fixtures, not a native asymptotic test.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter, defaultdict
from fractions import Fraction
import json, math, numpy as np


def charges(k,p):
    B,L=4,3
    u=[-B**j if j<k-p-1 else B**j for j in range(k-1)]
    u.append(-sum(u))
    u=np.array([L*x for x in u],dtype=np.int64)
    neighbors=[u.copy()]
    for j in range(k-1):
        v=u.copy();v[j]+=1;v[-1]-=1;neighbors.append(v)
    assert np.count_nonzero(u>0)==p and all(v.sum()==0 and np.array_equal(v>0,u>0) for v in neighbors)
    return neighbors


def cmat(D,N):
    b=(N-1)/(N+1);I=np.eye(D.shape[0]);return -np.linalg.solve(I-b*D,D-b*I)


def amat(D,N,alpha,r=.5):
    C=cmat(D,N);I=np.eye(D.shape[0]);return np.sqrt(1-r*r)/2*np.linalg.solve(I-r*np.exp(-1j*alpha)*C,I-C)


def bmat(D,eps):
    I=np.eye(D.shape[0]);return np.linalg.solve(I-(1-eps)*D,I-D)


def white(H,L):
    ev,e=np.linalg.eigh((H+H.conj().T)/2);assert ev.min()>0
    T=(e/np.sqrt(ev))@e.conj().T
    return T@L@T


def whiten_sqrt(H):
    ev,e=np.linalg.eigh((H+H.conj().T)/2);assert ev.min()>0
    return (e*np.sqrt(ev))@e.conj().T,(e/np.sqrt(ev))@e.conj().T


def recover(As):
    H=As[0]@np.linalg.solve(As[0]+As[0].conj().T,As[0].conj().T)
    Ts=[-np.linalg.solve(A,A.conj().T) for A in As]
    Z=[Ts[0]@np.linalg.inv(T) for T in Ts[1:]]
    L=[H@Zi for Zi in Z]
    S,Si=whiten_sqrt(H)
    V=[S@Zi@Si for Zi in Z]
    Zf=Z+[np.eye(len(H))]
    pairs=[Zf[i]@np.linalg.inv(Zf[j]) for i in range(len(Zf)) for j in range(i+1,len(Zf))]
    LP=[H@Zi for Zi in pairs]
    VP=[S@Zi@Si for Zi in pairs]
    return H,L,V,LP,VP


def response(V,N,alpha,VP=None,eps=.03):
    if len(V)==0:raise ValueError
    B=np.eye(len(V[0]),dtype=complex)
    for v,a in zip(V,alpha):B=B@amat(v,N,a)
    if VP is not None:
        for v in VP:B=B@bmat(v,eps)
    return float(np.linalg.norm(B,'fro')**2/N)


def scalar_response(D,N,alpha,eps=None):
    b=(N-1)/(N+1);r=.5
    c=-(D-b)/(1-b*D)
    a=np.sqrt(1-r*r)*(1-c)/(2*(1-r*np.exp(-1j*np.array(alpha))*c))
    vals=np.prod(abs(a)**2,axis=1)
    if eps is not None:
        dt=np.column_stack([D,np.ones(len(D))]);J=np.array([dt[:,i]/dt[:,j] for i in range(dt.shape[1]) for j in range(i+1,dt.shape[1])]).T
        if eps==0:vals*=np.all(abs(J-1)>1.e-10,axis=1)
        else:vals*=np.prod(abs((1-J)/(1-(1-eps)*J))**2,axis=1)
    return float(vals.sum()/N)


def main():
    rng=np.random.default_rng(202701011642);stats=Counter();worst=defaultdict(float)
    def unit(n):
        Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        return Q*(np.diag(R)/abs(np.diag(R)))
    def check(err,tag,tol=1e-8):
        err=float(err);worst[tag]=max(worst[tag],err);assert err<tol,(tag,err);stats[tag]+=1
    # Every possible sign count through order 9, all subsets and nearby charge clocks.
    for k in range(2,10):
        for p in range(1,k):
            for v in charges(k,p):
                ss=Counter(sum(int(x)*b for x,b in zip(v,s)) for s in product((0,1),repeat=k))
                assert ss[0]==2 and all(count==1 for val,count in ss.items() if val!=0)
                stats['exact_subset_sums']+=2**k
                if k<=6:
                    n=3;seen=set()
                    for i in product(range(n),repeat=k):
                        g=tuple(sum(int(v[j]) for j in range(k) if i[j]==a) for a in range(n))
                        if len(set(i))==1:assert g==(0,)*n
                        else:assert g not in seen and g!=(0,)*n;seen.add(g)
                        stats['exact_tuple_charge_injectivity']+=1
    # Exact repeated-label partition subtraction with positive rational weights, all ordered tuples.
    for n in (2,3,4):
        for k in range(2,7):
            raw=Counter();from_lower=Counter();parts=set()
            def key(i):
                m={};return tuple(m.setdefault(a,len(m)) for a in i)
            def f(a,b):return Fraction(1,1+(a-b)**2)
            for t in product(range(n),repeat=k):
                if len(set(t))==1:continue
                pi=key(t);parts.add(pi);w=math.prod(f(t[j],t[-1]) for j in range(k-1))
                raw[t]+=w/n;stats['exact_partition_tuples']+=1
            for pi in parts:
                b=len(set(pi));m=Counter(pi);anchor=pi[-1]
                for block in product(range(n),repeat=b):
                    if len(set(block))!=b:continue
                    t=tuple(block[j] for j in pi)
                    q=math.prod(f(block[j],block[anchor]) for j in range(b) if j!=anchor)
                    extra=math.prod(f(block[j],block[anchor])**(m[j]-1) for j in range(b) if j!=anchor)
                    from_lower[t]+=q*extra/n;stats['exact_partition_pushforwards']+=1
            assert raw==from_lower
    # Physical tensor all-coincident exterior direct vs joint charge ratio under same H.
    for n,k,p in ((2,2,1),(3,2,1),(2,3,1),(2,3,2),(3,3,2),(2,4,1),(2,4,2),(2,4,3),(2,5,4)):
        for trial in range(8):
            Ue=unit(n);lam=np.exp(1j*rng.uniform(-np.pi,np.pi,n));U=(Ue*lam)@Ue.conj().T
            vs=charges(k,p);tuples=list(product(range(n),repeat=k));outside=[it for it,t in enumerate(tuples) if len(set(t))>1]
            Evec=np.ones((1,1),complex)
            for v in vs[0]:Evec=np.kron(Evec,Ue if v>0 else Ue.conj())
            X=Evec[np.ix_(outside,outside)].conj().T;Htruth=X.conj().T@X
            # Only skip adversarial floating conditioning; exact theorem doesn't need this.
            if np.linalg.cond(Htruth)>1e8:stats['fixture_condition_skips']+=1;continue
            As=[]
            for v in vs:
                W=np.ones((1,1),complex)
                for val in v:W=np.kron(W,np.linalg.matrix_power(U if val>0 else U.conj(),abs(int(val))))
                A=np.eye(len(outside))-W[np.ix_(outside,outside)];As.append(A)
                lv=np.array([np.prod([lam[t[j]]**int(v[j]) for j in range(k)]) for i,t in enumerate(tuples) if i in outside])
                check(np.linalg.norm(A-X.conj().T@((1-lv)[:,None]*X)), 'physical_congruence',2e-10)
                hv=A@np.linalg.solve(A+A.conj().T,A.conj().T)
                if np.linalg.cond(A+A.conj().T)>1e11 or np.linalg.cond(A)>1e9:break
                check(np.linalg.norm(hv-Htruth),'common_metric',1e-6)
            else:
                H,L,V,LP,VP=recover(As)
                Ds=np.array([[lam[tuples[i][j]]/lam[tuples[i][-1]] for j in range(k-1)] for i in outside])
                for j,v in enumerate(V):
                    check(np.linalg.norm(v.conj().T@v-np.eye(len(v))),'whitened_unitary',3e-6)
                    Z=np.linalg.solve(H,L[j]);check(np.linalg.norm(X@Z-Ds[:,j,None]*X),'joint_ratio_transport',3e-6)
                alpha=rng.uniform(-np.pi,np.pi,k-1)
                check(abs(response(V,n,alpha)-scalar_response(Ds,n,alpha)),'positive_raw_joint_sensor',1e-6)
                for eps in (.5,.1,.001):
                    check(abs(response(V,n,alpha,VP,eps)-scalar_response(Ds,n,alpha,eps)),'direct_gated_sensor',2e-5)
                stats['physical_tensor_fixtures']+=1
    # Verify exact operator Mobius defect, norm control, gates on nonnormal contractions, rank stability of each rational factor.
    for n in (4,8,15):
        for N in (3,41,1681,41**5):
            for _ in range(6):
                X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));D=.8*X/np.linalg.norm(X,2)
                Y=rng.normal(size=(n,1))+1j*rng.normal(size=(n,1));Z=rng.normal(size=(1,n))+1j*rng.normal(size=(1,n));P=.1*Y@Z/np.linalg.norm(Y@Z,2);E=D+P
                C=cmat(D,N);b=(N-1)/(N+1);I=np.eye(n);Y=np.linalg.inv(I-b*D)
                check(np.linalg.norm(I-C.conj().T@C-(1-b*b)*Y.conj().T@(I-D.conj().T@D)@Y),'mobius_operator_defect',5e-12)
                alpha=rng.uniform(-np.pi,np.pi);A=amat(D,N,alpha);AA=amat(E,N,alpha)
                assert np.linalg.norm(A,2)<=math.sqrt(3)+1e-8 and np.linalg.norm(AA,2)<=math.sqrt(3)+1e-8
                check(np.linalg.svd(A-AA,compute_uv=False)[1],'rational_rank_one',2e-12)
                for eps in (.4,.01,1.e-8):
                    G=bmat(D,eps);GG=bmat(E,eps);assert np.linalg.norm(G,2)<=2+1e-8
                    check(np.linalg.svd(G-GG,compute_uv=False)[1],'gate_rank_one',2e-12)
                # Exact eigenvalue 1 is reducing; finite gate limit includes nonnormal complement.
                F=np.zeros((n+1,n+1),complex);F[0,0]=1;F[1:,1:]=D
                G=bmat(F,1e-9);J=np.eye(n+1);J[0,0]=0
                check(np.linalg.norm(G-J),'gate_reducing_limit',1e-7)
    # Primitive low-rank compatible raw changes, shared physical kernel intersections.
    for k in (2,3,4,5):
        d=32;N=41;vs=charges(k,k-1)
        for _ in range(6):
            ph=rng.uniform(-np.pi,np.pi,(d,k-1));G=np.exp(1j*ph);X=unit(d)*np.linspace(.4,.99,d);A=[X.conj().T@((1-np.exp(1j*(ph@v[:-1])))[:,None]*X) for v in vs]
            phe=ph.copy();phe[1:3]+=rng.uniform(-1,1,(2,k-1));Y=X.copy();Y[0]+=rng.normal(size=d)*.001
            AA=[Y.conj().T@((1-np.exp(1j*(phe@v[:-1])))[:,None]*Y) for v in vs]
            if max(np.linalg.cond(a+a.conj().T) for a in A+AA)>1e10:stats['fixture_condition_skips']+=1;continue
            H,L,V,LP,VP=recover(A);HH,LL,VV,LLP,VVP=recover(AA)
            check(np.linalg.norm(H-X.conj().T@X),'primitive_metric',2e-6)
            rank=lambda a:int(np.linalg.matrix_rank(a,tol=1e-6))
            rs=[rank(a-aa) for a,aa in zip(A,AA)]
            assert rank(H-HH)<=4*rs[0]
            for j in range(k-1):assert rank(L[j]-LL[j])<=6*rs[0]+2*rs[j+1]
            hbound=(4*k*k-6*k+6)*rs[0]+2*(k-1)*sum(rs[1:]);M=np.vstack([H-HH]+[a-b for a,b in zip(LP,LLP)])
            _,sv,Qh=np.linalg.svd(M,full_matrices=False);rr=sum(sv>1e-6);assert rr<=hbound;J=Qh.conj().T[:,rr:]
            if J.shape[1]>0:
                check(np.linalg.norm(J.conj().T@(H-HH)@J),'shared_metric_compression',1e-6)
                for a,b in zip(LP,LLP):check(np.linalg.norm(J.conj().T@(a-b)@J),'shared_pair_form_compression',1e-6)
                alpha=rng.uniform(-np.pi,np.pi,k-1);h=rr
                Lc=[white(J.conj().T@H@J,J.conj().T@a@J) for a in L];LPc=[white(J.conj().T@H@J,J.conj().T@a@J) for a in LP]
                R=response(V,N,alpha);Rc=response(Lc,N,alpha)
                assert abs(R-Rc)<=(8*(k-1)+1)*3**(k-1)*h/N+1e-7
                for eps in (.1,.0001):
                    F=response(V,N,alpha,VP,eps);Fc=response(Lc,N,alpha,LPc,eps);m=k-1+k*(k-1)//2
                    assert abs(F-Fc)<=(8*m+1)*2**(2*m)*h/N+1e-7;stats['gated_primitive_rank_surgery']+=1
                stats['primitive_common_compressions']+=1
    print(json.dumps({'status':'PASS','counts':dict(stats),'worst_errors':dict(worst)},indent=2,sort_keys=True))

if __name__=='__main__':main()
