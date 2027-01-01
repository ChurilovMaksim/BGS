"""Finite/reproducible checks of two frozen manuscripts; no analytic theorem or literal physical limit certified."""
from pathlib import Path
from collections import Counter
import numpy as np
from math import pi,exp
from scipy.integrate import quad
from scipy.special import spence
import sympy as sy
import sys,json,hashlib
here=Path(__file__).resolve().parent
proofs={'compression_only_blind_cold_pair_and_dark_rotation_obstruction.md':'4a31cb40b0ce12593fc69275f716146781dc6960f42e3999f3a5cc86f156ec65','physical_compression_positive_broadband_and_poisson_phase_leak.md':'a2b2cc4ed5a7fb984f008d073f64e5bd6ba8e4086e291c15bfaf2e753f716532'}
cc=Counter()
def ck(key,x):
    if not x:raise RuntimeError('FAIL '+key)
    cc[key]+=1
for f,h in proofs.items():ck('frozen proofs',hashlib.sha256((here/f).read_bytes()).hexdigest()==h)
rng=np.random.default_rng(20270101)
ou=lambda t:np.exp(2j*pi*np.asarray(t))
def randU(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/abs(np.diag(r))).conj()
def prep(n,nd):
    u=randU(n-nd)
    if nd:
        out=np.zeros((n,n),complex);out[:len(u),:len(u)]=u
        out[len(u):,len(u):]=np.diag(ou(np.arange(1,nd+1)/(nd+1)+.09));u=out
    C=u[1:,1:];ep=np.linalg.eigvals(C);edge=ep[abs(ep)>.999999999];ep=ep[abs(ep)<=.999999999]
    ck('true dark count',len(edge)==nd)
    d=np.poly(C);g=(-1)**(n+1)*np.linalg.det(u);nc=np.r_[0,g*np.conj(d[::-1])]
    def S(z):
        return np.polynomial.polynomial.polyval(z,nc)/np.polynomial.polynomial.polyval(z,d)
    def Sd(z):
        p=np.polynomial.polynomial.polyval
        D=p(z,d);A=p(z,nc);P=p(z,np.arange(1,len(nc))*nc[1:]);Q=p(z,np.arange(1,len(d))*d[1:])
        return (P*D-Q*A)/D**2
    for z in [.08+.03j,-.31+.51j,.77j]:
        true=(1-1/np.linalg.inv(np.eye(n)-z*u)[0,0]);ck('true cofactor field',abs(true-S(z))<2e-12)
        active=g* np.prod(-np.conj(edge))* z*np.prod((z-np.conj(ep))/(1-z*ep))
        ck('true dark-canceled Blaschke with conjugation',abs(true-active)<3e-12)
        if nd:ck('omit dark constant negative',abs(true-g*z*np.prod((z-np.conj(ep))/(1-z*ep)))>1e-5)
        for q in ou([.01,.22,.61]):
            uq=u.copy();uq[0,:]*=q
            ck('true two-law determinant',abs(np.linalg.det(np.eye(n)-z*uq)-(1-q*S(z))*np.linalg.det(np.eye(n-1)-z*C))<4e-12)
    return u,C,d,nc,S,Sd,ep,edge
def count(vals,u,n,a,b):
    xx=(np.angle(vals)/(2*pi)*n-u-a)%n
    return np.count_nonzero(xx<b-a)
