#!/usr/bin/env python3
"""Actual unnormalized signed native matrices, nonlinear classical roots, high-precision literal residual."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from fractions import Fraction as R
import itertools,math,json,mpmath as mp
def req(b,t):
    if not b:raise RuntimeError(t)
def coef():
    r={0:R(1),1:R(1,2),-1:R(1,2),6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4),7:R(-1,2),-7:R(-1,2)}
    get=lambda k:r.get(k,R(0));co={}
    for k in range(-9,10):
        co[k,0]=(R(int(abs(k)==7),2)+get(k)/10-R(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in r:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(-4,1000));co[k,-1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(4,1000))
    return {d:ab for d,ab in co.items() if any(ab)}
CO=coef()
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*vals
def weyl(n,u,l):
    j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=np.exp(2j*np.pi*u*(j+l/2)/n);return v
def matrix(n,t):
    if not t:return bare(n)
    js=np.arange(n);row=[];col=[];vals=[]
    for (u,l),(a,b) in CO.items():
        row.extend(js);col.extend((js+l)%n);vals.extend(complex(a,b)*np.exp(2j*np.pi*u*(js+l/2)/n))
    A=coo_matrix((vals,(row,col)),shape=(n,n)).tocsr()
    req(np.max(abs((A-A.conj().T).toarray()))<1e-11,"true real symbol")
    return expm_multiply(1j*t*n*A,bare(n),traceA=1j*t*n*A.diagonal().sum())
def ambiguity(n):
    j=np.arange(n);g=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-7,8));g/=np.linalg.norm(g)
    q=np.array([abs(np.fft.fft(g*np.roll(g,-l)))**2 for l in range(n)]).T
    return np.fft.ifft2(np.fft.fft2(q)**2).real/n
def allWeylAutocor(U):
    n=len(U);j=np.arange(n);rows=U[j[None,:],(j[:,None]+j[None,:])%n]
    corr=np.conj(np.fft.ifft(abs(np.fft.fft(rows,axis=1))**2,axis=1))
    return np.fft.ifft(corr,axis=0)
def classical(t,its,steps):
    mp.mp.dps=200 if abs(mp.mpf(t))<mp.mpf('1e-40') else 32
    t=mp.mpf(t);M=mp.matrix([[3,-4],[-2,3]]);Mi=(M-mp.eye(2))**-1
    co=[(u,l,mp.mpc(mp.mpf(a.numerator)/a.denominator,mp.mpf(b.numerator)/b.denominator)) for (u,l),(a,b) in CO.items()]
    pi=mp.pi;ii=2j*pi
    def vec(y,A):
        H=mp.matrix(2);gr=mp.matrix(2,1);y0,y1=y
        for u,l,c in co:
            v=c*mp.exp(ii*(u*y0+l*y1));gr[0]+=(ii*u*v).real;gr[1]+=(ii*l*v).real
            H[0,0]+=(ii*ii*u*u*v).real;H[0,1]+=(ii*ii*u*l*v).real;H[1,1]+=(ii*ii*l*l*v).real
        H[1,0]=H[0,1]
        J=mp.matrix([[0,-1],[1,0]])/(2*pi)
        return J*gr,J*H*A
    def flow(y):
        A=mp.eye(2);dt=t/steps
        for _ in range(steps):
            z1,a1=vec(y,A);z2,a2=vec(y+dt*z1/2,A+dt*a1/2);z3,a3=vec(y+dt*z2/2,A+dt*a2/2);z4,a4=vec(y+dt*z3,A+dt*a3)
            y+=dt*(z1+2*z2+2*z3+z4)/6;A+=dt*(a1+2*a2+2*a3+a4)/6
        return y,A
    G=mp.mpf(0);maxroot=mp.mpf(0)
    for p0,p1 in itertools.product((0,mp.mpf('.5')),repeat=2):
        p=mp.matrix([p0,p1]);x=p.copy()
        for it in range(its):
            y=M*x;fy,D=flow(y.copy());x=p-Mi*(fy-y)
        y=M*x;fy,D=flow(y.copy());maxroot=max(maxroot,mp.norm(fy-x-(M*p-p)));G+=1/abs(mp.det(mp.eye(2)-D*M))
    return G,maxroot
def run():
    rng=np.random.default_rng(11621);mp.mp.dps=205
    literal=mp.mpf('1e-80');G,root=classical(literal,3,1)
    slope=(G-1)/literal;val=-slope/2
    req(abs(slope-10*mp.pi)<mp.mpf('1e-72') and -16<val<-15,"actual tiny nonlinear fixed-root and signed response")
    req(root<mp.mpf('1e-185'),"literal fixed root high precision")
    G0=str(slope)[:43];v0=str(val)[:43];rt0=mp.nstr(root,5)
    tau=.00013;Ga,rN=classical(str(tau),11,3);TG=float(Ga);req(rN<mp.mpf('1e-17'),"genuine nonliteral nonlinear root stress")
    req(sum(R(u*u)*a for (u,l),(a,b) in CO.items() if u%2==l%2==0)==-5,"actual four fixed-root Hessian avg rational")
    counts=dict(jacobian=0,noncommuting=0,sine_remainders=0,calendars=0,wrong_scalar=0,raw_fft=0)
    worst={'cyclic':0.,'physical_fft':0.,'bare_calendar':0.};S=np.array([[3.,2.],[4.,3.]])
    for p in (1,2,3,4,5):
        for j in range(48):
            xy=rng.uniform(-.06,.06,size=(p,2));ms=[S@np.array([[1.,x],[y,1.+x*y]]) for x,y in xy]
            H=np.zeros((p*2,p*2));mon=np.eye(2)
            for i,A in enumerate(ms):
                ii=slice(2*i,2*i+2);w=(i+1)%p;H[ii,ii]+=A;H[ii,2*w:2*w+2]-=np.eye(2);mon=A@mon
            exact=np.linalg.det(mon-np.eye(2));actual=np.linalg.det(H);ed=abs(actual-exact)/max(abs(exact),1)
            req(ed<1e-9 and abs(actual)>.63*5**p,"full cyclic covering Jacobian")
            worst['cyclic']=max(worst['cyclic'],ed);counts['jacobian']+=1
            if p>2:counts['noncommuting']+=int(abs(exact-np.linalg.det(np.linalg.multi_dot(ms)-np.eye(2)))>.001)
    for n in (17,41,95,201):
        for w in (-40,-11,-1,1,7,39,133):
            z=mp.pi*w/n
            for H in range(4):
                t=sum((-1)**j*z**(2*j+1)/math.factorial(2*j+1) for j in range(H+1));req(abs(mp.sin(z)-t)<=(abs(z)**(2*H+3)/math.factorial(2*H+3)+mp.mpf('1e-26')),"true sine odd Taylor at all folds");counts['sine_remainders']+=1
    for n in (3,5,7,9,11):
        B=ambiguity(n);U=bare(n);Q=np.kron(U,U.conj());W=np.array([weyl(n,u,l) for u,l in itertools.product(range(n),repeat=2)]).reshape(n*n,-1).T/np.sqrt(n);Q=W.conj().T@Q@W
        D=np.diag(B.ravel());I=np.eye(n*n);uq=allWeylAutocor(U).ravel()
        worst['physical_fft']=max(worst['physical_fft'],float(max(abs(uq-np.diag(Q)))));req(max(abs(uq-np.diag(Q)))<2e-11,"FFT true Weyl autocor against independent actual matrix")
        counts['raw_fft']+=n*n
        qq=np.indices((n,n));t=((3*qq[0]+2*qq[1])%n*n+(4*qq[0]+3*qq[1])%n).ravel()
        for marks in ((1,),(1,1),(1,2),(2,1),(1,1,2),(2,2),(3,1),(2,1,1)):
            k=sum(marks);A=I.copy();dest=np.arange(n*n);v=np.ones(n*n)
            for s in marks:
                A=A@np.linalg.matrix_power(Q,s)@D;v*=B.ravel()[dest]
                for _ in range(s):dest=t[dest]
            fix=dest==np.arange(n*n);tr0=v[fix].sum()
            # Under opposite multiplication convention use reversed chronology as
            # necessary; circular paired marks below are their own cyclic reversals.
            d=float(abs(np.trace(A)-tr0));worst['bare_calendar']=max(worst['bare_calendar'],d);req(d<1e-9,"complete marked physical clock vs signed modular cycles")
            counts['calendars']+=1
            counts['wrong_scalar']+=int(abs(tr0-fix.sum()*B[0,0]**len(marks))>.01)
    stress=[]
    for n in (31,61,101,181,263,521,1031,1621,2213):
        U=matrix(n,tau);b=ambiguity(n);s=np.sum(b*allWeylAutocor(U));response=-(s-b[0,0]).real;want=-.5*(TG-1)
        req(abs(s.imag)<2e-10,"real true adjoint trace");stress.append(dict(n=n,nonnative_strength=tau,actual_bell_subtracted_response=float(response),actual_both_subtracted_response=float(response+(abs(np.trace(U))**2-1)/n),classical_target=want,error=abs(float(response)-want)))
    req(stress[-1]['error']<3e-4 and counts['wrong_scalar']>=10 and counts['noncommuting']>20,"actual nonlinear and order controls")
    return dict(status='PASS',scope='Actual periodized frame and original Fresnel comb; stress 0.00013 explicitly nonliteral, and separately 200-digit classical original literal flow with rigorous remainder in the theorem. No direct double resolution of quantum tau.',counts=counts,max_errors=worst,literal_flat_trace_derivative=G0,literal_centered_signed_response_over_tau=v0,literal_fixed_root_linf=rt0,nonlinear_stress=stress)
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
