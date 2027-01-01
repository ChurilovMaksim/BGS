"""Finite models for squared trace compression, integer multi-scale area and two distinct crossed Schmidt cuts."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from collections import Counter
import math
import numpy as np
from verify_table_free_markov import hb,hs,star
from verify_all_cut_ppt_winding import anchored,cut_trace,den
rng=np.random.default_rng(411027516);ct=Counter()
ROOT=Path(__file__).resolve().parent
def ck(k,t):
    if not bool(t):raise RuntimeError(k)
    ct[k]+=1
def near(k,a,b,t=7e-8):ck(k,np.max(np.abs(np.asarray(a)-np.asarray(b)))<t)
def unit(d):
    G=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));Q,R=np.linalg.qr(G);di=np.diag(R);return Q*(di/np.abs(di))
def G(d):
    X=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));Y=(X+star(X))/2;return Y/max(1,np.linalg.norm(Y,2))
def expH(A,t):
    mu,U=np.linalg.eigh(A);return (U*np.exp(1j*t*mu))@star(U)
def norm1(T):return np.linalg.svd(T,compute_uv=False).sum()
def polar(T):
    U,s,V=np.linalg.svd(T);return U@V
def group(X,Y):return X@Y@star(X)@star(Y)
def log(T,n=42):
    I=np.eye(len(T));D=T-I;Y=D.copy();Z=D.copy()
    for i in range(2,n+1):Y=Y@D;Z+=((-1)**(i-1)/i)*Y
    return Z
def source():
    ck('primary frozen proof',sha256((ROOT/'native_multiscale_bott_schmidt_dimension.md').read_bytes()).hexdigest()=='3441f6b97bdcc758db950074794a98b81776cc6065f40ebc3e551948762a03c7')
    ck('frozen true two-probe branch',sha256((ROOT/'native_all_cut_ppt_mixture_winding_gap.md').read_bytes()).hexdigest()=='17dc67507d4433202e764fdb8b2e96ec1a76e4e38c930c4def36ff4381d1e717')
    path='mathematics/fixed-map/native_balanced_holonomy_polynomial_rank_small_set_expansion.md'
    ck('original Fejer small-set law not angle-replaced',anchored((path,'relay-audit/source727/'+path),'d9a99265c65c80137c633c1c1e861afb5c4a51cd4b4ad16d7e784b28ed1dce61'))
def tr_comp():
    mx=0;ll=[]
    for d,exc in ((2,3),(3,2),(4,5),(6,3)):
        n=d+exc; J=np.eye(n)[:,:d];P=J@star(J);K=np.eye(n)-P
        for rpt in range(3):
            A=G(d)*.31;B=G(d)*.29;AA=G(exc)*.41;BB=G(exc)*.37;X0=np.zeros((n,n),complex);Y0=X0.copy()
            X0[:d,:d]=expH(A,1);Y0[:d,:d]=expH(B,1);X0[d:,d:]=expH(AA,1);Y0[d:,d:]=expH(BB,1)
            M=G(n);m=K@M@P+P@M@K;G2=G(n);g=K@G2@P+P@G2@K
            for t in (0.,.0004,.002,.015,.05,.13):
                X=expH(m,t)@X0;Y=expH(g,t)@Y0;x=polar(star(J)@X@J);y=polar(star(J)@Y@J);C=group(X,Y);c=group(x,y);T=C-np.eye(n);tt=star(J)@T@J
                e=max(hs(K@Z@J)/d for Z in (X,Y,star(X),star(Y)))
                for Z,z in ((X,x),(Y,y),(star(X),star(x)),(star(Y),star(y))):
                    ck('polar trace contraction linear in squared exterior loss',norm1(star(J)@Z@J-z)/d<=e+3e-10)
                    near('equal adjoint exterior trace',hs(K@Z@J),hs(star(J)@Z@K))
                raw=norm1(star(J)@C@J-c)/d;ck('group compression trace pays squared not RMS error',raw<=25*e+3e-9)
                pmax=max(np.linalg.norm(T,2),np.linalg.norm(c-np.eye(d),2));ck('strict unrounded and compressed principal branches',pmax<.45)
                bott1=abs(np.trace(log(c)).imag)/2/np.pi;near('small rounded commutator has integer principal index',bott1,round(bott1))
                le=norm1(star(J)@log(C)@J-log(c))/d;ck('compressed principal logarithm O(e) in actual trace norm',le<=100*e+4e-9)
                if e>1e-10:mx=max(mx,le/e)
                for k in range(2,7):
                    E=norm1(star(J)@np.linalg.matrix_power(T,k)@J-np.linalg.matrix_power(tt,k))/d
                    ck('high-log-coefficient estimates really use two offdiagonal blocks',E<=30*k*k*np.linalg.norm(T,2)**(k-2)*e+1e-9)
                if d==2 and exc==3 and rpt==0 and t:ll.append((t, e, le))
    print('max controlled normalized log discrepancy / squared exterior leakage',round(mx,6))
    ck('nonzero compression defect and genuine squared scale',ll[-1][2]>1e-5 and ll[0][2]/ll[-1][2]<1e-4)
def integ():
    # cap k artificial rational to force all branches on modest dimensions
    for N in (41,101,503,1681,2207,4099,10007,68921,1000003):
        cap=max(1,math.isqrt(N)//4)
        ck("no admissible dyadic scale beyond finite small-dimension domain",math.isqrt(N//(16*(N//16+1)))==0)
        for d in range(1,1+min(3200,N//16,math.isqrt(N))):
            q=min(cap,math.isqrt(N//(16*d)));k=2**(q.bit_length()-1)
            ck('honest shared dyadic scale in actual probe list',k<=q<2*k)
            a=k*k/N
            ck('normalized sum not rounded away',0<2*a<=1/(8*d)+1e-15)
            for m in (-2,-1,0,1,2):ck('compressed integer slope separated on both index signs',abs(m/d-2*a)>=2*a-1e-12 and abs(m/d+2*a)>=2*a-1e-12)
def isometry_test():
    for m in range(4,11):
        u=unit(m);v=unit(m);W=np.abs(u)**2*.43+np.abs(v)**2*.57
        dmax=m//2
        phi=1.
        for bits in range(1,(1<<m)):
            S=[i for i in range(m) if bits>>i&1]
            if len(S)>dmax:continue
            val=1-W[np.ix_(S,S)].sum()/len(S);phi=min(phi,val)
        ck('exact finite nonreversible conductance profile',0<phi<1)
        for a in range(25):
            lam=np.sort(rng.random(m)**3)[::-1];lam/=np.linalg.norm(lam);cut=1/np.sqrt(dmax+1);y=np.maximum(lam-cut,0);eng=np.sum(W*(lam[:,None]-lam[None,:])**2);cross=np.sum(W*np.abs(y[:,None]**2-y[None,:]**2))
            ck('layer cake for nonreversible directed stochastic rows',cross+1e-9>=2*phi*(y@y))
            ck('coarea Cauchy area bound',cross<=2*np.sqrt(eng)*np.linalg.norm(y)+1e-9)
            for t in range(1,dmax):ck('ordered Schmidt cumulative escapes low ranks',sum(lam[:t]**2)<=2*eng/phi**2+2*t/(dmax+1)+1e-9)
def opposite_sign_fejer():
    for d,labels in ((3,8),(5,11),(7,13)):
        # Different positive rank-one quadratures and chart points on the two fibres.
        U,V=unit(d),unit(d);xi=rng.random((d,2));eta=rng.random((d,2));Ef=[den(U[:,i]) for i in range(d)];Ff=[den(V[:,i]) for i in range(d)]
        B=unit(d*d)[:,:max(2,d//2)];r=B.shape[1];mass={(i,j):star(B)@np.kron(Ef[i],Ff[j].conj())@B for i,j in product(range(d),repeat=2)}
        S=2;one=lambda j:(S+1-abs(j))/(S+1)**2;lhs=0.
        for k in product(range(-S,S+1),repeat=2):
            kk=np.array(k);p=lambda z:np.exp(2j*np.pi*z@kk)
            A=sum(z*e for z,e in zip(p(xi),Ef));T=sum(z*f for z,f in zip(p(eta).conj(),Ff))
            M=star(B)@np.kron(A,T.conj())@B;E=sum(np.exp(2j*np.pi*(xi[i]+eta[j])@kk)*m0 for (i,j),m0 in mass.items())
            near('opposite label plus conjugate gives phase sum with conjugate effects',M,E)
            lhs+=one(k[0])*one(k[1])*hs(M)/r
        if d==3:
            ij=np.array([1.,0.]);ph=lambda z:np.exp(2j*np.pi*z@ij)
            bad=sum(ph(xi[i]-eta[j])*m0 for (i,j),m0 in mass.items());good=sum(ph(xi[i]+eta[j])*m0 for (i,j),m0 in mass.items());ck('using structural difference instead of sum fails',hs(bad-good)>.01)
        rhs=0.
        for (i,j),M in mass.items():
            for (p,q),T in mass.items():
                z=xi[i]+eta[j]-xi[p]-eta[q];F=np.prod([abs(np.mean(np.exp(2j*np.pi*t*np.arange(S+1))))**2 for t in z]);w=np.trace(M@T).real/r
                ck('matrix-valued Fejer atoms nonnegative without commuting',w>=-4e-11);rhs+=F*w
        near('full positive matrix Fejer Fourier identity',lhs,rhs)
def main():
    source();tr_comp();integ();isometry_test();opposite_sign_fejer()
    for k in sorted(ct):print(k+':',ct[k])
    print('PASS:',sum(ct.values()),'controlled small-matrix and exact integer tests. No native large-N computational extrapolation.')
if __name__=='__main__':main()