for n,nd in [(4,0),(6,2),(8,1),(9,3)]:
    u,C,dp,np_,S,Sd,ep,ed=prep(n,nd)
    Q=257;M=110;phs=ou((np.arange(Q)+.23)/Q)
    ts=np.empty((Q,M),complex);m=np.arange(1,M+1)
    ct=(np.array([*np.linalg.eigvals(C)])[:,None]**m).sum(0)
    for i,phase in enumerate(phs):
        v=u.copy();v[0]*=phase;ev=np.linalg.eigvals(v);ts[i]=(ev[:,None]**m).sum(0)
        if i%31==0:
            x=(.251+i/41)*n;alpha=np.angle(phase*S(ou(-x/n)))/(2*pi)
            for h in [.17,.62,1.31]:
                def vel(t):
                    z=ou(-(x+t)/n)
                    return (1+sum((1-abs(ep)**2)/abs(z-np.conj(ep))**2))/n
                H,err=quad(vel,0,h,epsabs=1e-10,limit=250)
                expected=count(ed,x,n,0,h)+np.floor(H-alpha)-np.floor(-alpha)
                ck('true common-phase floor count',count(ev,x,n,0,h)==expected)
    cf=np.zeros(M+1,complex)
    for j in range(1,M+1):
        cf[j]=(np_[j] if j<len(np_) else 0)-sum(dp[k]*cf[j-k] for k in range(1,min(j,len(dp)-1)+1))
    pw=cf.copy();power=np.zeros(M)
    for k in range(1,M+1):
        power+=abs(pw[1:])**2/k**2
        if k<=7:
            wanted=np.mean(ts*phs[:,None]**(-k),axis=0)
            ck('true phase-trace coefficients',max(abs(wanted-m/k*pw[1:]))<2e-9)
        pw=np.convolve(pw,cf)[:M+1]
    direct=np.mean(abs(ts)**2,axis=0)-abs(ct)**2
    ck('all finite positive coefficients',max(abs(direct-m**2*power))<2e-8)
    for a in [1.8,2.4,3.8,5.]:
        r=exp(-a/n); z=r*ou(np.arange(4096)/4096)
        Sx=S(z); sp=Sd(z); gg=np.mean(abs(z*sp)**2/(1-abs(Sx)**2))/n**2
        op=sum(r**(2*m)*abs(ct)**2)/n**2; true=sum(r**(2*m)*np.mean(abs(ts)**2,axis=0))/n**2
        ck('true averaged compressed power',abs(true-op-gg)<2e-10)
        ggeo=r**(len(ep)+1)*np.prod(np.maximum(r,abs(ep))/r)
        ck('radial and angular Jensen',np.mean(abs(Sx)**2)>=ggeo**2-2e-12 and ggeo>=r**n-2e-12)
        ck('pointwise Schwarz Pick',min(1-abs(Sx)**2-(1-r*r)*abs(sp))>-2e-10)
        ck('strict physical headroom',gg<15*pi*pi/(16*6*exp(2)*a*a))
        def pot(t):
            zz=exp(-t/n)*ou(np.arange(4096)/4096)
            return np.mean(spence(1-abs(S(zz))**2))
        h=.0007
        ck('true dilog susceptibility',abs((pot(a+h)-2*pot(a)+pot(a-h))/(4*h*h)-gg)<2e-7)
# Nonminimal rational jets: direct isolated contour residues and truly separated collar.
z=sy.Symbol('z'); rat=z*(z-sy.Rational(1,3))/(1-z/3);D=lambda f:sy.factor(z*sy.diff(f,z))
for k,l in [(2,1),(3,1),(4,1),(4,2),(5,3)]:
    deriv=rat**k
    for j in range(k-l+1):
        integ=sy.cancel(deriv/(rat**l*z))
        ck('true charged jet rational residue',sy.denom(integ).subs(z,0)!=0 and sy.denom(integ).subs(z,sy.Rational(1,3))!=0)
        deriv=D(deriv)
    integ=sy.cancel(deriv/(rat**l*z))
    ck('next jet genuinely nonzero',sy.residue(integ,z,sy.Rational(1,3))!=0)
