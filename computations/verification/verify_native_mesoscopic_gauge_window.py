if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import defaultdict
from fractions import Fraction as F
import json,math
import numpy as np
from scipy.linalg import expm,schur

def mats(n):
    c=defaultdict(lambda:[0,0])
    for u,a in ((-7,-1),(0,2),(7,-1)):
      for v,b in ((-1,1),(0,2),(1,1)):
       for l,k,r,i in ((0,0,100,0),(0,1,0,-5),(0,-1,0,5),(1,0,-3,-4),(-1,0,-3,4)):
        z=c[k+u+v,l];z[0]+=a*b*r;z[1]+=a*b*i
    c[7,0][0]+=2000;c[-7,0][0]+=2000;c[0,0][0]-=400
    x=np.arange(n);xx,yy=np.meshgrid(x,x,indexing='ij')
    M=np.exp((2j*np.pi/n)*((-pow(8,-1,n)*(3*xx*xx-2*xx*yy+3*yy*yy))%n))/np.sqrt(n);A=np.zeros_like(M)
    for (q,l),(u,v) in c.items():
        A[x,(x+l)%n]+=(u+1j*v)/4000*np.exp((2j*np.pi/n)*((q*(x+l*pow(2,-1,n)))%n))
    assert np.linalg.norm(A-A.conj().T)<1e-12
    a,b=1,0
    for j in range(1,2*n+2):
        a,b=(3*a+4*b)%n,(2*a+3*b)%n
        if (a,b)==(1,0):return A,M,j
    assert False
def s2(V):return np.linalg.norm(V,'fro')/np.sqrt(len(V))
def s1(V):return np.mean(np.linalg.svd(V,compute_uv=False))
def s4(V):return np.sqrt(s2(V.conj().T@V))
def native():
    pqs=finite=errors=gauges=coupled=0;worst=0;maxch=0
    for n in (3,5,7,9,11,13,17,23,27,41):
        A,M,r=mats(n);I=np.eye(n);Z0=np.zeros_like(M);g=np.random.default_rng(n);g=g.random()
        S=[Z0];Y=[Z0];As=[];Mpow=[I];z=A.copy()
        for i in range(r):
            As.append(z);S.append(S[-1]+z);Y.append(Y[-1]-.5*(S[-2]@z-z@S[-2]));z=M@z@M.conj().T;Mpow.append(Mpow[-1]@M)
        assert s2(z-A)<5e-14
        for beta in (-.11,.037):
            T=expm(1j*beta*A)@M;u=I;pp=[];aa=max(abs(beta)*s2(S[j])/np.sqrt(j/r)for j in range(1,r+1));zz=max(beta**2*max(s2(S[j]@S[j]),s2(Y[j]))/(j/r)for j in range(1,r+1))
            for j in range(1,r+1):
                u=u@T;P=u@Mpow[j].conj().T;W=expm(1j*beta*S[j])@expm(beta**2*Y[j]);t=j/r
                b1=13*aa*zz*t**1.5+2.75*zz**2*t*t;assert s1(P-W)<=b1+6e-13
                assert s2(W-I-1j*beta*S[j])<=1.5*zz*t+5e-13
                assert s2(P-I-1j*beta*S[j])<=math.sqrt(2*b1)+1.5*zz*t+5e-13
                pp.append(P);pqs+=1
            for K in sorted(set((1,min(2,r),max(1,r//3),max(1,r//2)))):
                lo=S[K]/K;G=sum(S[1:K],Z0)/K;assert s2(G-M@G@M.conj().T-(A-lo))<5e-13
                V=expm(-1j*beta*G);u2=I;U2=V@T@V.conj().T;L=r/K;gauges+=1;Dp=[0.]
                for j,P in enumerate(pp,1):
                    C=Mpow[j]@G@Mpow[j].conj().T;D=G-C;low=sum((Mpow[k]@lo@Mpow[k].conj().T for k in range(j)),Z0)
                    assert s2(D-S[j]+low)<5e-12
                    rint=s2(V@(I+1j*beta*D)@expm(1j*beta*C)-I);bd=beta**2*s4(G)*s4(D);assert rint<=bd+7e-13
                    if bd>1e-11:worst=max(worst,rint/bd)
                    u2=u2@U2;rel=u2@Mpow[j].conj().T;assert s2(rel-V@P@expm(1j*beta*C))<7e-13
                    t=j/r;z2=math.sqrt(2*(13*aa*zz*t**1.5+2.75*zz**2*t*t))+1.5*zz*t+aa*min(np.sqrt(t),np.sqrt(L)*t)+2*zz*np.sqrt(t/L)
                    assert s2(rel-I)<=z2+1e-12;Dp.append(s2(rel-I)**2);finite+=1
                    errors+=3
                W0,Z=schur(U2,output='complex');W1,Z1=schur(M,output='complex');xs=np.angle(np.diag(W0))/(2*np.pi);ys=np.angle(np.diag(W1))/(2*np.pi);d=np.abs((xs[:,None]-ys+.5)%1-.5);wt=abs(Z.conj().T@Z1)**2/n
                for j in range(1,r+1):
                    q=np.sum(wt*4*np.sin(np.pi*j*d)**2);assert abs(q-Dp[j])<8e-13;maxch=max(maxch,abs(q-Dp[j]));coupled+=1
                for J in range(2,r+1,2):
                    h=sum((J-j)*Dp[j] for j in range(1,J))/J**2
                    assert np.sum(wt*np.minimum(1,J*d)**2)<=4*h/3+9e-13;coupled+=1
    return pqs,gauges,finite,errors,coupled,worst,maxch
def harmonic():
    count=0;ratio=0
    for N in range(3,303):
        for L in (1,2,3,math.sqrt(N),max(1,N/4),N):
            x=sum(min(1/j,L/j**2) for j in range(1,N+1))
            assert x<=2+math.log(L)+1e-14;ratio=max(ratio,x/(2+math.log(L)));count+=1
    return count,ratio
def main():
 a,b,c,d,e,x,y=native();h,w=harmonic()
 return dict(true_native_signed_chronological_partial_words=a,actual_fixed_gauge_instances=b,exact_endpoint_intertwining_checks=c,relative_power_and_residual_auxiliary_tests=d,single_eigenbasis_overlap_and_fejer_checks=e,largest_endpoint_ratio=x,maximum_common_overlap_power_error=y,harmonic_filter_series_checks=h,maximum_harmonic_ratio=w,scope='Actual generator finite shrinking couplings of both signs, true zero-character matrices. No asymptotic fixed nonzero tau inference.')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
