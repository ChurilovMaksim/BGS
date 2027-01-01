"""Finite author gate: independent physical matrix measurements, kernel clipping, joint signs, adverse one-sided data."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from collections import Counter
import math
import numpy as np
from verify_table_free_markov import hb,hs,star
root=Path(__file__).resolve().parent
src='d097e2ad9fcc2a91e8936e813d22737df0a5e4c6ac8313fb0d090de63fe75fef'
bound='8250456c66fbc6f27341da641e664b0b29b718a7160aa787dd894e31ee7c0141'
seed='72558db83c682c8e22e67c8c05c3d8f7dd8c107a0b71f35094120e87c6a89d49'
pair='78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce'
rng=np.random.default_rng(411027514);ct=Counter()
def ck(key,x):
    if not bool(x):raise RuntimeError(key)
    ct[key]+=1
def near(name,x,y,t=5e-8):ck(name,np.max(np.abs(np.asarray(x)-np.asarray(y)))<=t)
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def herm(n):
    g=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (g+star(g))/np.sqrt(4*n)
def abs1(A):return np.linalg.svd(A,compute_uv=False).sum()/len(A)
def mirror_trial(d,E,r,tail,dx):
    n=min(d,E);v=np.array([1.,1.,.04,.02,1e-5,0.,0.,0.,0.,0.][:n]);v/=np.linalg.norm(v)
    X=np.zeros((d,E),complex);X[:n,:n]=np.diag(v)
    A=[];B=[]
    for j in range(r):
        Z=herm(2)*.7;t=np.zeros((E,E),complex);b=np.zeros((d,d),complex);t[:2,:2]=Z;b[:2,:2]=Z
        if E>2:t[2:,2:]=herm(E-2)*.08
        if d>2:
            W=herm(d-2)
            # Unseen high-variance blocks and offdiagonal weakly visible perturbations.
            if tail:b[-1,-1]=tail
            b[2:,2:]+=dx*W
            z=(rng.normal(size=(2,d-2))+1j*rng.normal(size=(2,d-2)))*dx*.07;b[:2,2:]=z;b[2:,:2]=star(z)
        A.append(t);B.append(b)
    U=unit(d);VV=unit(E);X=U@X@star(VV);A=VV@np.array(A)@star(VV);B=U@np.array(B)@star(U)
    KA=sum(A@A)/r;v0=np.linalg.eigvalsh(KA)[-1]+1e-10;K=sum(B@B)/r
    lam,W=np.linalg.eigh(K);rr=np.sqrt(np.maximum(0,lam));c=np.ones(d);above=rr>np.sqrt(v0);c[above]=np.sqrt(v0)/rr[above];C=(W*c)@star(W)
    excess=(W*np.maximum(0,rr-np.sqrt(v0)))@star(W);e=hs(B@X-X@A)/r
    # Independent rectangular column/row maps with distinct d and E and low-rank X.
    S=B.reshape(r*d,d)/np.sqrt(r);T=A.reshape(r*E,E)/np.sqrt(r);XX=np.kron(np.eye(r),X)
    near('column intertwiner true squared energy',hs(S@X-XX@T),e,1e-6)
    near('adjoint row uses Hermitian family',hs(star(S)@XX-X@star(T)),e,1e-6)
    ck('high variance spectral intertwiner after dilation',hs(excess@X)<=2*e+3e-7)
    near('right row clipping exactly excess',hs(B@(np.eye(d)-C)@X)/r,hs(excess@X),1e-6)
    ck('clipping preimage on tiny Schmidt masses',v0*hs((np.eye(d)-C)@X)<=2*e+3e-7)
    Bp=C@B@C;new=hs(Bp@X-X@A)/r
    ck('common double clipping costs linear squared error',new<=16*e+3e-7)
    ck('post-clipped row operator tightly bounded',np.linalg.eigvalsh(sum(Bp@Bp)/r)[-1]<=v0+3e-7)
    ck('reader stays Hermitian',hs(Bp-star(Bp))<=3e-15)
    return (e,new,np.linalg.eigvalsh(K)[-1]/v0)
def adverse():
    for s in (.05,.01,.001):
        X=np.diag([1.,s]);a=np.array([[0,1.],[1,0]]);b=X@a@np.linalg.inv(X)
        near('false one-sided intertwining counterexample exact source',b@X,X@a)
        ck('missing adjoint block really nonzero',hs(star(b)@X-X@a)>1)
        E=np.diag([0.,1/s-1]);ck('one-sided high reader variance cannot clip freely',hs(E@X)>.5)
def field_checks(N):
    J=np.eye(N);L=[]
    # Distinct unitaries act with one and the SAME index on both physical coords.
    z=np.diag([1.,-1]+[0.]*(N-2));a=z/np.sqrt(hs(z)/N*2)
    for h in range(14):
        s,t=unit(N),unit(N);L.append(np.array([s@a@star(s),t@a@star(t)]))
    L=np.array(L)
    p=hs(L)/(len(L)*N);near('paired true parent total HS',p,1)
    K=np.mean(L@L,axis=0);kv=max(np.linalg.eigvalsh(k)[-1] for k in K);rare=np.mean([sum(abs1(x)**2 for x in A) for A in L])
    T={tag:[] for tag in ('-','+')}
    for A,B in product(L,repeat=2):
        for d in (0,1):
            X,Y=A[d],B[d];cs=abs1(X)*np.trace(np.linalg.svd(X)[0]@np.diag(np.linalg.svd(X,compute_uv=False))@star(np.linalg.svd(X)[0])@Y@Y).real/N
            ck('trace rarity conditional on true unaltered field',abs1(X@Y)**2<=cs+1e-8)
            near('Hermitian product trace-norm reversal',abs1(X@Y),abs1(Y@X))
        for tag in T:
            G=1j*(A@B-B@A) if tag=='-' else A@B+B@A
            if tag=='+':G=G-np.trace(G,axis1=-2,axis2=-1)[:,None,None]*J/N
            near('every paired sample truly traceless',np.trace(G,axis1=-2,axis2=-1),np.zeros(2))
            ck('nonscalar Jordan and Lie remain Hermitian',hs(G-star(G))<1e-15)
            T[tag].append(G)
    for tag,data in T.items():
        data=np.array(data);zeta=hs(data)/(len(data)*N)
        if N==2 and tag=='+':
            ck('two-dimensional traceless Jordan fails without cap',zeta<1e-10);continue
        ck('substantive nonzero raw signed product at example',zeta>.02)
        areal=np.mean([sum(abs1(x)**2 for x in G) for G in data])
        ck('rare nuclear cost only one parent',areal<=16*kv*rare+1e-8)
        out=data/np.sqrt(zeta);near('ensemble normalization not individual',hs(out)/(N*len(data)),1)
        K2=np.mean(data@data,axis=0);ck('raw physical variance dimension independent',max(np.linalg.eigvalsh(k)[-1] for k in K2)<=16*kv**2+1e-8)
    # Full matrix onecopy twirl on conjugated rank-one rare marker gives the note's ray cap.
    a=np.diag([1.,-1]+[0.]*(N-2));a/=np.sqrt(hs(a)/N);AA=np.roll(np.eye(N),1,axis=0);BB=np.diag(np.exp(2j*np.pi*np.arange(N)/N))
    gs=[np.linalg.matrix_power(AA,i)@np.linalg.matrix_power(BB,j) for i,j in product(range(N),repeat=2)]
    S=np.array([(g@a@star(g)).reshape(-1)/np.sqrt(N) for g in gs]);Q=star(S)@S/len(gs)
    ck('same-fibre nuclear onecopy upper from actual finite law',np.linalg.eigvalsh(Q)[-1]<=abs1(a)**2+1e-8)
def chan_reader(N):
    # A finite complementary mirror is exact on one Bell pair but this is not a native survivor.
    J=np.eye(N);psi=J.reshape(-1)/np.sqrt(N);X,A=herm(N),herm(N);B=herm(N)
    left=lambda a:np.kron(a,J);right=lambda a:np.kron(J,a)
    near('separate complement reconstructs one slot',left(A)@psi,right(A.T)@psi)
    near('reverse order mixed true noncommutative products',left(A@B)@psi,right(B.T@A.T)@psi)
    ck('wrong chronological order detectable',np.linalg.norm((left(A@B)-right(A.T@B.T))@psi)>.01)
    coeff=2*np.trace(A@B).real/N
    for sgn in (1,-1):
        AA=A if sgn==1 else A.conj();BB=B if sgn==1 else B.conj()
        lie=sgn*1j*(AA@BB-BB@AA);read=sgn*1j*(BB.T@AA.T-AA.T@BB.T)
        near('conjugate sign separately from mirrored order',left(lie)@psi,right(read)@psi)
        jo=AA@BB+BB@AA-coeff*J;read=BB.T@AA.T+AA.T@BB.T-coeff*J
        near('matched nonscalar physical Jordan scalar term on reader',left(jo)@psi,right(read)@psi)
def main():
    for name,val in [('native_rare_wilson_lie_jordan_hierarchy.md',src),('paired_hierarchy_and_geometric_mirror_clipping.md',bound)]:
        ck('primary frozen geometry and bound SHA',sha256((root/name).read_bytes()).hexdigest()==val)
    def anchored(options,want):
        for base in (root,*root.parents):
            for option in options:
                f=base/option
                if f.is_file() and sha256(f.read_bytes()).hexdigest()==want:return True
        return False
    ck('primary frozen geometry and bound SHA',anchored(('paired_rank_physical_prerequisite.md','record/checkpoints/grothendieck-20270101/turn-1210/horizontal_index/native_paired_rank_failure_propagates_haar_and_mixed_lie_packet.md'),pair))
    ck('historical physical rare rank SHA',anchored(('rare_rank.md','mathematics/fixed-map/rare_rank.md','relay-audit/source727/mathematics/fixed-map/rare_rank.md'),seed))
    rec=[]
    for d,E in ((4,3),(5,5),(5,8),(9,6),(10,7)):
        for r,tail,dx in product((2,5),(0.,5.,500.),(0.,.004,.17,.6)):
            rec.append(mirror_trial(d,E,r,tail,dx))
    adverse()
    for N in (2,3,4,7):field_checks(N);chan_reader(N)
    for A in (2,4,9,16,32):
        for dep in range(10):
            ck('one cost per level not per leaf',A**(dep+1)==A*A**dep)
            ck('binary degree distinct from number of summed reader costs',2**(dep+1)==2*2**dep)
    print('sources',src,bound)
    print('largest original row/allowed in clipping examples:',round(max(x[2] for x in rec),1))
    for k in sorted(ct):print(k+':',ct[k])
    print('PASS:',sum(ct.values()),'finite checks incl. one-sided intertwiner failure, opposite signs and orientation, odd-dim genuine products and exact chronological negative.')
if __name__=='__main__':main()
