if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite controls for Palm mass charging and the ghost-hole comparator.
No finite test proves Dyson limits, a UI assertion, or the native BGS target.
Prints a stable JSON receipt; failures survive python -O.
"""
import cmath, itertools, json, math
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
def need(test, msg):
    if not test: raise RuntimeError(msg)
def comps(n, k):
    if k==1:
        yield (n,); return
    for j in range(n+1):
        for v in comps(n-j,k-1): yield (j,)+v

def main():
    stats={}; count=0; nontrivial=0
    for n in range(1,21):
        for j in range(1,5):
            for m in range((n+1)//2, n+1):
                for v in comps(m,j):
                    achieved=sum(x for x in v if 4*j*x>=n)
                    need(4*achieved>=n,"local retained mass")
                    nontrivial+=achieved<m
                    count+=1
    stats["integer_capacity_cases"]=count
    stats["nonempty_low_mass_cases"]=nontrivial
    rng=np.random.default_rng(625196)
    cases=0
    for _ in range(6000):
        b=rng.integers(1,8); j=rng.integers(1,15); n=rng.integers(1,50,size=b)
        v=np.stack([rng.multinomial(int(ni),rng.dirichlet(np.ones(j))) for ni in n])
        w=v.sum(0)+rng.integers(0,4,size=j)
        # Some blocks have at least half the labels in at most L heavy bins even if L << j.
        left=0;charged=np.zeros(j,dtype=int)
        for ni,row in zip(n,v):
            I=np.flip(np.argsort(row)); cs=np.cumsum(row[I])
            L=int(np.searchsorted(cs,(ni+1)//2)+1)
            th=ni/(4*L)
            reach=int(row[I[:L]][w[I[:L]]>=th].sum())
            need(4*reach>=ni,"shared-bin lower mass")
            left+=ni*th**2
            charged+=np.where(w>=th,row,0)
        need(np.all(charged<=w),"labels used twice")
        need(left<=4*np.sum(w**3)+1e-7,"Orlicz quadratic charging")
        cases+=1
    stats["joint_disjoint_label_tests"]=cases
    count=0
    for n,h in itertools.product(range(1,150),(F(0),F(1,997),F(1,7),F(1),F(9,5),F(100))):
        for q in range(0,22):
            if 576*q*q*(1+h*n)>=n*n:
                need(n<=24*q+576*h*q*q,"quadratic inverse")
            tup=(n*n/(1+h*n),(n+1)**2/(1+h*(n+1)))
            need(tup[0]<tup[1],"threshold monotonicity")
            count+=1
    stats["inverse_threshold_exact"]=count
    # Finite Fourier coefficient subspace of P(z)polynomials, not Gram approximation in real space.
    proj=coeff=holes=0; wrong_var=False
    for T,d,n,a in itertools.product([3,5,7],[1,2,3],[8,11],[.87,.997]):
        M=n+d*T
        W=np.zeros((M,n))
        for j in range(n):
            for h in range(d+1):W[j+T*h,j]=math.comb(d,h)*(-a**T)**(d-h)
        Q=np.linalg.qr(W, mode="reduced")[0]
        D=np.eye(M)-Q@Q.T
        need(np.linalg.norm(D@D-D)<1e-10 and abs(D.trace()-T*d)<1e-9,"defect rank")
        proj+=1
        for m in range(1,min(9,n)):
            A=np.pad(Q,[(m,0),(0,0)])
            Q0=np.pad(Q,[(0,m),(0,0)])
            leak=A-Q0@(Q0.T@A)
            ev=np.trace(Q0.T@A)
            if m%T:need(abs(ev)<1e-9,"ghost symmetry")
            elif abs(ev)>1e-4:wrong_var=True
            need(abs(np.linalg.norm(leak,'fro')**2)<=m+1e-8,"determinantal variance")
            coeff+=1
        for j in range(T):
            z0=a*cmath.exp(2j*np.pi*j/T)
            for theta in [0,.001,.005,.01]:
                z=cmath.exp(1j*(2*np.pi*j/T+theta))
                x=np.array([z**u for u in range(M)])
                # Bound via evaluation at holomorphic pinned zero, not a naive ambient density floor.
                observed=np.linalg.norm(x@Q)**2
                upper=M*((M*abs(z-z0))**d/math.factorial(d))**2
                need(observed<=upper+1e-9,"Taylor evaluation")
                holes+=1
    need(wrong_var,"negative control: trace at T need not have zero mean")
    stats.update(polynomial_defect_tests=proj,shift_leakage_tests=coeff,holomorphic_hole_tests=holes)
    # Exact disjoint weak-sign chamber monotonicity in a real rational 1/r mock, and true finite cot brackets.
    pair=0
    for N in [11,23,41,97]:
        r=np.arange(1,N,dtype=float);k=(np.pi/N)/np.tan(np.pi*r/N)
        for i,j in itertools.product(range(len(r)), repeat=2):
            need((r[i]-r[j])*(k[i]-k[j])<=1e-12,"mixed sign/internal ordering")
            need((F(i+1)-F(j+1))*(1/F(i+1)-1/F(j+1))<=0,"rational order")
            pair+=1
    stats["pair_dissipation_checks"]=pair
    # Multiple-corner spectral subspace comparisons, including a noncommuting two-increment path.
    block=0;noncomm=0; improved=0
    for n0,rank in [(11,2),(15,3),(20,5)]:
        for tt in [1.0e-5,1.0e-4,9.0e-4]:
            for seed in range(6):
                A=[]
                for b in range(2):
                    Z=(rng.standard_normal((n0,n0))+1j*rng.standard_normal((n0,n0)))/np.sqrt(2*n0)
                    A.append((Z+Z.conj().T)/2)
                H0,H1=[np.sqrt(tt)*H for H in A]
                B=expm(1j*H0)@expm(1j*H1)
                H=H0+H1
                angle=.19*(seed-2)
                D=np.exp(1j*np.r_[angle+np.arange(rank)*1e-9,
                                angle+np.linspace(.52, 2*np.pi-.52,n0-rank)])
                W=B*D[None,:]
                vals,vec=np.linalg.eig(W)
                order=np.argsort(np.abs(vals*np.exp(-1j*angle)-1))[:rank]
                eps=np.linalg.norm(B-np.eye(n0),2)
                g=.49
                need(eps<g/2,"small perturbation regime")
                # Complex normal eigenvectors, QR for repeated-nearby numerical stability.
                Q=np.linalg.qr(vec[:,order])[0]; P=Q@Q.conj().T; P0=np.eye(n0)[:,:rank]
                Pp=P0@P0.T
                l,e=np.linalg.eigh(P0.T@P@P0)
                V=P@P0@(e*(1/np.sqrt(l)))@e.conj().T
                need(np.linalg.norm(V.conj().T@V-np.eye(rank))<2e-8,"polar isometry")
                dv=np.linalg.norm(P-Pp,2)
                need(np.linalg.norm(P0.T@V-np.eye(rank),2)<=dv**2+1e-8,"quadratic normalization")
                comp=V.conj().T@W@V
                ordinary=P0.T@W@P0
                need(np.linalg.norm(comp-ordinary,2)<=4*dv**2+3*dv*eps+1e-8,"compression price")
                x=np.sort(np.angle(vals[order]*np.exp(-1j*angle)))
                y=np.linalg.eigvalsh(H[:rank,:rank])
                price=4*dv**2+3*dv*eps+np.linalg.norm(B-np.eye(n0)-1j*H,2)+2*rank*1e-9+5*eps**3
                need(np.max(np.abs(x-y))<=price+1e-8,"angle matching")
                improved+=np.max(np.abs(x-y))>1e-8
                noncomm+=np.linalg.norm(H0@H1-H1@H0)>1e-8
                block+=1
    need(noncomm==block and improved==block,"adverse exact agreement / commuting proxies")
    stats.update(block_polar_tests=block,noncommuting_block_controls=noncomm,nonzero_cloud_bias_controls=improved)
    # Stable Hermite recurrences / diagonal O(sqrt(r)), plus non-Gaussian cutoff and Hermite-source diagnostics.
    herm=0
    for rr in [1,2,3,7,17,51,100]:
        x=np.linspace(-2*np.sqrt(2*rr)-1,2*np.sqrt(2*rr)+1,201)
        f=np.pi**(-.25)*np.exp(-x*x/2); prev=np.zeros_like(f); den=np.zeros_like(f)
        for i in range(rr):
            den+=f*f;f,prev=(np.sqrt(2)*x*f-np.sqrt(i)*prev)/np.sqrt(i+1),f
        need(np.all(den<=np.exp(2)*np.sqrt(rr/(4*np.pi))+1e-10),"oscillator heat kernel bound")
        need(abs(np.trapezoid(den,x)-rr)<.025,"Hermite rank integration")
        herm+=len(x)
    stats["Hermite_density_samples"]=herm
    fit=0;alias=0
    for T in [7,11,17,23]:
        for L in range(1,min((T-1)//2,6)+1):
            j=np.arange(T);m=np.arange(1,L+1);base=np.exp(2j*np.pi*np.outer(j,m)/T)
            pref=(rng.standard_normal(L)+1j*rng.standard_normal(L))*1.e-6
            off=np.array([-.000002,-.000001, .000001,.000002])
            Dm=np.exp(1j*np.outer(m,off)).sum(1)
            v0=.19/(T*len(off))
            orig=(rng.standard_normal(L)+1j*rng.standard_normal(L))*.21
            targets=orig+np.exp(1j*m*v0)*(1j*m*T*Dm)*pref
            gamma=np.zeros(L,dtype=complex)
            for _ in range(9):
                v=2*(base.conj()@gamma).real
                obs=(base*np.exp(1j*np.outer(v,m))).sum(0)/(1j*m*T)
                gamma+=pref-obs
            ang=2*np.pi*j/T+2*(base.conj()@gamma).real+v0
            x=(np.exp(1j*np.outer(ang,m)).sum(0)*Dm+orig)
            need(np.max(np.abs(x-targets))<5e-12 and
                 abs(np.sum(ang-2*np.pi*j/T)-T*v0)<4e-14,"cloud-only prefix and mean-shift determinant")
            fit+=L
        # Alias if one mistakenly takes T=2L at even T: map (imaginary Nyquist coeff) invisible.
        K=T+1; v=2*(1j*np.exp(-1j*np.pi*np.arange(K))).real
        need(np.max(abs(v))<1e-12,"missing true 2L<T guard")
        alias+=1
    stats.update(complex_cloud_fit_controls=fit,nyquist_adverse=alias)
    bands=0
    for N in [501,2201,8001,21101]:
        T=7;r=4;angles=np.arange(T)*2*np.pi/T+np.sin(np.arange(T))*.012
        m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1)
        w=16*np.maximum(0,1-4*np.abs(m/N-1.5))**2
        C=r*np.exp(1j*np.outer(m,angles)).sum(1)
        ans=np.dot(w,abs(C)**2)/(N*T*r*r)
        need(abs(ans-8/3)<1.2e-2,"signed full cloud contrast")
        bands+=1
    stats["canonical_band_quadratures"]=bands
    print(json.dumps({"result":"PASS","controls":{k:int(v) for k,v in stats.items()},"scope":"finite kernels and adverse examples only; not an asymptotic proof"},indent=2,sort_keys=True))
    return stats
if __name__=="__main__":
    main()
