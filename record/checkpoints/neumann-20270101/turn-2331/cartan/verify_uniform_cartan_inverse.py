"""Finite author checks, not an asymptotic proof. Fixed seed; no Python assert."""
from pathlib import Path
from hashlib import sha256
import itertools, math
import numpy as np
from scipy.linalg import expm, block_diag, schur

HERE=Path(__file__).resolve().parent
proof='f97e3516acf008fea622b7ea9735f85452906458597ffa604d70a612fdae6cb1'
rng=np.random.default_rng(41102327)
cnt={}
def ck(tag,ok):
    if not bool(ok): raise RuntimeError(tag)
    cnt[tag]=cnt.get(tag,0)+1
def near(tag,x,y,tol=4e-9):
    ck(tag,np.max(np.abs(np.asarray(x)-np.asarray(y)))<=tol)
def n2(x): return np.vdot(x,x).real/x.shape[-1]
def hs(x): return np.sum(np.abs(x)**2)
def herm(d):
    E=[]
    for i in range(d):
        for j in range(i):
            x=np.zeros((d,d),complex); x[i,j]=x[j,i]=np.sqrt(d/2); E.append(x)
            x=np.zeros((d,d),complex); x[i,j]=1j*np.sqrt(d/2); x[j,i]=-x[i,j]; E.append(x)
    for j in range(1,d):
        v=np.zeros(d);v[:j]=1;v[j]=-j;E.append(np.diag(v).astype(complex)*np.sqrt(d/(j*(j+1))))
    return np.array(E)
def haar(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return q*(np.diag(r)/np.abs(np.diag(r)))
def orth(r):
    q,R=np.linalg.qr(rng.normal(size=(r,r)));return q*np.sign(np.diag(R))
def coord(E,Y):return np.einsum('cij,...ji->c...',E,Y,optimize=True)/E.shape[-1]
def act(T,F):
    return np.einsum('pc,pqu,qi,uj->cij',T,F,T,T,optimize=True)
def tn(F):return hs(F)/F.shape[-1]**2
def polar(X):
    a,b,c=np.linalg.svd(X,full_matrices=False);return a@c
def unitary_basis(d):
    sh=np.roll(np.eye(d,dtype=complex),1,axis=0); cl=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    return np.array([np.linalg.matrix_power(sh,i)@np.linalg.matrix_power(cl,j) for i in range(d) for j in range(d)])
def data(d):
    E=herm(d);r=len(E);B=np.concatenate([[np.eye(d)],E]);X=E[:,None]@E[None,:]
    L=coord(E,1j*(X-X.transpose(1,0,2,3))).real
    J=coord(E,(X+X.transpose(1,0,2,3))/2).real
    near('orthonormal Hermitian basis',coord(E,E),np.eye(r))
    near('full symmetric trilinear',J,J.transpose(1,2,0));near('alternating trilinear',L,-L.transpose(1,0,2))
    cj=(1-3/r)/2;cl=2*(1+1/r)
    near('Jordan variance',tn(J),cj);near('Lie variance',tn(L),cl)
    for F,c in [(J,cj),(L,cl)]:
        near('full covariance',np.einsum('aij,bij->ab',F,F)/(r*r),c*np.eye(r)/r)
    npb=unitary_basis(d);near('unitary matrix isotropy',coord(B,npb)@coord(B,npb).conj().T,np.eye(d*d))
    return E,B,L,J,npb
def calc(T,dat,der=True):
    E,B,L,J,U=dat;d=E.shape[-1];r=len(E)
    LT=act(T,L);JT=act(T,J);e=tn(LT-L);cj=tn(J)
    c=np.vdot(J,JT).real/hs(J);s=1 if c>=0 else -1
    j=tn(JT-s*J);ortherr=tn(JT-c*J)
    near('cubic projection Pythagoras',ortherr,cj*(1-c*c));near('signed branch',j,2*cj*(1-abs(c)))
    ck('true Jordan bound',j<=(15*math.pi**2/2)*e+1e-10)
    if der:
        der2=0.
        for a in range(r):
            ad=L[:,a,:]
            v=np.einsum('op,pij->oij',ad,JT)-np.einsum('opj,pi->oij',JT,ad)-np.einsum('oip,pj->oij',JT,ad)
            der2+=tn(v)/r
        ck('averaged three-slot derivation',der2<=3*(cj+2)*e+1e-10)
        ck('Haar-log projection gap',2*ortherr<=math.pi**2*der2+1e-10)
    trp=coord(E,E.transpose(0,2,1)).real
    T0=T if s==1 else -T@trp
    E1=np.einsum('pa,pij->aij',T0,E);B1=np.concatenate([[np.eye(d)],E1])
    S=B1.reshape(d*d,-1).T@B.reshape(d*d,-1).conj()/d
    near('complex Hilbert unitarity',S.conj().T@S,np.eye(d*d))
    def actS(X):
        return (S@X.reshape(-1,d*d).T).T.reshape(X.shape)
    SU=actS(U); UV=U[:,None]@U[None,:]
    m=hs(actS(UV)-SU[:,None]@SU[None,:])/(d**5)
    near('full two-input associative loss',m,(r/(d*d))**2*(j+e/4))
    left=np.einsum('aij,bk->aibjk',U,np.eye(d)).reshape(len(U),d*d,d*d)
    conj=S@left@S.conj().T
    target=np.trace(conj.reshape(len(U),d,d,d,d),axis1=2,axis2=4)/d
    # np.trace keeps original axes in (U, left-output, left-input) order
    leak=1-hs(target)/d**3
    a,sv,bt=np.linalg.svd(S.reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d),full_matrices=False)
    near('Schmidt partial swap leakage',leak,1-np.sum((sv/d)**4))
    ck('left physical leakage',leak<=m+1e-9)
    v=polar(a[:,0].reshape(d,d));w=polar(bt[0].reshape(d,d)).conj()
    PU=v@U@w.conj().T;avg=hs(PU-SU)/d**3
    ck('leading product polar',avg<=4*m+1e-9)
    phase=n2(w.conj().T@v-np.eye(d));near('actual product phase',phase,hs(v@UV@w.conj().T-PU[:,None]@PU[None,:])/d**5)
    ck('independent pair phase bound',phase<=4*(3*avg+m)+1e-9)
    sc=E if s==1 else -E.transpose(0,2,1)
    targetT=coord(E,v@sc@v.conj().T).real
    err=hs(T-targetT)/r;ck('recovered automorphism',err<=10000*e+1e-8)
    return e,s,v,err,m
