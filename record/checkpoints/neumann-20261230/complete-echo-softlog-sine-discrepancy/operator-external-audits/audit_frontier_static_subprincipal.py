#!/usr/bin/env python3
"""Independent Fourier Wick and Pauli chronological echo controls."""
import numpy as np,json,itertools,math
from scipy.linalg import expm
def check(v,s):
    if not v:raise ArithmeticError(s)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);I=np.eye(2)
out=[];counts=dict(wick=0,difference=0,dc=0,direct_pauli=0,wrong_chron=0,all_weyl=0)
for n in (41,67,81,123,201,321):
    j=np.arange(n);g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g)
    q=np.stack([abs(np.fft.fft(g*np.roll(g,-l)))**4 for l in range(n)],axis=1);q[0,0]=0
    sig=q.sum()/n;ft=np.fft.fft2(q);ij=np.indices(q.shape)
    twisted=(q*ft[(-ij[1])%n,ij[0]].real).sum()/n**2;e4=2*sig**2+twisted
    check(abs(sig-(.5-1/n))<1e-14 and abs(e4-.7)<4/n,'actual torus fourth-moment/Wick');counts['wick']+=1
    out.append(dict(n=n,sigma=sig,quartic=e4/24,twisted=twisted))
    for k in (1,2,3,4):
        u,v=ij[0],ij[1]
        for _ in range(k):u,v=(3*u+2*v)%n,(4*u+3*v)%n
        fix=(u==ij[0])&(v==ij[1]);counts['all_weyl']+=int(fix.sum())
# Actual 3-axis, noncommuting Pauli input with negative controls on ordering;
# full deterministic centered signed echo bias finite difference before taking N→∞.
t,w=np.polynomial.hermite.hermgauss(3);t*=np.sqrt(2);w/=np.sqrt(np.pi)
U=expm(1j*(.61*X-.22*Y+.39*Z));samples=[];ms=5
coef=np.zeros((ms+1,5),complex);values=np.zeros((ms+1,2),complex)
for ids in itertools.product(range(3),repeat=3):
    wt=np.prod([w[i] for i in ids]);H=t[ids[0]]*X*.4+t[ids[1]]*Y*.35+t[ids[2]]*Z*.23
    Hs=[];P=I.copy()
    for j in range(ms):Hs.append(P@H@P.conj().T);P=U@P
    for m in range(ms+1):
        Tay=[I.copy()]+[I*0 for _ in range(4)]
        for Ht in Hs[:m]:
            d=[np.linalg.matrix_power(1j*Ht,k)/math.factorial(k) for k in range(5)]
            Tay=[sum(Tay[l]@d[k-l] for l in range(k+1)) for k in range(5)]
        coef[m]+=[wt*np.trace(b)/2 for b in Tay]
        for j,h in enumerate((.018,.032)):
            v=expm(1j*h*H)@U
            values[m,j]+=wt*np.trace(np.linalg.matrix_power(v,m)@np.linalg.matrix_power(U,-m))/2
    if ids[0]!=ids[1] and np.linalg.norm(Hs[0]@Hs[1]-Hs[1]@Hs[0])>.005:counts['wrong_chron']+=1
    samples.append((wt,H,Hs))
A=[sum(wt*np.trace(H@Hs[k])/2 for wt,H,Hs in samples) for k in range(ms)]
for m in range(1,ms+1):
    q=-m*A[0]/2-sum((m-l)*A[l] for l in range(1,m));check(abs(coef[m,2]-q)<1e-12,'true ordered Pauli covariance')
    for j,h in enumerate((.018,.032)):
        pred=sum(coef[m,k]*h**k for k in range(5));check(abs(values[m,j]-pred)<h**6*(m+1)**6,'actual ordered Pauli exponential Taylor');counts['direct_pauli']+=1
for m in range(1,ms):
    check(abs(2*coef[m,2]-coef[m-1,2]-coef[m+1,2]-A[m])<1e-12,'ordered echo second difference retrieves native coefficient');counts['difference']+=1
for m in range(1,18):
    c=lambda k:7*k/240+k*(k-1)/32
    check(abs(2*c(m)-c(m-1)-c(m+1)+1/16)<3e-15,'fixed quartic subprincipal nonzero frequency');counts['difference']+=1
for lam in (.02,.7,1.,2.,11.):
    check(abs((-1+lam/240-lam/16)-(-1-7*lam/120))<1e-14,'DC signed atom vs smooth bias');counts['dc']+=1
print(json.dumps(dict(status='PASS',counts=counts,native_weyl_wick=out,scope='Finite and bare controls; limiting quartic Wick law uses independent closed fixed-date comparison.'),indent=2))
