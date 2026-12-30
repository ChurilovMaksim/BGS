#!/usr/bin/env python3
"""Independent line-integral and genuine finite bare physical shell/thermal tests."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.special import roots_hermite
import math,json
import mpmath as mp
def req(b,tag):
    if not b:raise RuntimeError(tag)
def normalH(x,n):
    x=np.asarray(x);a=np.empty((n+1,)+x.shape);a[0]=1
    if n:a[1]=math.sqrt(2)*x
    for j in range(1,n):a[j+1]=math.sqrt(2/(j+1))*x*a[j]-math.sqrt(j/(j+1))*a[j-1]
    return a
def line(s,J):
    x,w=roots_hermite(max(82,J+3));den=math.sqrt(1+s*s)
    H=normalH(math.sqrt(2)/den*x,J);G=normalH(s*math.sqrt(2)/den*x,J)
    return math.sqrt(2*s)/den*(H*(w/math.sqrt(math.pi)))@G.T
def svals(x):return np.linalg.svd(x,compute_uv=False)
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*vals
def shells(N,M,J):
    k=N-M;eta=np.sqrt(k/(N*M));sigma=np.sqrt(N/(M*k));j,i=np.indices((N,M));d0=j-i
    arr=np.zeros((N,M,(J+1)*k))
    for z in range(-9,10):
        d=d0+M*z;y=sigma*(d-k*j/N);H=normalH(np.sqrt(2*np.pi)*y,J)
        h=2**.25*np.sqrt(eta)*np.exp(-np.pi*y*y)
        for t in range(J+1):arr[j,i,k*t+d%k]+=h*H[t]
    return arr.reshape(N*M,-1)
def trueE(N,M,q):
    gamma=np.pi*(N-M)/(2*N*M)*(1+q)/(1-q)
    L=math.ceil(math.sqrt(47/gamma))+1;v=np.arange(-L,L+1);w=np.exp(-gamma*v*v)
    z=w.sum()**2;D=N*M;E=np.zeros((D,D),complex);j,k=np.indices((N,M));jk=(j*M+k).ravel()
    for l,ga in zip(v,w):
        d=((j+l/2)/N-(k+l/2)/M).ravel()
        phase=np.exp(2j*np.pi*d[:,None]*v)
        E[jk,(((j+l)%N)*M+(k+l)%M).ravel()]+=ga*(phase@w)/z
    req(np.max(abs(E-E.conj().T))<1e-12,"true signed E Hermitian")
    return E
def run():
    A=np.array([[3,2],[4,3]]);s1=svals(A)[0];full=line(s1,56)
    c=dict(line_heat=0,finite_shell=0,physical_thermal=0,floor=0,wrong_half=0,bad_ground_only=0);werr=0.;gauss_err=0.;rq=[]
    for s in (1,1.28,2.1,s1,s1*s1,195.):
        L=line(s,56);b=math.sqrt(2*s/(1+s*s))
        for q in (0.,.21,.47,.71,.75):
            wt=q**np.arange(57);M=(L*wt[None,:])*wt[:,None]
            truth=b*b/(1-q**4);v=np.linalg.norm(M)**2
            bound=2*(q**(2*57))/(1-q*q) if q else 0
            req(abs(v-truth)<=bound+1e-11,"whole Mehler trace via direct oscillator quadrature")
            werr=max(werr,abs(v-truth));c['line_heat']+=1
        for J in range(12):
            q=math.sqrt(J/(J+1)) if J else 0
            rho=math.sqrt(math.e*(J+1))*b
            req(svals(L[:J+1,:J+1])[0]<=rho+1e-11,"positive heat cutoff bound")
            c['floor']+=1
            if J:c['bad_ground_only']+=int(svals(L[:J+1,:J+1])[0]>b+.001)
    for N,M in ((13,9),(17,15),(21,15),(25,21),(33,27),(43,41),(63,35),(65,63)):
        K=N-M;J=2;XX=shells(N,M,J);g=XX.conj().T@XX;w,V=np.linalg.eigh(g)
        req(min(w)>.92,"whole-rank sampled Fock frame")
        S=XX@((V*(w**-.5))@V.conj().T);U=bare(N);Y=bare(M)
        raw=np.einsum('aj,bk,jkr->abr',U,Y.conj(),S.reshape(N,M,-1),optimize=True).reshape(N*M,-1)
        sig=svals(S.conj().T@raw);target=np.repeat(svals(full[:J+1,:J+1]),K);diff=np.max(abs(sig-target))
        req(diff<.12,"actual multidirectional raw bare singular band");c['finite_shell']+=1
        rq.append(dict(n=N,m=M,K=K,J=2,bare_shell_max_error=float(diff),gram_delta=float(np.max(abs(w-1)))))
    for N,M in ((7,5),(11,9),(13,9),(15,13),(21,9)):
        K=N-M;Q=np.kron(bare(N),bare(M).conj());D=N*M
        for q in (0.,.23,.57):
            E=trueE(N,M,q);l=np.linalg.eigvalsh(E)
            req(min(l)>-1e-12 and max(l)>0,"positive actual full thermal mark")
            E/=max(l);sv=svals(E@Q@E)
            F=line(s1,40);wt=q**np.arange(41);line_w=svals((F*wt)*wt[:,None])
            expected=np.zeros(D);rep=np.repeat(line_w,K);expected[:min(D,len(rep))]=rep[:D]
            gap=float(max(abs(sv-expected)))
            req(gap<.15,"full finite SVD of physical E Q E vs infinite squeezed ladder")
            ehalf=q**(np.arange(41)/2);other=np.repeat(svals((F*ehalf)*ehalf[:,None]),K)
            c['wrong_half']+=int(q>0 and abs(other[0]-sv[0])>abs(expected[0]-sv[0])+.0001)
            c['physical_thermal']+=1
            rq.append(dict(n=N,m=M,q=q,actual_physical_top=float(sv[0]),model_top=float(expected[0]),whole_svd_error=gap))
    req(c['bad_ground_only']>15 and c['wrong_half']>=6,"nontrivial higher shells and outer q-powers")
    mp.mp.dps=100;lam=3+2*mp.sqrt(2);b39=mp.sqrt(2)*lam**(-mp.mpf(39)/2);tau=mp.mpf('1e-80');q=mp.mpf('.99')
    theta199=b39/mp.sqrt(1-q**4)+40000*tau*lam**78/(1-q)
    j99=mp.sqrt(mp.e*100)*b39+10000*101*tau*lam**78
    req(theta199<mp.mpf('3e-14') and j99<mp.mpf('4e-14'),"literal higher-rank budgets")
    return dict(status='PASS',scope='Actual periodized untwirled marks and true zero-strength bare word finite controls; literal tau constants separately at 100 digits. Never claiming raw double measurement of a tiny kick.',counts=c,max_line_trace_error=werr,theta199_clock39=str(theta199)[:27],rank100K_clock39=str(j99)[:27],fixtures=rq)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
