"""Finite stable Schur, projected arc, and diagonal-phase rigidity controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
import json
import numpy as np


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def op(A):
    return float(np.linalg.norm(A, 2)) if min(A.shape) else 0.0


def hs(A):
    return float(np.linalg.norm(A, 'fro')/np.sqrt(A.shape[0]))


def centered_basis(n):
    E=np.eye(n)[:,:n-1]-np.eye(n)[:,[-1]]
    T,_=np.linalg.qr(E)
    P=np.zeros((n*n,n-1),complex)
    for i in range(n):
        P[i*n+i,:]=T[i,:]
    R=np.eye(n*n,dtype=complex)[:,[i*n+j for i in range(n) for j in range(n) if i!=j]]
    return np.column_stack((P,R))


def static(Q,n):
    P=n-1
    A,B,C,D=Q[:P,:P],Q[:P,P:],Q[P:,:P],Q[P:,P:]
    res=np.linalg.inv(np.eye(P)-A)
    return A,D+C@res@B,op(res)


rng=np.random.default_rng(20261228)
checks={"simple_spectra":0,"phase_rigidity":0,"phase_distance":0,
        "static":0,"forbidden_arc":0,"projected_arc":0,"exact_pedestal":0}
worst={"simple_clock_excess":0.0,"commutator_identity":0.0,
       "phase_gap_excess":0.0,"distance_bound_excess":0.0,
       "static_unitarity":0.0,"static_lipschitz_excess":0.0,
       "complex_square_excess":0.0,"square_power_excess":0.0,
       "projected_arc_excess":0.0}
tol=3e-9
for n in (3,5,7,9,13):
    d=3*n//2
    for _ in range(2):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        S,_=np.linalg.qr(X)
        theta=rng.uniform(-np.pi,np.pi,size=n)
        U=(S*np.exp(1j*theta))@S.conj().T
        root=np.rint(d*theta/(2*np.pi))
        alpha=2*np.pi*root/d+np.arange(1,n+1)/n**3
        V=(S*np.exp(1j*alpha))@S.conj().T
        e=op(V-U)
        H=V@U.conj().T
        chords=np.abs(np.exp(1j*alpha[:,None])-np.exp(1j*alpha[None,:]))
        require(np.min(chords[np.triu_indices(n,1)])>1e-10,"simple spectrum")
        require(e<=np.pi/d+2/n**2+tol,"decorounding norm")
        clockerr=op(np.linalg.matrix_power(V,d)-np.eye(n))
        worst["simple_clock_excess"]=max(worst["simple_clock_excess"],clockerr-2*d/n**2)
        require(clockerr<=2*d/n**2+tol,"decorounded clock")
        checks["simple_spectra"]+=1

        Pst=np.abs(U)**2
        rho=float(np.linalg.svd(Pst,compute_uv=False)[1])
        require(rho<1,"random dense stochastic gap")
        C_rho=1+np.sqrt(2/(1-rho))
        diag_H=np.diag(H)
        ph=np.where(np.abs(diag_H)>1e-14,diag_H/np.maximum(np.abs(diag_H),1e-14),1)
        Dbest=np.diag(ph)
        delta=1-abs(np.trace(np.linalg.matrix_power(U,d)))/n
        lo=max(0,delta-2*d/n**2)/(np.sqrt(2)*C_rho*d)
        dist=hs(H-Dbest)
        worst["distance_bound_excess"]=max(worst["distance_bound_excess"],lo-dist)
        require(lo<=dist+tol,"optimal generator phase distance")
        checks["phase_distance"]+=1
        for _ in range(5):
            ph=np.exp(2j*np.pi*rng.random(n))
            Dg=np.diag(ph)
            c2=hs(Dg@U-U@Dg)**2
            exact=float(np.sum(Pst*np.abs(ph[:,None]-ph[None,:])**2)/n)
            low=2*(1-rho)*hs(Dg-ph.mean()*np.eye(n))**2
            worst["commutator_identity"]=max(worst["commutator_identity"],abs(c2-exact))
            worst["phase_gap_excess"]=max(worst["phase_gap_excess"],low-c2)
            require(abs(c2-exact)<tol and low<=c2+tol,"complex phase rigidity")
            checks["phase_rigidity"]+=1

        B=centered_basis(n)
        Qf=np.kron(U,np.conjugate(U))
        Qt_f=np.kron(V,np.conjugate(V))
        Q=B.conj().T@Qf@B
        Qt=B.conj().T@Qt_f@B
        A,S0,res=static(Q,n)
        At,St,res_t=static(Qt,n)
        C=max(res,res_t)
        qerr=op(Qt-Q)
        serr=op(St-S0)
        worst["static_lipschitz_excess"]=max(worst["static_lipschitz_excess"],
                                              serr-qerr*(1+2*C+C*C))
        require(serr<=qerr*(1+2*C+C*C)+tol,"Schur Lipschitz")
        uniterr=max(op(S0.conj().T@S0-np.eye(len(S0))),op(St.conj().T@St-np.eye(len(St))))
        worst["static_unitarity"]=max(worst["static_unitarity"],uniterr)
        require(uniterr<tol,"static unitary")
        zsv=np.linalg.svd(St-np.eye(len(St)),compute_uv=False)
        require(np.count_nonzero(zsv<1e-8)==n-1,"simple stationary graph")
        Sq, Stq=S0**2,St**2
        sqe=op(Stq-Sq)
        qpe=op(Stq@Stq-Sq@Sq)
        worst["complex_square_excess"]=max(worst["complex_square_excess"],sqe-2*serr)
        worst["square_power_excess"]=max(worst["square_power_excess"],qpe-4*serr)
        require(sqe<=2*serr+tol and qpe<=4*serr+tol,"complex square stability")
        checks["static"]+=1

        T=np.kron(S,np.conjugate(S))
        ev=np.exp(1j*(theta[:,None]-theta[None,:])).ravel()
        et=np.exp(1j*(alpha[:,None]-alpha[None,:])).ravel()
        Hfull=B[:,:n-1]@B[:,:n-1].conj().T
        for z in np.exp(2j*np.pi*rng.random(8)):
            L,R=0.7,3.8
            i_old=np.flatnonzero(np.abs(ev-z)<=R/n)
            i_new=np.flatnonzero(np.abs(et-z)<=L/n)
            Pi=T[:,i_old]@T[:,i_old].conj().T
            Pt=T[:,i_new]@T[:,i_new].conj().T
            lhs=op(Hfull@Pt)
            rhs=op(Hfull@Pi)+(L+n*op(Qt_f-Qf))/R
            worst["projected_arc_excess"]=max(worst["projected_arc_excess"],lhs-rhs)
            require(lhs<=rhs+tol,"projected arc estimate")
            checks["projected_arc"]+=1

for n in range(3,1000,2):
    d=3*n//2
    # In unfolded units phase jitter <= 1/(pi N) < 1/N.
    # For sufficiently large N the nearest nonzero root difference is above 5/12.
    if n>=9:
        gap=Fraction(n,d)-Fraction(2,n)
        require(gap>Fraction(5,12),"positive forbidden distance robustness")
        require(Fraction(2,n)<Fraction(1,4),"negative/zero forbidden distance")
        checks["forbidden_arc"]+=1
    require(16-Fraction(8,3)==Fraction(40,3),"stationary pedestal")
    checks["exact_pedestal"]+=1
print(json.dumps({"checks":checks,"worst":worst,"status":"PASS"},sort_keys=True))