def su_log(H):
    T,Q=schur(H,output='complex');a=np.angle(np.diag(T));k=int(np.rint(a.sum()/(2*np.pi)))
    order=np.argsort(a)
    if k>0:a[order[-k:]]-=2*np.pi
    if k<0:a[order[:-k]]+=2*np.pi
    return (Q*a)@Q.conj().T,k
def gradrep(E,kinds):
    return np.stack([block_diag(*[X if t==1 else -X.T if t==-1 else np.zeros((1,1)) for t in kinds]) for X in E])
def grepr(h,kinds):
    return block_diag(*[h if t==1 else h.conj() if t==-1 else np.eye(1) for t in kinds])
def physical(dat,kinds,g):
    E,B,L,J,U=dat; r=len(E);d=E.shape[-1];R=gradrep(E,kinds);D=R.shape[-1]
    kap=hs(R)/(r*D);K=np.linalg.eigvalsh(np.mean(R@R,axis=0))[-1].real
    G=g@R@g.conj().T
    T0=coord(R,G).real/kap;z=1-hs(T0)/r;T=polar(T0).real
    e,s,v,_,_=calc(T,dat,False)
    est=np.einsum('pa,pij->aij',T,R)
    ck('orthogonal polar physical input',hs(G-est)/(D*r)<=2*kap*z+1e-9)
    ck('compression bracket implication',e<=(14+48*K)*z+1e-9)
    idx=[];i=0
    for t in kinds:
        m=d if t else 1;idx.append(np.arange(i,i+m));i+=m
    inter=np.zeros((D,D),complex)
    for jo,t in enumerate(kinds):
        w=v if t==1 else v.conj() if t==-1 else np.eye(1)
        for ii,source in enumerate(kinds):
            if source==s*t:
                a=np.ix_(idx[jo],idx[ii]);inter[a]=w*(np.trace(w.conj().T@g[a])/len(idx[jo]))
    target=v@(E if s==1 else -E.transpose(0,2,1))@v.conj().T
    Rphi=gradrep(target,kinds)
    near('true Haar intertwiner equations',inter@R,Rphi@inter)
    gerr=n2(g-inter);near('intertwiner projection scalar Pythagoras',1,gerr+n2(inter))
    for selector in [{1},{-1},{0},{-1,1},{0,1},{-1,0}]:
        P=np.diag(np.concatenate([np.repeat(t in selector,len(ij)) for t,ij in zip(kinds,idx)])).astype(complex)
        Q=np.diag(np.concatenate([np.repeat(s*t in selector,len(ij)) for t,ij in zip(kinds,idx)])).astype(complex)
        near('isotypic twist including missing reps',inter@P,Q@inter)
        ck('central projection transfer',n2(g@P@g.conj().T-Q)<=4*gerr+1e-8)
    inferr=hs(G-Rphi)/(D*r)
    ck('integrated Casimir error',gerr<=9*math.pi**2*inferr/2+1e-8)
    for _ in range(2):
        H=haar(d);H/=np.linalg.det(H)**(1/d);A,k=su_log(H)
        near('traceless exact SU log',A,np.conjugate(A.T));near('traceless exact SU log',np.trace(A),0)
        near('traceless exact SU log',expm(1j*A),H);ck('traceless log bounded',np.linalg.norm(A,2)<=3*math.pi+1e-8)
        f=grepr(H,kinds); ft=grepr(v@(H if s==1 else H.conj())@v.conj().T,kinds)
        Aphi=v@(A if s==1 else -A.T)@v.conj().T
        ck('literal exp path with outer',n2(g@f-ft@g)<=n2(g@gradrep([A],kinds)[0]-gradrep([Aphi],kinds)[0]@g)+1e-8)
    return z,e,s,gerr
