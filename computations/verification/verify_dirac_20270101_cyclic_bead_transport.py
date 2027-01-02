if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import pi, log, comb
from collections import Counter
import json
import numpy as np
from scipy.optimize import brentq
from scipy.special import comb as binom

def roots(x,p,ph):
    xx=np.r_[x,x[0]+2*pi]; y=[]
    for i in range(len(x)):
        fun=lambda y:np.dot(p,1/np.tan((y-x)*.5))-1/np.tan(ph/2)
        dl=xx[i+1]-xx[i]
        if dl<1e-14: y.append(xx[i]);continue
        y.append(brentq(fun,xx[i]+max(2e-15,dl*1e-12),xx[i+1]-max(2e-15,dl*1e-12),xtol=1e-14))
    return np.array(y)

def main():
    rng=np.random.default_rng(20270101); counts=Counter(); errors=Counter()
    for N in range(3,14):
        for trial in range(9):
            X=sorted(rng.uniform(0,2*pi,N));X=np.array(X); X1=np.sort(rng.uniform(0,2*pi,N)); p=rng.dirichlet(np.full(N,2.));phi=rng.uniform(.25,6.);
            v=np.sqrt(p)*np.exp(2j*pi*rng.random(N)); D=np.diag(np.exp(1j*X)); R=np.eye(N)+(np.exp(1j*phi)-1)*np.outer(v,v.conj()); W=R@D
            Y=roots(X,p,phi); s=np.sin((Y[:,None]-X[None,:])/2)**2; C=(p[None,:]/s); Z=C.sum(axis=1); K=C/Z[:,None]; pp=1/(np.sin(phi/2)**2*Z)
            for k in range(1,1+N):
                err=abs(np.trace(np.linalg.matrix_power(W,k))-np.exp(1j*k*Y).sum()); errors['power']=max(errors['power'],err); assert err<1e-8; counts['power']+=1
            assert abs(pp.sum()-1)<2e-10 and np.max(abs(K.sum(axis=0)-1))<2e-10;counts['column_entries']+=N
            assert np.min(K-np.sin(phi/2)**2*pp[:,None]*p[None,:])>=-1e-14; counts['minorization_entries']+=N*N
            d=X1-X;d-=d.mean();E0=d@d; d2=roots(X1,p,phi)-Y;d2-=d2.mean(); E1=d2@d2
            assert E0-E1+1e-9>=np.sin(phi/2)**2*(p@d**2-(p@d)**2);counts['synchronous_link']+=1
            X2=X;r1=[];r2=[]
            for k in range(5):
                P=rng.dirichlet(np.full(N,2)); ph=rng.uniform(.6,5.0); r1.append(np.abs(X2-X1).sum()); X2,X1=roots(X2,P,ph),roots(X1,P,ph); r2.append(np.abs(X2-X1).sum()); assert r2[-1]<=r1[-1]+1e-9;counts['pathwise_L1_steps']+=1
    for n in range(1,34):
        T=5*41**(n-1);m2=64*sum(F(2*j+1,41**j) for j in range(n))+F(16*n+1,T)
        assert m2==F(6888,100)-F(148,100*41**(n-1)); assert (m2/F(41,5)**2-1)<=F(1,41);counts['exact_native_moments']+=1
    for Tq in (5,13,29,51,205):
        for u in (.063,.171,.29,.492,.577,.881):
            h=1/(Tq*np.tan(pi*(np.arange(Tq)+u)/Tq)); c=np.fft.fft(h);assert abs(c[0]-1/np.tan(pi*u))<1e-11;assert np.max(np.abs(abs(c[1:])-1/abs(np.sin(pi*u))))<1e-10;counts['nonzero_cot_multipliers']+=Tq-1
    c=F(6,41);x=(1+c)/(2*c);t=(x-1)/(x+1);K=22
    l=2*sum(t**(2*i+1)/(2*i+1) for i in range(K));h=l+2*t**(2*K+1)/((2*K+1)*(1-t**2));L=2*(1-c-2*c*h); assert L>F(9081,10000)
    for W,bound in ((F(43,1000),F(60,1000)),(F(39,10**6),F(193,1000))):
        assert 2*F(5*36,41**2)*L-8*F(22,7)/F(41,5)*W>bound;counts['exact_drift']+=1
    # Harmful false upgrades: K need not be symmetric; same physical vector coupling can fail contraction; median above seam.
    X=np.array([0.,.5,2.]); p=np.array([.15,.28,.57]);Y=roots(X,p,pi);C=p[None,:]/np.sin((Y[:,None]-X[None,:])/2)**2;K=C/C.sum(1)[:,None];assert max(abs(K-K.T).ravel())>.1
    p=np.array([.01,.01,.98]);q=p[::-1];assert np.abs(roots(X,p,pi)-roots(X,q,pi)).sum()>.1
    assert np.abs(np.sort(np.array([.01,2*pi-.01]))-np.sort(np.array([.02,.04]))).sum()>6 and .01+.05<.1
    # near identity phase does not imply contraction independent of phase, see first harmonic mean or continuity
    Y=roots(X,p,.0001);assert max(abs(Y-X))<.0002;counts['adverse']+=4
    print(json.dumps({'status':'PASS','counts':dict(counts),'max_error':dict(errors),'L_lower':float(L)},sort_keys=True))
if __name__=='__main__':main()
