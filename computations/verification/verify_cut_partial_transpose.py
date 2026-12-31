"""Finite dense-matrix controls of the one-reader partial-transpose lemma.

Not a simulation of native holonomy. Inputs: all matrices generated below
with fixed seed; arithmetic: complex128. Fails closed under Python -O.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:
    raise RuntimeError("verification requires assertions enabled")
import json
import numpy as np


def main():
    rng = np.random.default_rng(411713)

    def adj(a):
        return a.conj().T

    def unit(n):
        q, r = np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        return q*(np.diag(r)/np.abs(np.diag(r)))[None,:]

    def proj(n):
        v = unit(n)[:,:max(1,n//2)]
        return v@adj(v)

    def dens(n):
        a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        y=a@adj(a)
        return y/np.trace(y)

    def root(a):
        l,v = np.linalg.eigh((a+adj(a))/2)
        return (v*np.sqrt(l.clip(min=0)))@adj(v)

    num = ppt = npt = bell = 0
    max_ratio = trans_err = ppt_ratio = max_sign_resid = 0.
    bell_min = 1.
    for d in [2,3,4,5,7]:
        I=np.eye(d)
        exact_bell = I.reshape(-1)/np.sqrt(d)
        exact_bell = np.outer(exact_bell,exact_bell.conj())
        for t in range(90):
            P=proj(d); Q=proj(d)
            E=.94*proj(d)+.03*I; F=.82*proj(d)+.13*I
            case=t%6
            if case==0:
                sig=exact_bell; E=P.T; F=Q.T; bell+=1
            elif case==1:
                u=unit(d); v=unit(d)
                sig=sum(np.kron(np.outer(u[:,i],u[:,i].conj()),
                                np.outer(v[:,i],v[:,i].conj())) for i in range(d))/d
            elif case==2:
                sig=sum(np.kron(dens(d),dens(d)) for _ in range(4))/4
            elif case==3:
                alpha=1/(d+1)+(-1 if (t//6)%2 else 1)*1e-5
                sig=alpha*exact_bell+(1-alpha)*np.eye(d*d)/(d*d); E=P.T; F=Q.T
            elif case==4:
                sig=dens(d*d)
            else:
                sig=.92*exact_bell+.08*dens(d*d); E=.97*P.T+.01*I; F=.95*Q.T+.02*I
            tau=sig.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d)
            l,v=np.linalg.eigh(tau)
            neg=float(np.maximum(-l,0).sum())
            tmp=(v*l.clip(min=0))@adj(v)/(1+neg)
            diff=np.linalg.eigvalsh(tmp-tau)
            assert abs(sum(abs(diff))-2*neg)<2e-12
            K=P@Q-Q@P; J=E@F-F@E; Jp=E.T@F.T-F.T@E.T
            assert np.linalg.norm(Jp+J.T)<1e-12
            TR=lambda a: np.trace(a).real
            lift=lambda a: np.kron(a,I)
            W=lambda p,e: np.kron(p,I-e)+np.kron(I-p,e)
            err=max(0.,TR(sig@W(P,E)))
            err2=max(0.,TR(sig@W(Q,F)))
            assert abs(err-TR(tau@W(P,E.T)))<2e-12
            assert abs(err2-TR(tau@W(Q,F.T)))<2e-12
            z2=max(0.,TR(sig@lift(adj(K)@K)))
            sep0=lift(K)+np.kron(I,J)
            sep1=lift(K)+np.kron(I,Jp)
            sq0=max(0.,TR(sig@adj(sep0)@sep0))
            sq1=max(0.,TR(tmp@adj(sep1)@sep1))
            assert sq0<=(2*np.sqrt(err)+2*np.sqrt(err2))**2+1e-12
            assert sq1<=(2*np.sqrt(err+2*neg)+2*np.sqrt(err2+2*neg))**2+1e-12
            L=np.trace(sig@lift(adj(K))@(lift(K)-np.kron(I,J)))
            R=np.trace(tau@lift(adj(K))@sep1)
            trans_err=max(trans_err,abs(L-R))
            source=np.trace(sig@lift(adj(K))@sep0)
            max_sign_resid=max(max_sign_resid,abs(source+R-2*z2))
            assert abs(L-R)<2e-12 and abs(source+R-2*z2)<2e-12
            den=err+err2+neg
            max_ratio=max(max_ratio,z2/max(den,1e-16))
            assert z2<=100*den+1e-12
            if neg<1e-12:
                ppt+=1; ppt_ratio=max(ppt_ratio,z2/max(1e-15,err+err2))
                assert z2<=8*(err+err2)+2e-12
            else:
                npt+=1
            if case==0:
                assert err+err2<1e-12 and abs(neg-(d-1)/2)<1e-12
                assert z2>1e-8
                bell_min = min(bell_min,z2)
            num+=1
    return dict(seed=411713,matrix_fixtures=num,ppt=ppt,npt=npt,
                perfect_bell_decoders=bell,smallest_bell_noncommutator=bell_min,
                transpose_trace_max_error=float(trans_err),
                sign_cancellation_max_error=float(max_sign_resid),
                largest_z2_over_errors_plus_negativity=max_ratio,
                largest_ppt_z2_over_errors=ppt_ratio,
                scope="Small complex128 matrix controls; not a native BGS proof.")


if __name__ == "__main__":
    print(json.dumps(main(),indent=2,sort_keys=True))
