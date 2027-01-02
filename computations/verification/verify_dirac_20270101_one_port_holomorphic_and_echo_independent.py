"""Independent combinatorial and direct linear-algebra checks. Not an asymptotic proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import math,json
import numpy as np

@lru_cache(None)
def dimension(mu,n):
    if n==0: return int(not sum(mu))
    return sum(dimension(row,n-1) for row in children(mu,n))
def children(mu,n):
    x=list(mu)+[0]*(n-len(mu)); return product(*(range(x[i+1],x[i]+1) for i in range(n-1)))
def R(n,m,k):
    if m<k:return F(0)
    return F(math.comb(m,k),math.comb(n+m-1,k))
def main():
    tables=0; echo=0;finite=0; rng=np.random.default_rng(2027)
    for N in range(2,7):
        for m in range(1,13):
            c=[F(0) for i in range(m+1)]
            for k0 in range(min(m,N)):
                lam=(m-k0,)+(1,)*k0; tot=dimension(lam,N)
                for row in children(lam,N):
                    c[m-sum(row)]+=F(dimension(row,N-1),tot);tables+=1
            for k in range(1,m+1):
                assert c[k]*F(k*k,m*m)==F(k,m)*(R(N,m,k)-R(N,m-N,k));echo+=1
            assert F(1,m)*(R(N,m,1)-R(N,m-N,1))<=F(1,N)
    for N in range(2,11):
        G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)); U=np.linalg.qr(G)[0]
        v=np.eye(N)[:,0]; V=np.eye(N)-np.outer(v,v); A=U[1:,1:]; p=np.poly(U); q=np.poly(A); ps=p[-1]*q[::-1].conj()
        assert np.max(abs(p-(np.r_[q,0]+np.r_[0,ps])))<1e-10
        for theta in np.linspace(.071,2*np.pi,4*N+1,endpoint=False):
            z=.72*np.exp(1j*theta); G=np.linalg.inv(np.eye(N)-z*U.conj().T)[0,0]
            B=1-1/G; BB=z*np.polyval(q,z)/(-p[-1]*np.polyval(q[::-1].conj(),z)); assert abs(B-BB)<5e-11
            finite+=1
        W=V@U
        for M in range(1,17):
            loss=N-np.linalg.norm(np.linalg.matrix_power(W,M),'fro')**2
            b=[np.vdot(v,U@np.linalg.matrix_power(W,j)@v) for j in range(M)]
            cens=M-sum((M-i)*abs(b[i-1])**2 for i in range(1,M)); assert abs(loss-cens)<1e-10
            for T in (1,2,4):
                if M%T:continue
                cols=np.array([np.linalg.matrix_power(U.conj().T,T*j)@v for j in range(M//T)]).T
                eff=np.minimum(1,4*np.maximum(0,np.linalg.eigvalsh(cols.conj().T@cols))).sum()
                assert loss<=T*eff+1e-10
    # Noncyclic dark angle and phase-defective sole radius examples.
    a=.37; s=.8*np.exp(.9j); s2=a**2/np.conjugate(s)
    th=np.linspace(0,6.1,19); assert np.max(abs(abs(a*np.exp(1j*th)-s)-abs(s/a)*abs(a*np.exp(1j*th)-s2)))<1e-12
    A=np.diag(np.exp(1j*np.array([.3,.7,.9])));V=np.diag(np.exp(1j*np.array([.3,.8,.8]))) # same det and same visible first angle, inequivalent hidden spectra
    assert abs(np.linalg.det(A)-np.linalg.det(V))<1e-12 and max(abs(np.poly(A)-np.poly(V)))>1e-4
    # Analytic exact-safe constants: e^-1/2 >= 1-1/2+1/8-1/48+1/384-1/3840.
    exp_bound=sum(F(-1,2)**q/math.factorial(q) for q in range(6)); low=F(3,2)*exp_bound*(F(1,2)-2*F(3585,100000))
    assert low>F(3895,10000) and low-F(20,123)>F(226,1000); assert F(43,1000)*F(44,7)*F(5,41)<F(33,1000)
    print(json.dumps({'branch_table_rows':tables,'exact_echo_coefficients':echo,'finite_Blaschke_radius_samples':finite,'Kac_chronological_checks':9*16,'lower_sine_intensity_gap_certified':str(low-F(20,123)),'adverse_noncyclic_same_det':True,'adverse_one_modulus_no_boundary':True},indent=2))
if __name__=='__main__':main()
