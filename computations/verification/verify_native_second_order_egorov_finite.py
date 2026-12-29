#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
import json

def norm2(a):
    return float(np.linalg.norm(a,'fro')/np.sqrt(len(a)))

def weyl(n,a,b):
    z=np.exp(2j*np.pi*a*np.arange(n)/n)
    X=np.roll(np.eye(n,dtype=complex),b,axis=0)
    return np.exp(-1j*np.pi*a*b/n)*z[:,None]*X

def coeffs(A):
    n=len(A); r=range(-(n-1)//2,(n-1)//2+1)
    return {(a,b):np.vdot(weyl(n,a,b),A)/n for a in r for b in r}

def exp_herm(H,t):
    e,v=np.linalg.eigh(H)
    return (v*np.exp(1j*t*e))@v.conj().T

def fixture(n,seed):
    rng=np.random.default_rng(seed)
    H=np.zeros((n,n),complex)
    for a,b in [(1,0),(0,1),(1,1),(2,-1),(2,0)]:
        c=rng.normal()+1j*rng.normal()
        W=weyl(n,a,b)
        H+=.2*(c*W+np.conj(c)*W.conj().T)
    D=exp_herm(H,1/n)*np.exp(1j*.23)
    dh=coeffs(D)
    weighted=sum((a*a+b*b)*abs(c)**2 for (a,b),c in dh.items())
    grads=[]
    graderr=0.
    for a0,b0 in [(1,0),(0,1)]:
        W=weyl(n,a0,b0)
        q=norm2(W@D-D@W)**2
        qhat=sum(4*np.sin(np.pi*(a0*b-b0*a)/n)**2*abs(c)**2 for (a,b),c in dh.items())
        graderr=max(graderr,abs(q-qhat))
        assert abs(q-qhat)<1e-13
        grads.append(q)
    assert weighted<=n*n/16*sum(grads)+1e-13
    tr=np.trace(D)/n
    centered=norm2(D-tr*np.eye(n))**2
    assert abs(centered-(1-abs(tr)**2))<1e-12
    E=D*np.conj(tr/abs(tr))
    Hc=n*(E-E.conj().T)/(2j)
    assert abs(np.trace(Hc))<1e-12
    err=norm2(exp_herm(Hc,1/n)-E)
    bnd=np.linalg.norm(E-np.eye(n),2)*norm2(E-np.eye(n))
    assert err<=bnd+1e-13
    hc=coeffs(Hc)
    Hlow=sum(c*weyl(n,a,b) for (a,b),c in hc.items() if max(abs(a),abs(b))<=2)
    tail=norm2(Hc-Hlow)
    tailbound=np.sqrt(sum((a*a+b*b)*abs(c)**2 for (a,b),c in hc.items()))/2
    assert tail<=tailbound+1e-12
    assert norm2(exp_herm(Hc,1/n)-exp_herm(Hlow,1/n))<=tail/n+1e-12
    # Finite velocity identity on random simple unitaries, not QE.
    M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q,_=np.linalg.qr(M)
    phases=np.linspace(-2.2,2.2,n)
    U=(Q*np.exp(1j*phases))@Q.conj().T
    V=exp_herm(Hlow,1e-5/n)@U
    actual=np.sort(np.angle(np.linalg.eigvals(V)))
    velocities=np.real(np.diag(Q.conj().T@Hlow@Q))/n
    velerr=np.max(np.abs((actual-phases)/1e-5-velocities))
    assert velerr<1e-5
    return (graderr,err,velerr)
def main():
    rows=[fixture(n,seed+100*n) for n in (9,17,25,41) for seed in range(6)]
    a=np.asarray(rows)
    print(json.dumps({'status':'PASS','fixtures':len(rows),'max_gradient_identity_error':a[:,0].max(),'max_phase_approximation_error':a[:,1].max(),'max_velocity_control_error':a[:,2].max()}))
if __name__=='__main__':
    main()
