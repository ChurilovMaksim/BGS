#!/usr/bin/env python3
"""Fresh reconstitution of exact algebra/finite stresses, not a reconstruction of lost receipt."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import math, json, random, argparse
import numpy as np
from scipy import sparse
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
def req(b,tag):
    if not b: raise RuntimeError(str(tag))
def plan(N,M):
    h=math.gcd(N,M); a=M//h; b=N//h; k=b-a; K=N-M; R=h*a*b*k
    return h,a,b,k,K,R
def check_metric(N,M, bad=False):
    h,a,b,k,K,R=plan(N,M)
    req(N-M==K and N*a-M*b==0 and N*a*a-M*b*b==(-R if not bad else R),"signed weighted metric")
    req(K*R==N*M*k*k and k>0 and k%2==0 and math.gcd(a,k)==math.gcd(b,k)==1,"determinant/parity")
    req(Q(1,K)-Q(a*b,R)==0 and Q(1,K)-Q(a*a,R)==Q(1,N) and Q(1,K)-Q(b*b,R)==-Q(1,M),"signed inverse metric")
    return h,a,b,k,K,R
def mapper(N,M,t0,t1, bad=False):
    h,a,b,k,K,R=plan(N,M)
    v=(t1+(a if not bad else -a)*t0)%k==0
    xx=(Q(b*t0+t1,k),Q(a*t0+t1,k))
    req(v==all(y.denominator==1 for y in xx),"valid grid congruence")
    return tuple(int(y)%n for y,n in zip(xx,(N,M))) if v else None
def check_covariance(N,M,t0,t1,i,u,l,bad=False):
    h,a,b,k,K,R=plan(N,M)
    ai=(a,b)[i]
    x=mapper(N,M,t0,t1)
    y=( (t0+l)%K,(t1+(-1 if not bad else 1)*ai*l)%R )
    xx=mapper(N,M,*y)
    if x is None:
        req(xx is None,"invalid signed shift")
    else:
        want=list(x);want[i]=(want[i]+(1,-1)[i]*l)%(N,M)[i]
        req(tuple(want)==xx,"signed source shift")
        target=Q(u*(2*t0+l),2*K)+Q(ai*u*(2*t1-ai*l),2*R)
        source=Q(u*(2*x[i]+(1,-1)[i]*l),2*(N,M)[i])
        req((target-source).denominator==1,"signed ordinary half phase")
def check_deck(N,M,t0,t1,bad=False):
    h,a,b,k,K,R=plan(N,M)
    x=mapper(N,M,t0,t1)
    y=((t0-a*h)%K,(t1+(1 if not bad else -1)*h*a*b)%R)
    req(x==mapper(N,M,*y),"deck invariant fiber")
def check_crt(N,M,t1):
    h,a,b,k,K,R=plan(N,M);req(h==1,"coprime test")
    c=(-pow(a,-1,K)*t1)%K
    x=mapper(N,M,c,t1); t=t1%(N*M)
    req(x is not None and ((K*x[0]-t)%N,(K*x[1]-t)%M)==(0,0),"CRT source residue")
    return c,t
def weyl(n,u,l):
    d=abs(n);sg=1 if n>0 else -1
    j=np.arange(d); vals=np.exp(2j*np.pi*u*(j+sg*l/2)/d)
    return sparse.csr_matrix((vals,(j,(j+sg*l)%d)),shape=(d,d))
def bare(n):
    if n<0:return bare(-n).conj()
    x=np.arange(n)[:,None]/n;y=np.arange(n)[None,:]/n
    S=np.zeros((n,n),complex)
    for l in range(4):
        q=y+l
        S+=np.exp(2j*np.pi*n*(-(3*x*x-2*x*q+3*q*q)/8))
    return np.exp(1j*np.pi/4)*S/(2*np.sqrt(n))
def symbol():
    rr={0:Q(1),1:Q(1,2),-1:Q(1,2),6:Q(-1,4),-6:Q(-1,4),8:Q(-1,4),-8:Q(-1,4),7:Q(-1,2),-7:Q(-1,2)}
    get=lambda k:rr.get(k,Q(0));co={}
    for k in range(-9,10):
        co[k,0]=(Q(int(abs(k)==7),2)+get(k)/10-Q(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in rr:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*rr[k]*Q(-3,1000),sg*rr[k]*Q(-4,1000))
            co[k,-1]=(sg*rr[k]*Q(-3,1000),sg*rr[k]*Q(4,1000))
    return {d:complex(a,b) for d,(a,b) in co.items() if a or b}
def symmat(n,co):
    return sum((c*weyl(n,*d) for d,c in co.items()),sparse.csr_matrix((abs(n),abs(n)),dtype=complex))
def kron(A,B):return sparse.kron(A,B,format='csr')
def err(A,B):return float(np.max(np.abs(A-B)))
def unitary(rng,n):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    return np.linalg.qr(X)[0]
def numeric_case(N,M,rng):
    h,a,b,k,K,R=plan(N,M)
    rows=[];cols=[]
    for t0,t1 in it.product(range(K),range(R)):
        x=mapper(N,M,t0,t1)
        if x is not None:rows.append(t0*R+t1);cols.append(x[0]*M+x[1])
    J=sparse.csr_matrix((np.ones(len(rows))/np.sqrt(k),(rows,cols)),shape=(K*R,N*M))
    D=J.toarray();P=D@D.conj().T
    req(err(D.conj().T@D,np.eye(N*M))<1e-12,"isometry")
    Pr=P.reshape(K,R,K,R)
    req(err(np.einsum('irjr->ij',Pr),N*M/K*np.eye(K))<1e-12,"center marginal")
    req(err(np.einsum('ir is->rs'.replace(' ',''),Pr),N*M/R*np.eye(R))<1e-12,"relative marginal")
    for u,v in ((1,0),(0,1),(1,1),(k,0),(0,k)):
        C=D.conj().T@(kron(weyl(K,u,v),sparse.eye(R))@D)
        if u%k or v%k:req(err(C,0)<1e-12,"center deck erasure")
        if h==1:req(err(C,weyl(K,u,v).diagonal().sum()/K*np.eye(N*M))<1e-12,"center Bell erasure")
    B0=np.kron(bare(N),bare(-M));B1=np.kron(bare(K),bare(-R))
    be=err(B1@D,D@B0);req(be<5e-10,"bare signed covariance")
    co=symbol();AN=symmat(N,co);AM=symmat(-M,co)
    H0=N*kron(AN,sparse.eye(M))-M*kron(sparse.eye(N),AM)
    H=sparse.csr_matrix((K*R,K*R),dtype=complex)
    for (u,l),c in co.items():
        H+=c*(N*kron(weyl(K,u,l),weyl(-R,a*u,a*l))-M*kron(weyl(K,u,l),weyl(-R,b*u,b*l)))
    he=err(H@D,D@H0.toarray());req(he<1e-9,"full signed Hamiltonian covariance")
    req(err(H.toarray(),H.toarray().conj().T)<1e-10,"full signed Hermiticity")
    # Distinct fixed nonliteral stress, both original-source and complete auxiliary propagators.
    t=.021;scalar=np.exp(2j*np.pi*3*(N-M)/8)
    U=scalar*expm(1j*t*H0.toarray())@B0
    Y=expm_multiply(1j*t*H,B1@D)*scalar
    fe=err(Y,D@U);req(fe<1e-9,"full signed nonliteral covariance")
    # Independently source-factorized kick and cross traces, no diagonal source replacement.
    UN=np.exp(2j*np.pi*(3*N-1)/8)*expm(1j*t*N*AN.toarray())@bare(N)
    VM=np.exp(-2j*np.pi*(3*M-1)/8)*expm(-1j*t*M*AM.toarray())@bare(-M)
    req(err(U,np.kron(UN,VM))<1e-9,"cross source factorization")
    X=D.copy();ce=0.
    for m in (1,2,3):
        X=expm_multiply(1j*t*H,B1@X)*scalar
        actual=np.trace(D.conj().T@X)
        expected=np.trace(np.linalg.matrix_power(UN,m))*np.trace(np.linalg.matrix_power(VM,m))
        ce=max(ce,abs(actual-expected));req(abs(actual-expected)<1e-7,"full code cross trace")
    bell=None
    if h==1:
        log=N*M
        B=unitary(rng,K);V=unitary(rng,R)
        # Exact decode to ancilla c(t1), logical t; use logical order t not source j order.
        DL=np.zeros_like(D)
        for t1 in range(R):
            c,t0=check_crt(N,M,t1);DL[c*R+c*log+t0,t0]=1/np.sqrt(K)
        req(err(DL.conj().T@DL,np.eye(log))<1e-12,"Bell decoding isometric")
        product=np.kron(B,V);T=DL.conj().T@product@DL
        Tr=np.einsum('ab,atbu->tu',B,V.reshape(K,log,K,log))/K
        req(err(T,Tr)<1e-12,"Bell partial trace formula")
        n2=lambda A,d:np.linalg.norm(A)**2/d
        leakage=n2(product@DL-DL@T,log)
        proj=n2(V-np.kron(B.conj(),T),R)
        req(abs(leakage-proj)<1e-12 and abs(proj-(1-n2(T,log)))<1e-12,"Bell leakage Pythagoras")
        req(err((np.kron(B,np.kron(B.conj(),np.eye(log))))@DL,DL)<1e-12,"exact Bell center echo")
        bell=float(abs(leakage-proj))
    return {"N":N,"M":M,"K":K,"R":R,"bare":be,"generator":he,"NONLITERAL_kick":fe,"cross_trace":ce,"bell_error":bell}
def run():
    rng=random.Random(137017);num_rng=np.random.default_rng(1263)
    counts={x:0 for x in ('metric','parity','grid','phase','deck','center_char','crt','invalid')}
    for _ in range(500):
        M=2*rng.randint(0,300)+1;N=M+2*rng.randint(1,300)
        h,a,b,k,K,R=check_metric(N,M);counts['metric']+=1
        x,y,u,v=(rng.randrange(-7,8) for j in range(4))
        req(N*(x+a*y)*(u+a*v)-M*(x+b*y)*(u+b*v)==K*x*u-R*y*v,"signed deck parity")
        counts['parity']+=1
    for N,M in [(3,1),(5,1),(5,3),(7,3),(7,5),(9,3),(9,7),(11,5),(11,9),(15,5)]:
        h,a,b,k,K,R=plan(N,M);cnt={}
        for t0,t1 in it.product(range(K),range(R)):
            x=mapper(N,M,t0,t1);counts['grid']+=1
            if x is not None:
                cnt[x]=cnt.get(x,0)+1
                check_deck(N,M,t0,t1);counts['deck']+=1
            for i,(u,l) in it.product((0,1),((1,0),(0,1),(3,-2),(-2,3),(-7,4))):
                check_covariance(N,M,t0,t1,i,u,l);counts['phase']+=1
                if x is None:counts['invalid']+=1
        req(len(cnt)==N*M and set(cnt.values())=={k},"exact preimage count")
        for u,v in it.product(range(K),repeat=2):
            # Character sum for u mod k, plus validity separation for shift v.
            res=[(-a*u*j)%k for j in range(k)]
            if u%k:req(len(set(res))>1 and len(set(res))*res.count(0)==k,"deck nontrivial character")
            else:req(set(res)=={0},"deck trivial character")
            req(all(((t1+a*t0)%k==0)==((t1+a*(t0+v))%k==0) for t0,t1 in [(0,0)])==(v%k==0),"deck shift character")
            counts['center_char']+=1
        if h==1:
            pairs=[check_crt(N,M,t1) for t1 in range(R)]
            req(len(set(pairs))==R,"Bell CRT relative bijection");counts['crt']+=len(pairs)
    nums=[numeric_case(N,M,num_rng) for N,M in [(3,1),(5,3),(7,3),(7,5),(9,3),(9,7)]]
    co=symbol();norms=[]
    req(abs(co.get((0,0),0))<1e-15,"physical centered symbol")
    E=sum(abs(c)**2 for d,c in co.items() if d!=(0,0))
    for N,M in [(23,21),(31,29),(41,39)]:
        AN=symmat(N,co).toarray();AM=symmat(-M,co).toarray()
        hnorm=N*N*np.linalg.norm(AN)**2/N+M*M*np.linalg.norm(AM)**2/M
        req(abs(hnorm-(N*N+M*M)*E)<1e-8,"exact logical generator HS")
        X=weyl(N,7,1).toarray();Y=weyl(-M,7,1).toarray()
        # Single mode singular values squared via relative quotient.
        V1=np.kron(X,np.eye(M));V2=np.kron(np.eye(N),Y)
        S=V1.conj().T@V2;Z=V1-(M/N)*V2
        req(err(Z.conj().T@Z,(1+(M/N)**2)*np.eye(N*M)-(M/N)*(S+S.conj().T))<1e-11,"single mode singular square")
        for j in range(1,4):req(abs(np.trace(np.linalg.matrix_power(X.conj().T,j))*np.trace(np.linalg.matrix_power(Y,j)))<1e-10,"single mode zero moments")
        norms.append({"N":N,"M":M,"centered_HS_error":float(abs(hnorm-(N*N+M*M)*E))})
    print(json.dumps({"FRESH_RECONSTITUTION":True,"exact_counts":counts,"finite_nonliteral_numeric_cases":nums,"logical_generator_checks":norms},sort_keys=True))
def adverse(case):
    if case=='metric':check_metric(7,3,True)
    elif case=='grid':mapper(7,3,1,1,True)
    elif case=='shift':check_covariance(7,3,0,0,0,1,1,True)
    elif case=='deck':check_deck(7,3,0,0,True)
    else:raise RuntimeError('unknown adverse case')
    raise RuntimeError("adverse case unexpectedly survived")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=('metric','grid','shift','deck'));a=p.parse_args()
    if a.adverse:adverse(a.adverse)
    else:run()