theta=ou(np.arange(3000)/3000); B=lambda z:z*(z-1/3)/(1-z/3)
ck('coincident zero differs from offset correlation',abs(np.mean(B(theta*ou(.25))**2*np.conj(B(theta))))>.01)
# Independent incidence under rotation of the entire Schur parameter vector.
for M in [3,6,12]:
    for mult in [2,3,7]:
        alpha=rng.random(M-1);alpha=np.sqrt(1-alpha**(1/(mult*np.arange(M-1,0,-1))))*ou(rng.random(M-1))
        alpha=np.r_[alpha,ou(rng.random())]
        u0=ou(rng.random())
        def sch(a,z):
            f=a[-1]
            for ak in a[-2::-1]:f=(ak+z*f)/(1+np.conj(ak)*z*f)
            return z*f
        for radius in [.31,.81,1.]:
            z=radius*ou(np.arange(73)/73)
            ck('all-offset common Schur-parameter rotation',max(abs(sch(alpha*u0,z)-u0*sch(alpha,z)))<4e-14)
# Non-Bragg Poisson obstruction, exact symbolic current in genuine mixed probes.
a,b,t,p=sy.symbols('a b t p');J=4*a*b/(((t+a)**2-b*b)*((t-a)**2-b*b));E=sy.I*p*(b+(t*t-a*a)/b)
def W(x):return sy.diff(J,x,2)+2*sy.diff(J,x)*sy.diff(E,x)+J*(sy.diff(E,x,2)+sy.diff(E,x)**2)
w=sy.factor((W(b)-W(a))/4)
ck('exact analytic Poisson Jacobi current',w==-a*p**2/b**3)
for nonreal in [sy.I/8,-sy.I/8,sy.I/6]:
    sub={a:sy.I,b:2*sy.I,t:nonreal}
    ck('complex test is never zero for real phase sum',sy.simplify(sy.diff(E,t).subs(sub)-nonreal*p)==0)
    ck('strict Poisson probe',abs(complex(nonreal))+1<2)
ck('both opposite and offcenter phases detected',E.subs({a:sy.I,b:2*sy.I,t:sy.I/8})==-193*p/128)
# True Poisson one-particle factor integral on bounded slice, no prior symbolic formulas used.
from scipy.integrate import quad
for t0 in [.125j,-.125j,.27j]:
    a0=1j;b0=2j
    def q(x):return ((x-t0-a0)*(x-t0+a0)/((x-b0)*(x+b0)))-1
    val,er=quad(lambda u: (q(u)+q(-u)).real,0,np.inf,epsabs=1e-10)
    ck('Poisson PGFL partial fractions by symmetric integral',abs(val-(1j*pi*(b0+(t0*t0-a0*a0)/b0)).real)<2e-11)
# Dense finite check of the single-variable lemma; separate paper gives a proof.
for y in np.r_[np.linspace(0,8,4097),10,20,100]:
    ck('headroom scalar inequality',1-y*y*np.exp(2-2*y)+1e-13>=abs(1+np.exp(1j*pi*y))**2/16)
for u in np.linspace(0,2*pi,901):
    v=(u-pi)**2/4-pi*pi/12
    ck('Fourier phase range',v>=-pi*pi/12 and 2*(pi*pi/6+v)>=pi*pi/6-1e-14)
for n in [2,6,12,41]:
    # Pure cyclic and equal coarse teeth; logarithmic power arcs include finite root frequencies.
    d=n//2 or 1
    for a0 in [.3,1,2.4,8.]:
        gg=(d/n)**2/np.expm1(2*a0*d/n)
        ck('true monomial phase correction',gg<15*pi*pi/(16*6*exp(2)*a0*a0))
ck('positive genuine open floor at a=2',(1-np.exp(-4))/16-15*pi*pi/(16*24*exp(2))>.0091)
if '--adverse' in sys.argv:ck('deliberately wrong threshold factor',abs((1-np.exp(-4))/16-(1-np.exp(-2))/16)<1e-4)
print(json.dumps({'status':'PASS','scope':'finite checks only, no assumed true cold Sine or pair result','counts':dict(cc),'total':sum(cc.values()),'proofs':proofs},sort_keys=True,indent=2))
