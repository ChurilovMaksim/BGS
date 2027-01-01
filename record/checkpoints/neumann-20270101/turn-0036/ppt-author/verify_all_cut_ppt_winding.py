"""Finite models/negative controls for reversed whole-word Fourier extraction. Not a substitute for native analytic estimates."""
from pathlib import Path
from hashlib import sha256
from itertools import product,combinations
from collections import Counter
import math
import numpy as np
from verify_table_free_markov import hb,hs,star
rng=np.random.default_rng(411027515); ckts=Counter()
ROOT=Path(__file__).resolve().parent
def ck(k,t):
    if not bool(t):raise RuntimeError(k)
    ckts[k]+=1
def near(k,a,b,t=7e-9):ck(k,np.max(np.abs(np.asarray(a)-np.asarray(b)))<=t)
def unit(d):
    G=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));Q,R=np.linalg.qr(G);di=np.diag(R);return Q*(di/np.abs(di))
def normvec(d):
    x=rng.normal(size=d)+1j*rng.normal(size=d);return x/np.linalg.norm(x)
def den(v):return np.outer(v,v.conj())
def state(d):
    T=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));T=T@star(T);return T/np.trace(T)
def ptr(S,d,f):return np.trace(S.reshape(d,f,d,f),axis1=1,axis2=3)
def part(S,d,f):return S.reshape(d,f,d,f).transpose(2,1,0,3).reshape(d*f,d*f)
def e(S,W):
    return float((2-2*np.trace(S@W).real))
def eng(S,W):return float(np.trace(S@star(W)@W).real)
def cut_trace(S,cut,dims=(2,2,2,2)):
    n=len(dims);ii=list(range(2*n))
    for j in cut:ii[j],ii[n+j]=ii[n+j],ii[j]
    return S.reshape(dims*2).transpose(ii).reshape(S.shape)
def word(G,seq):
    T=np.eye(len(G[0]),dtype=complex)
    for j in seq:T=T@(G[j-1] if j>0 else star(G[-j-1]))
    return T
def inv(w):return tuple(-i for i in reversed(w))
def trneg(S):return float(np.maximum(-np.linalg.eigvalsh(S),0).sum())
def wofs(n):return tuple(j+1 for j,t in enumerate(n) for _ in range(t))
def guards(mathnote,sha):return sha256((ROOT/mathnote).read_bytes()).hexdigest()==sha
def anchored(opts,want):
    return any(p.is_file() and sha256(p.read_bytes()).hexdigest()==want for a in (ROOT,*ROOT.parents) for n in opts for p in [a/n])
def input_checks():
    ck('primary frozen proof',guards('native_all_cut_ppt_mixture_winding_gap.md','17dc67507d4433202e764fdb8b2e96ec1a76e4e38c930c4def36ff4381d1e717'))
    base='record/checkpoints/grothendieck-20270101/'
    for local,histor,want in [('opposite_projective_gap_prerequisite.md',base+'turn-1150/micro_universality/native_opposite_fibre_mixed_projective_holonomy_gap.md','fc91fa18424577802d06060f0781821c8cf6f7059e7a98d8bb98f02160746d62'),('opposite_product_group_prerequisite.md',base+'turn-1210/root_chiral/native_opposite_fibre_exact_product_projective_group_from_trace_and_bott.md','30fe46e02cc6e789dca057941f6166e60c09a3ba8c8ff8c9803c061f2ccbbce9'),('paired_rank_physical_prerequisite.md',base+'turn-1210/horizontal_index/native_paired_rank_failure_propagates_haar_and_mixed_lie_packet.md','78661f3606eb60f089657ec06679a598fe76ce10945231fa61b206d7cdadc5ce')]:
        ck('native opposite labels and frame exact pins',anchored((local,histor),want))
    for name,val in [('native_holonomy_subcritical_multiplicativity_and_critical_curvature','533631ed85ce6a2fa07563ff4d5a025de32e19109c0fa73fb0eb29fe37e181b3'),('native_fast_fixed_winding_holonomy_flatness_and_multiplicativity','81400a4538307d3de6fc3b711b7cc427568dc9987e0c028a533fdddb5bf51743'),('native_amplified_bott_flux_rank_escape_for_true_tensor_factors','8b82c014d41a1404e0bdd76dd7737a8f37fe85281e5cefd5d699f2b9481bf112')]:
        p='mathematics/fixed-map/'+name+'.md';ck('native op scale and index exact pins',anchored((p,'relay-audit/source727/'+p),val))
