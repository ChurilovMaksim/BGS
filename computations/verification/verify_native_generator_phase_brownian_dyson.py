"""Finite eigenangle derivatives, degeneracy-current, IBP and compact-score controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
import json
import numpy as np


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


rng=np.random.default_rng(20261228)
checks=dict(gradient=0,hessian=0,gram=0,current_divergence=0,collision_current=0,
            uniform_ibp=0,compact_ibp=0,score_fisher=0,local_field=0)
worst=dict(gradient_error=0.,hessian_error=0.,gram_rows=0.,current_divergence_error=0.,
           collision_change_ratio=0.,uniform_ibp_error=0.,compact_ibp_error=0.,
           score_fisher_error=0.,local_field_excess=0.,local_pair_excess=0.)


def spectral(U):
    z,S=np.linalg.eig(U)
    idx=np.argsort(np.angle(z))
    z,S=z[idx],S[:,idx]
    th=np.angle(z)
    p=np.abs(S)**2
    return th,p


def field(theta, mixed=False):
    dif=theta[:,None]-theta[None,:]
    n=len(theta)
    F=np.sin(dif).sum(1)/n
    DF=-np.cos(dif)/n
    DF[np.diag_indices(n)]+=np.cos(dif).sum(1)/n
    if mixed:
        F+=0.4*np.sin(theta)
        DF[np.diag_indices(n)]+=0.4*np.cos(theta)
    return F,DF


def residual(U,mixed=False):
    th,p=spectral(U)
    F,DF=field(th,mixed)
    C=p.T@p
    val=float(np.sum(C*DF))
    for a in range(len(th)):
        for b in range(a+1,len(th)):
            val+=C[a,b]*(F[a]-F[b])/np.tan((th[a]-th[b])/2)
    return val,p@F,th,p,C


for n in (3,5,7,9):
    for _ in range(3):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        S,_=np.linalg.qr(X)
        true=np.linspace(-2.2,2.2,n)+rng.uniform(-0.02,0.02,n)
        U=(S*np.exp(1j*true))@S.conj().T
        th,p=spectral(U)
        C=p.T@p
        ge=max(np.max(np.abs(C.sum(0)-1)),np.max(np.abs(C.sum(1)-1)))
        worst["gram_rows"]=max(worst["gram_rows"],float(ge))
        require(ge<1e-10,"Gram doubly stochastic")
        checks["gram"]+=1
        h=2e-4
        div=0.
        for i in range(n):
            dp=np.ones(n,complex);dm=np.ones(n,complex)
            dp[i]=np.exp(1j*h);dm[i]=np.exp(-1j*h)
            Up=dp[:,None]*U;Um=dm[:,None]*U
            tp,pp=spectral(Up);tm,pm=spectral(Um)
            der=(tp-tm)/(2*h)
            second=(tp-2*th+tm)/h**2
            hs=np.array([sum(p[i,a]*p[i,b]/np.tan((th[a]-th[b])/2)
                             for b in range(n) if b!=a) for a in range(n)])
            eg=float(np.max(np.abs(der-p[i])))
            eh=float(np.max(np.abs(second-hs)))
            worst["gradient_error"]=max(worst["gradient_error"],eg)
            worst["hessian_error"]=max(worst["hessian_error"],eh)
            require(eg<2e-7 and eh<3e-6,"eigenangle derivatives")
            checks["gradient"]+=n
            checks["hessian"]+=n
            Jp=residual(Up,True)[1][i]
            Jm=residual(Um,True)[1][i]
            div+=(Jp-Jm)/(2*h)
        err=abs(div-residual(U,True)[0])
        worst["current_divergence_error"]=max(worst["current_divergence_error"],err)
        require(err<5e-6,"weighted current divergence")
        checks["current_divergence"]+=1

# Continuous current through a repeated eigenvalue, with different
# approaching eigenvectors inside the degenerate cluster allowed.
for n in (3,5,9):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    S,_=np.linalg.qr(X)
    k=(n+1)//2
    th=np.r_[np.full(k,-0.6),np.full(n-k,1.1)]
    U=(S*np.exp(1j*th))@S.conj().T
    F,_=field(th,True)
    J0=np.abs(S)**2@F
    d=rng.uniform(-1,1,n)
    for h in (1e-3,1e-5,1e-6):
        for sign in (-1,1):
            Ud=np.exp(1j*sign*h*d)[:,None]*U
            # At any nonzero generic h the cluster is split.
            thd,pd=spectral(Ud)
            Fd,_=field(thd,True)
            Jd=pd@Fd
            ratio=float(np.max(np.abs(Jd-J0))/h)
            worst["collision_change_ratio"]=max(worst["collision_change_ratio"],ratio)
            require(ratio<10,"continuous cluster current")
            checks["collision_current"]+=1

# A smooth two-label phase torus family with no degeneracy, exact
# common-rotation invariant test. Periodic quadrature of the full
# invariant phase measure and localized density score.
ang=0.53
U=np.array([[np.cos(ang),np.sin(ang)],[-np.sin(ang),np.cos(ang)]],complex)
# The residual is invariant under common phase, so integrate phase difference.
vals=[]
for alpha in np.linspace(-np.pi,np.pi,8192,endpoint=False):
    V=np.array([np.exp(1j*alpha),1])[:,None]*U
    vals.append(residual(V)[0])
e=abs(float(np.mean(vals)))
worst["uniform_ibp_error"]=e
require(e<1e-10,"uniform phase integration by parts")
checks["uniform_ibp"]+=1
nodes,weights=np.polynomial.legendre.leggauss(40)
prob=weights*(15/16)*(1-nodes**2)**2
require(abs(prob.sum()-1)<1e-13,"compact density normalization")
for eps in (0.03,0.2,0.5):
    scores=-4*nodes/(eps*(1-nodes**2))
    E1=float(np.dot(prob,scores))
    I=float(np.dot(prob,scores**2))
    e=max(abs(E1),abs(I-10/eps**2))
    worst["score_fisher_error"]=max(worst["score_fisher_error"],e)
    require(e<3e-8,"exact compact phase Fisher score")
    checks["score_fisher"]+=1
    r=0.
    score=0.
    for i,j in ((i,j) for i in range(len(nodes)) for j in range(len(nodes))):
        V=np.exp(1j*eps*np.array([nodes[i],nodes[j]]))[:,None]*U
        val,J,_,_,_=residual(V)
        q=prob[i]*prob[j]
        r+=q*val
        score+=q*np.dot(J,np.array([scores[i],scores[j]]))
    err=abs(r+score)
    worst["compact_ibp_error"]=max(worst["compact_ibp_error"],err)
    require(err<2e-9,"compact density weighted IBP")
    checks["compact_ibp"]+=1

# The local common-origin pair bound, including arbitrarily close labels.
# Smooth-ish compact tent-quartic f with known variation 2.
for n in (5,11,23):
    origin=np.linspace(0,n,400001,endpoint=False)
    def f(x):
        z=(x+n/2)%n-n/2
        return np.maximum(0,1-z*z)**2
    for d in (1e-6,1e-3,0.02,0.12,0.4,1.2):
        shift=n*d/(2*np.pi)
        a=f(-origin);b=f(shift-origin)
        local=np.mean(np.abs(a-b))
        bound=min(2.2/n,d/np.pi)
        e=float(local-bound)
        worst["local_field_excess"]=max(worst["local_field_excess"],e)
        require(e<2e-6,"local L1 shift")
        cot=abs(1/np.tan(d/2))
        w=local*cot
        # A fixed constant, not dimension/spacing dependent.
        bd=5*min(1,1/(n*d))
        worst["local_pair_excess"]=max(worst["local_pair_excess"],float(w-bd))
        require(w<=bd+2e-5,"local cotangent pair cancellation")
        checks["local_field"]+=1
print(json.dumps({"checks":checks,"worst":worst,"status":"PASS"},sort_keys=True))