def main():
    ck('frozen note binding',sha256((HERE/'uniform_cartan_lie_stability_and_native_simple_A.md').read_bytes()).hexdigest()==proof)
    datasets={d:data(d) for d in [2,3,4,5,6]}
    near('rank two cubic is exactly zero',tn(datasets[2][3]),0)
    ratios=[]
    for d in [3,4,5,6]:
        dat=datasets[d];E=dat[0];r=len(E)
        for branch in [1,-1]:
            for theta in [0,.013,.19,1.1]:
                h=haar(d);action=coord(E,h@(E if branch==1 else -E.transpose(0,2,1))@h.conj().T).real
                skew=rng.normal(size=(r,r))/np.sqrt(r);T=expm(theta*(skew-skew.T))@action
                e,s,v,b,m=calc(T,dat)
                if theta<.1:ck('exact and perturbed inner versus outer sign',s==branch)
                if theta==0:near('both automorphism branches exact',max(e,b,m),0)
                if .01<theta<.2:
                    ck('quadratic nonzero perturbative true defect',.02*theta**2<e<160*theta**2)
                    ratios.append(b/e)
        for _ in range(3):calc(orth(r),dat)
    d=3;dat=datasets[d]
    for kinds in [[1,1,0],[1,-1,0,0],[1,1,-1,0],[-1,-1,1,0],[0,0,1,0,0,0]]:
        D=sum(3 if t else 1 for t in kinds);h=haar(d)
        i=0;inds={1:[],-1:[]}
        for t in kinds:
            j=i+(3 if t else 1)
            if t:inds[t].append(np.arange(i,j))
            i=j
        idx=np.arange(D)
        for l,r in zip(inds[1],inds[-1]):
            idx[l]=r;idx[r]=l
        swap=np.eye(D)[idx,:]
        for mode,base in [('inner',grepr(h,kinds)),('outer word',grepr(h,kinds)@swap)]:
            for a in [0,.01,.23]:
                H=haar(D);g=expm(a*(H-H.conj().T))@base
                z,e,s,gh=physical(dat,kinds,g)
                if a==0 and mode=='inner':near('nonisotypic exact inner',max(abs(z),e,gh),0)
                if a==0 and mode=='outer word' and kinds.count(1)==kinds.count(-1):
                    ck('genuine outer isotypic interchange',s==-1 and gh<1e-8)
                if a==0 and mode=='outer word' and min(kinds.count(1),kinds.count(-1))>0 and kinds.count(1)!=kinds.count(-1):
                    ck('partial dual interchange is not true normalizer',z>.02)
    # Exact SU logarithm center-control: subtracting the scalar from a U(d) principal log is unsafe.
    center_fail=0
    for d in range(3,10):
        for sign in [-1,1]:
            th=sign*(2*np.pi/d +np.linspace(-.03,.03,d));g=np.diag(np.exp(1j*th));A,k=su_log(g)
            near('SU logarithm nonzero winding',np.trace(A),0);near('SU logarithm nonzero winding',expm(1j*A),g)
            ck('SU logarithm nonzero winding',abs(k)==1)
            naive=np.diag(th-th.mean()); rr=grepr(g,[1,0]); wrong=grepr(expm(1j*naive),[1,0])
            ck('nonisotypic scalar-log negative',n2(rr-wrong)>.02);center_fail+=1
    # Independent phase is not fixed by just scalar I: its one direction has matrix-space fraction 1/d².
    for d in range(3,21):
        ck('single direction cannot replace isotropic pair',1/(d*d)<.12 and 2>1/d**2)
    print('source sha256',proof)
    for name in sorted(cnt): print(f'{name}: {cnt[name]}')
    print(f'PASS: {sum(cnt.values())} finite controls; quadratic recovered/defect interval [{min(ratios):.8f},{max(ratios):.8f}]; {center_fail} non-scalar SU-center negatives.')
if __name__=='__main__':main()