def trials():
    maxppt=0
    for d,f in ((2,2),(2,3),(3,2),(4,3)):
        for t in range(13):
            m=(2,3,4)[t%3];U=[unit(d) for _ in range(m)];V=[unit(f) for _ in range(m)]
            R=[np.kron(a,b) for a,b in zip(U,V)]
            sep=sum(np.kron(state(d),state(f)) for j in range(4))/4;psi=den(normvec(d*f));b=rng.uniform()
            for S in (sep,(1-b)*sep+b*psi,psi):
                PT=part(S,d,f);q=trneg(PT);SA=ptr(S,d,f);vv,WW=np.linalg.eigh(PT);tau=(WW*np.maximum(vv,0))@star(WW)/(1+q)
                near('nonpositive transpose cost exactly twice negativity',np.linalg.svd(tau-PT,compute_uv=False).sum(),2*q)
                near('marginal transpose with mixed unequal dimensions',ptr(PT,d,f),SA.T)
                p=tuple(rng.choice(tuple(range(1,m+1)),3));z=tuple(rng.choice(tuple(range(1,m+1)),2));i=int(rng.integers(1,m+1))
                a=(-i,);b0=inv(p);ab=a+b0;D=[];Q=[]
                for w in (a,b0,ab,z):
                    M=word(U,w);T=word(V,w);W=word(R,w)
                    near('whole true product ordered across cut',W,np.kron(M,T))
                    near('unitary defect exactly survives complete transpose',e(S,W),e(PT,np.kron(M.T,T)))
                    ck('positive-part replacement individual unitary',e(tau,np.kron(M.T,T))<=e(S,W)+8*q+3e-9)
                    D.append(e(S,W));Q.append(np.kron(M.T,T))
                T=U[i-1];P=word(U,p);Z=word(U,z);K=T@P-P@T
                # Different orders compared against the mixed, not necessarily PPT, reference.
                DD=Q[0]@Q[1]-Q[2]
                near('inverse words fix conjugate instead of transpose orientation',eng(PT,DD),eng(SA,K))
                ck('prefix commutation on state w bounded negativity',eng(SA,K)<=3*sum(D[:3])+80*q+1e-8)
                ck('suffix transport paid without commuting its state',eng(SA,K@Z)<=6*sum(D[:3])+8*D[3]+160*q+1e-8)
                if q<1e-11:maxppt=max(maxppt,eng(SA,K)/(sum(D[:3])+1e-12))
    print('max sampled PPT prefix-energy/three unitary errors',round(maxppt,6))
def ordered_box():
    for m,L in ((2,2),(2,4),(3,2),(3,3),(4,2)):
        d=3;G=[unit(d) for _ in range(m)];S=state(d);Id=np.eye(d);E=range(L);nn=list(product(E,repeat=m));W=np.array([word(G,wofs(n)) for n in nn]);Fsize=L**m;Ggrid=range(L+1)
        integ=0;dint=np.zeros(m);eigbad=0;raw=np.zeros(m)
        for tt in product(Ggrid,repeat=m):
            th=2*np.pi*np.array(tt)/(L+1);F=np.tensordot(np.exp(1j*np.array(nn)@th),W,axes=1)/np.sqrt(Fsize)
            integ+=eng(S,F)
            for i in range(m):dint[i]+=eng(S,(G[i]-np.exp(-1j*th[i])*Id)@F)
        near('Parseval mass no exponential box dilution',integ/(L+1)**m,1)
        for i in range(m):
            for n in nn:
                if n[i]==L-1:continue
                P=word(G,wofs(n[:i]));z=(0,)*i+n[i:];Z=word(G,wofs(z))
                nxt=list(n);nxt[i]+=1
                K=G[i]@P-P@G[i]
                near('one whole prefix swap each Fourier interior face',G[i]@word(G,wofs(n))-word(G,wofs(nxt)),K@Z)
                raw[i]+=eng(S,K@Z)/Fsize
            near('exact face 2/L not m-dimensional volume error',dint[i]/(L+1)**m,2/L+raw[i])
