"""Finite exact arithmetic and independent native twisted matrix checks. Not an asymptotic proof."""
from collections import Counter,deque
from fractions import Fraction as F
from math import gcd,isclose,prod,comb,sqrt
import itertools,json,cmath,math,sys
import numpy as np
import mpmath as mp
if not __debug__: raise RuntimeError("run without -O")
C=Counter()
def ck(v,k):
    if not v: raise ArithmeticError(k)
    C[k]+=1
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0,1)) for j in (0,1)) for i in (0,1))
I=((1,0),(0,1));L=((3,-4),(-2,3));S=((3,4),(2,3))
def power(A,m):
    out=I
    for _ in range(m):out=mul(out,A)
    return out
def shift(A):return tuple(tuple(A[i][j]-I[i][j] for j in (0,1)) for i in (0,1))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def vec(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def inv(A,x):
    a,b=A[0];c,d=A[1];t=det(A)
    return F(d*x[0]-b*x[1],t),F(-c*x[0]+a*x[1],t)
def om(a,b):return a[0]*b[1]-a[1]*b[0]
def reps(A):
    todo=deque([(0,0)]);seen=set();out=[]
    while todo:
        a,b=todo.popleft();key=tuple(x%1 for x in inv(A,(a,b)))
        if key in seen:continue
        seen.add(key);out.append((a,b));todo.extend(((a+1,b),(a,b+1)))
    ck(len(out)==abs(det(A)),"full_winding_quotient")
    return out
def crit(m,n):
    x=inv(shift(power(L,m)),n);x0=x;total=0
    for _ in range(m):
        y=vec(L,x);q=x[0];Q=y[0];total-=F(3*Q**2-2*q*Q+3*q**2,8);x=y
    ck(sub(x,x0)==n,"classical_bare_periodic_boundary")
    return total-n[1]*(x0[0]+F(n[0],2))
def exact_act(m,n):return (crit(m,n)+F(n[0]*n[1],2))%1
def root(x):return cmath.exp(2j*math.pi*float(x%1))
def mroot(x):
    a=F(x)%1
    return mp.exp(2j*mp.pi*a.numerator/a.denominator)
def Mmat(D):
    inv8=pow(8,-1,D);return np.array([[root(F(-inv8*(3*x*x-2*x*y+3*y*y),D))/sqrt(D) for y in range(D)] for x in range(D)])
def wmat(D,h):
    a,b=h;out=np.zeros((D,D),complex)
    for x in range(D):out[x,(x-a)%D]=root(F(b*(2*x-a),2*D))
    return out
def calibrate(D,m):return F((3*D-1)*m,8)
def polmul(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return v
def stencil(b,r):
    p=[-b,1]
    for k in range(1,r+1):p=polmul(p,[-1,b**k])
    return p
def eg(a,b):
    if not b:return(a,1,0)
    g,x,y=eg(b,a%b);return(g,y,x-a//b*y)
def mask(r):
    p=stencil(2,r);d=-sum(p)
    if d==1:return dict((2**j,x) for j,x in enumerate(p))
    q=stencil(d,r);g,u,v=eg(d,-sum(q));ck(g==1,"bezout_primitivity")
    W=Counter()
    for b,P,c in ((2,p,u),(d,q,v)):
        for j,x in enumerate(P):W[b**j]+=x*c
    return dict(W)
def rational_controls():
    for r in range(1,9):
        W=mask(r);ck(sum(W.values())==-1 and sum(a*w for a,w in W.items())==0,"affine_fundamental_harmonic")
        for t in range(1,r+1):ck(sum(F(w,a**t) for a,w in W.items())==0,"exact_inverse_moments")
        for N in [3,5,9,41,401,4097,1681,68921]:
            D={a:a*(N+1)-1 for a in W}
            ck(all(d%2 for d in D.values()) and sum(W[a]*d for a,d in D.items())==1,"odd_carrier_reconstruction")
            for k in range(1,r+1):
                u=F(1,N+1)
                # Each absolute remainder uses sum binom(k+i-1,i)/2^i <=2^k.
                B=0
                for a,w in W.items():
                    z=u/a;tail=F(1,D[a]**k)-sum(comb(t-1,k-1)*z**t for t in range(k,r+1))
                    ck(0<=tail<=2**(r+1)*z**(r+1),"real_tail_exact")
                    B+=abs(w)*tail
                ck(abs(sum(F(w,D[a]**k) for a,w in W.items()))<=B,"rational_filter_error")
        for m in (1,77,41**3,41**7):
            N=41;u=F(-13,137);coef=[F(((-1)**k)*m*(k+1),53) for k in range(1,r+1)]
            dd={a:a*(N+1)-1 for a in W}
            phase=sum(w*(dd[a]*u+sum(v/F(dd[a]**k) for k,v in enumerate(coef,1))) for a,w in W.items())
            err=sum(v*sum(F(w,dd[a]**k) for a,w in W.items()) for k,v in enumerate(coef,1))
            ck(phase-u==err,"extensive_unwrapped_independent_control")
    for N in range(3,124,2):
        ck(F(2,N)-F(5,2*N+1)+F(2,4*N+3)==F(7*N+6,N*(2*N+1)*(4*N+3)),"literal_three_levels")
    for a,b in itertools.permutations(range(1,22),2):
        ck(a*F(1,b)-b*F(1,a)!=0,"two_slope_impossibility")
def bare(m,levels,subset=None):
    G=power(L,m);A=shift(G);B=shift(power(S,m));ns=reps(A);ks=reps(B);q=len(ns)
    vs=[inv(B,k) for k in ks]
    chi=np.array([[root(-om(n,v)) for n in ns] for v in vs])
    ck(np.max(np.abs(chi.conj().T@chi-q*np.eye(q)))<5e-11,"true_character_orthogonality")
    actual={}
    angles=[exact_act(m,n) for n in ns]
    for D in levels:
        M=np.linalg.matrix_power(Mmat(D),m)
        traces=np.array([root(om(v,vec(G,v))/(2*D))*np.trace(M@wmat(D,(-k[0],-k[1]))) for k,v in zip(ks,vs)])
        coefficients=chi.conj().T@traces/(q*root(calibrate(D,m)))
        expected=np.array([root(D*a)/sqrt(q) for a in angles])
        for z,y in zip(coefficients,expected):ck(abs(z-y)<5e-12,"physical_bare_sector_all_characters")
        actual[D]=coefficients
    N=levels[0]
    for i,a in enumerate(angles):
        ws=[2,-5,2];z=[actual[D][i] for D in levels]
        u=prod((x/abs(x))**w for x,w in zip(z,ws))
        v=sum(w*math.log(abs(x)) for x,w in zip(z,ws))
        ck(abs(u-root(a))<2e-10,"true_three_level_action")
        ck(abs(2*math.asinh(math.exp(v)/2)-m*math.log(3+2*sqrt(2)))<3e-10,"true_three_level_multiplier")
def coeffs():
    """Ordinary Fourier coefficients of literal f-1/10; rational Gaussian."""
    # complex pairs to keep construction exact before high-precision conversion
    out={}; rr={0:F(1),7:-F(1,2),-7:-F(1,2)}
    r=Counter()
    for k,v in rr.items():
        for l,c in ((0,F(1)),(1,F(1,2)),(-1,F(1,2))):r[k+l]+=c*v
    def add(k,l,z):
        a,b=out.get((k,l),(0,0));out[k,l]=a+z[0],b+z[1]
    add(7,0,(F(1,2),0));add(-7,0,(F(1,2),0));add(0,0,(-F(1,10),0))
    for k,a in r.items():
        add(k,0,(a/10,0));add(k+1,0,(0,-a/200));add(k-1,0,(0,a/200))
        add(k,1,(-3*a/1000,-4*a/1000));add(k,-1,(-3*a/1000,4*a/1000))
    return {k:z for k,z in out.items() if z!=(0,0)}
def mpq(x):x=F(x);return mp.mpf(x.numerator)/x.denominator
def native_first_and_literal(m,D):
    # Independent side A: multiply translated finite matrices at nonzero literal tau.
    # Side B: each first-variation Fourier input shifts the plane orbit winding
    # by its full dated affine Weyl vector, hence exact Gaussian sectors.
    mp.mp.dps=195
    G=power(L,m);A=shift(G);B=shift(power(S,m));ns=reps(A);ks=reps(B);count=len(ns)
    vs=[inv(B,k) for k in ks];tau=mp.mpf(10)**(-80)
    coeff={kl:mpq(z[0])+1j*mpq(z[1]) for kl,z in coeffs().items()}
    tr=lambda X:sum(X[i,i] for i in range(D))
    inv8=pow(8,-1,D);MM=mp.matrix([[mroot(F(-inv8*(3*x*x-2*x*y+3*y*y),D))/mp.sqrt(D) for y in range(D)] for x in range(D)])
    lt=[];der=[];chi=[]
    for k,v0 in zip(ks,vs):
        v=tuple(z/D for z in v0);a=list(v);unit=mp.eye(D);dunit=mp.zeros(D);literal=mp.eye(D)
        for j in range(m):
            XX=mp.zeros(D)
            for (p,l),c in coeff.items():
                ac=c*mroot(p*a[0]+l*a[1])
                for x in range(D):XX[x,(x+l)%D]+=ac*mroot(F(p*(x+l*pow(2,-1,D)),D))
            ck(max(abs(z) for z in XX-XX.H)<mp.mpf('1e-170'),"actual_native_hermitian_shift")
            dunit=dunit*MM+unit*(1j*D*XX)*MM;unit=unit*MM
            literal=literal*mp.expm(1j*D*tau*XX)*MM
            a=vec(S,a)
        WW=mp.zeros(D)
        for x in range(D):WW[x,(x+k[0])%D]=mroot(F(-k[1]*(2*x+k[0]),2*D))
        eps=mroot(om(v0,vec(G,v0))/(2*D)-calibrate(D,m))
        lt.append(eps*tr(literal*WW));der.append(eps*tr(dunit*WW))
        chi.append([mroot(-om(n,v0)) for n in ns])
    ds=[];literal_err=mp.mpf(0)
    for i,n in enumerate(ns):
        drift=mp.mpc(0)
        for j in range(m):
            Lp=power(L,j)
            for (p,l),c in coeff.items():
                u=vec(Lp,(F(-l,D),F(p,D)));w=sub(n,u)
                phase=D*(F(n[0]*n[1],2)+F(om(n,u),2)+crit(m,w))
                drift+=1j*D*c*((-1) if p*l%2 else 1)*mroot(phase)/mp.sqrt(count)
        a=exact_act(m,n);leading=mroot(D*a)/mp.sqrt(count)
        raw=sum(mp.conj(row[i])*z for row,z in zip(chi,lt))/count
        deriv=sum(mp.conj(row[i])*z for row,z in zip(chi,der))/count
        ck(abs(deriv-drift)<mp.mpf('1e-165'),"true_literal_kick_first_variation_two_routes")
        remainder=abs(raw-leading-tau*drift)
        ck(remainder<30*m*m*D**3*tau**2,"true_literal_nonzero_coupling_high_precision")
        literal_err=max(literal_err,remainder/tau**2);ds.append(drift)
    if m==2:
        key={tuple(t%1 for t in inv(A,n)):i for i,n in enumerate(ns)}
        bad=max(abs(ds[i]-ds[key[tuple((-t)%1 for t in inv(A,n))]]) for i,n in enumerate(ns))
        ck(bad>mp.mpf('.00001'),"reversing_character_sign_detected")
    return {"m":m,"N":D,"actual_sectors":len(ns),"max_remainder_over_tau_squared":float(literal_err)}
def main():
    rational_controls()
    for m in (1,2,3):
        for N in (3,5,9):bare(m,[N,2*N+1,4*N+3])
    live=[native_first_and_literal(m,D) for m,D in ((1,3),(1,5),(2,3),(2,5))]
    print(json.dumps({"status":"PASS","checks":dict(sorted(C.items())),"literal_195_digits":live},sort_keys=True))
if __name__=="__main__":main()