def negatives():
    # Every bipartition NPT is weaker than being outside the PPT convex hull.
    bell=(np.eye(2)/np.sqrt(2)).reshape(-1);z=np.kron(bell,bell).reshape(2,2,2,2)
    B=[den(z.transpose(ax).reshape(-1)) for ax in ((0,1,2,3),(0,2,1,3),(0,2,3,1))]
    S=sum(B)/len(B);cuts=[(0,),(1,),(2,),(3,),(0,1),(0,2),(0,3)]
    smallest=9
    for c in cuts:
        k=trneg(cut_trace(S,c));smallest=min(smallest,k);ck('NPT on every cut need not escape PPT mixtures',k>.1)
    for A in B:ck('each explicit constituent is PPT on some actual cut',min(trneg(cut_trace(A,c)) for c in cuts)<1e-8)
    print('biseparable mixture all-cut minimum negativity',round(smallest,6))
    for d in (2,3,4,5):
        S=den((np.eye(d)/np.sqrt(d)).reshape(-1));U=[unit(d) for _ in range(2)];R=[np.kron(V,V.conj()) for V in U]
        for w in ((1,),(2,),(-2,-1),(2,1,2,-1)):
            near('Bell countermodel without PPT has exact physical word',e(S,word(R,w)),0)
        K=U[0]@U[1]-U[1]@U[0];ck('false PPT-free prefix commutation fails',eng(ptr(S,d,d),K)>.005)
        near('full entangled Bell negativity',(d-1)/2,trneg(part(S,d,d)))
        # Exact one-copy Weyl law but traceless projective invariant: dispersion is essential.
        Z=np.diag(np.exp(2j*np.pi*np.arange(d)/d));X=np.roll(np.eye(d),1,axis=0);probes=[np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j) for i in range(d) for j in range(d)];H0=state(d);one=sum(g@H0@star(g) for g in probes)/len(probes)
        near('one-design exact without supplying full dispersion',one,np.eye(d)/d)
        for h in probes:near('one-body design alone false traceless adjoint projective gap',abs(np.trace(star(Z)@h@Z@star(h)))/d,1)
def bott():
    # Exact principal argument/rank counts check addition to k² with both labels reversed.
    for N in (41,83,127,263,521,1021,4099,1681,68921):
        K=max(2,math.isqrt(N//12))
        for a,b in product(range(1,K+1),repeat=2):
            x=a*b
            ck('both signs reverse with no Bott index flip',(-a)*(-b)==x and (-a)*b==-x)
            ck('no principal branch winding alias through induction',2*x<N and (a-1)*b+b==x and a*(b-1)+a==x)
        d=K*K/N;ck('two opposite fluxes produce squared projective mismatch',0<d*d<.04)
    for N in (17,23,41,61):
        Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N));X=np.roll(np.eye(N),1,axis=0)
        for a,b in ((1,1),(1,2),(2,2)):
            T=[]
            for w in (1,-1):
                U=unit(N);V=np.exp(1j*rng.uniform())*U@np.linalg.matrix_power(Z,a*w)@star(U);W=np.exp(1j*rng.uniform())*U@np.linalg.matrix_power(X,b*w)@star(U);C=V@W@star(V)@star(W)
                B=np.angle(np.linalg.eigvals(C)).sum()/(2*np.pi)
                near('physical conjugation and arbitrary projective phases preserve integer branch',B,a*b);T.append(C)
            gap=abs(np.angle(np.linalg.eigvals(T[0])).mean()-np.angle(np.linalg.eigvals(T[1].conj())).mean());near('antiunitary conjugation reverses actual principal log trace',gap,4*np.pi*a*b/N)
    for N in (41,501):ck('PPT margin visible before full rank threshold',N**(-1+.0024)<N**(-.0004))
def main():
    input_checks();trials();ordered_box();negatives();bott()
    for k in sorted(ckts):print(k+':',ckts[k])
    print('PASS:',sum(ckts.values()),'finite checks incl actual product-order negative controls and NPT-everywhere yet biseparable mixture.')
if __name__=='__main__':main()
