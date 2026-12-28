"""Independent hybrid 8V core certificate. Exact Arb blocks/phases and explicit binary64
matrix-product/SVD residual enclosure (standard complex dot product, no uncontrolled SVD accuracy assumption).
All normative scalar bounds computed in Arb. Run with OPENBLAS_NUM_THREADS=1 PYTHONPATH=<python-flint>.
"""
import sys,json,time,math,numpy as np
from fractions import Fraction as Fr
from flint import arb,acb,acb_mat,ctx
if not __debug__:raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
ctx.prec=128
typ='V'; K0=4; rho_s='1.2'; K=55; Nmax=60; N1=24
source=sys.argv[1]
start=int(sys.argv[2]); stop=int(sys.argv[3]); assert 0<=start<stop<=400
two=arb(2); lam=3+2*two.sqrt(); cc=1/(lam-1/lam); pi=arb.pi(); I=acb(0,1); rho=arb(rho_s); half=arb(1)/2; x18=arb('1.8')
def e(t): return (2*pi*I*t).exp()
def certfloor(y):
    f=int(math.floor(float(y.mid())))
    if not ((y-f)>=0): raise ValueError('floor')
    if not (y-f-1<0): raise ValueError('floor')
    return f
Rc = arb(K0) if typ=='V' else arb(K0)-half
def rnd(t): return certfloor(t+half)
def target(c2,n):
    c=arb(c2)/2
    if typ=='V':
        j=rnd((c+n)/lam); return (2*j,(c+n)/lam-j)
    a=rnd((c-half+n)/lam); b=rnd((c+half+n)/lam)
    if b!=a+1: return None
    return (2*a+1,(c+n)/lam-(arb(a)+half))
iscore=lambda c2: abs(arb(c2)/2)<=Rc
cores=[c2 for c2 in range(-2*K0-2,2*K0+3) if (c2%2==(0 if typ=='V' else 1)) and iscore(c2)]
idx={c2:i for i,c2 in enumerate(cores)}; nc=len(cores); D=nc*K
fact=[arb(1)]
for i in range(1,K+1): fact.append(fact[-1]*i)
lamp=[arb(1)]
for i in range(1,K+1): lamp.append(lamp[-1]/lam)
J={n: x18.bessel_j(arb(abs(n)))*(1 if (n>=0 or n%2==0) else -1) for n in range(-Nmax,Nmax+1)}
def w0(n): return (I**(n%4))*J[n]*e(cc*n*n/2)
def blocks(n):
    out=[]; wn=w0(n)
    for c2 in cores:
        tg=target(c2,n)
        if tg is None: continue
        j2,dl=tg
        if not iscore(j2): continue
        z=2*pi*I*cc*n*rho; zp=[acb(1)]
        for i in range(1,K): zp.append(zp[-1]*z)
        Mm=acb_mat(K,K)
        for l in range(K):
            for jj in range(l+1): Mm[l,jj]=zp[l-jj]/fact[l-jj]
        Cm=acb_mat(K,K); Bq=dl/rho; bp=[arb(1)]
        for i in range(1,K): bp.append(bp[-1]*Bq)
        for k in range(K):
            for jj in range(k+1): Cm[jj,k]=fact[k]/(fact[jj]*fact[k-jj])*lamp[jj]*bp[k-jj]
        out.append((idx[c2]*K, idx[j2]*K, (Mm*Cm)*(e(cc*n*arb(c2)/2)*wn)))
    return out

# Every float interpreted as exact binary64. Frobenius bound from explicit squares
# and positive sum, conservative > gamma_{2 D^2+10}. Absolute underflow padding.
u=arb(2)**-53
G=(20*D*u)/(1-20*D*u)
tiny=arb('1e-140')
def nf(A):
    a=float(np.sqrt(np.sum(A.real*A.real + A.imag*A.imag)))
    assert math.isfinite(a)
    return arb(a)*arb('1.000000001')+tiny
def prod_err(A,B):return G*nf(A)*nf(B)+tiny
def sub_err(A,B):return arb('1e-13')*(nf(A)+nf(B))+tiny
def upper(x):return math.nextafter(float(x.upper()),math.inf)
def nrig(X):
    # Arbitrary approximate factor matrices, no trust in norm from SVD itself.
    U,s,Vh=np.linalg.svd(X,full_matrices=False)
    T=U*s
    Y=T@Vh
    eT=arb('1e-13')*nf(T)+tiny
    eY=prod_err(T,Vh)+eT*nf(Vh)+tiny
    er=nf(X-Y)+sub_err(X,Y)+eY
    Uh=U.conj().T; V=Vh.conj().T
    Id=np.eye(D)
    UU=Uh@U; VV=Vh@V
    eU=nf(UU-Id)+sub_err(UU,Id)+prod_err(Uh,U)
    eV=nf(VV-Id)+sub_err(VV,Id)+prod_err(Vh,V)
    return (arb(float(np.max(abs(s))))*((1+eU)*(1+eV)).sqrt()+er).upper()
def midpoint(z):
    x=complex(float(z.real.mid()),float(z.imag.mid()))
    er=abs(z-acb(x))
    return x,er
R=np.load(source+'/computations/verification/lineN3/logs/g_R_V_final.npy').astype(complex)
S=np.linalg.inv(R); Id=np.eye(D); RS=R@S
F=nf(RS-Id)+sub_err(RS,Id)+prod_err(R,S)
r=nf(R); s=nf(S)
assert F<arb('1e-6')
C={}; E={}; T0=arb(0); L2=arb(0)
for n in range(-Nmax,Nmax+1):
    bl=blocks(n)
    if not bl:continue
    if abs(n)>N1:
        T0+=r*s*sum((abs(x)**2 for (_,_,b) in bl for x in b.entries()),arb(0)).sqrt()
        continue
    A=np.zeros((D,D),complex); er2=arb(0)
    for i,j,B in bl:
        for a in range(K):
            for b in range(K):
                z,er=midpoint(B[a,b]); A[i+a,j+b]=z; er2+=er**2
    ea=er2.sqrt(); P=A@S; Q=R@P
    E[n]=r*(ea*s+prod_err(A,S))+prod_err(R,P)
    C[n]=Q
    L2+=(2*pi*n)**2*(nf(Q)+E[n])
print(json.dumps(dict(kind='pre',F=upper(F),r=upper(r),s=upper(s),tail=upper(T0),L2=upper(L2),sumE=upper(sum(E.values(),arb(0))))),flush=True)
def at(t,der):
    X=np.zeros((D,D),complex); err=arb(0); acc=arb(0)
    for n,Q in C.items():
        z=e(n*t)
        if der: z*=2*pi*I*n
        w,ew=midpoint(z)
        V=Q*w
        # scalar multiplication and accumulation, incl exact coefficient rounding
        err+=abs(z)*E[n]+ew*nf(Q)+arb('1e-13')*nf(V)+tiny
        acc+=nf(V)
        X+=V
    err+=arb('1e-12')*acc+tiny
    return X,err
den=1-F
target=arb('1.96562755')
stack=[(Fr(2*i+1,800),Fr(1,800),str(i)) for i in range(start,stop)][::-1]
leaves=[]; mx=arb(0)
while stack:
    tc,h,label=stack.pop()
    t=arb(tc.numerator)/tc.denominator; a=arb(h.numerator)/h.denominator
    X,ex=at(t,False); Y,ey=at(t,True)
    n0=nrig(X)+ex; n1=nf(Y)+ey; q=a*a*L2/2+T0
    b=(n0+a*n1+q)/den
    if not b<target:
        n1=nrig(Y)+ey; b=(n0+a*n1+q)/den
    if b<target:
        leaves.append((tc-h,tc+h)); mx=max(mx,b.upper())
        print(json.dumps(dict(kind='cell',lab=label,lo=str(tc-h),hi=str(tc+h),bound=upper(b))),flush=True)
    else:
        assert n0+T0<target*den, ('point failure',label,upper(n0))
        h2=h/2; stack.extend([(tc+h2,h2,label+'R'),(tc-h2,h2,label+'L')])
leaves.sort(); assert leaves[0][0]==Fr(start,400) and leaves[-1][1]==Fr(stop,400) and all(leaves[i][1]==leaves[i+1][0] for i in range(len(leaves)-1))
import pathlib
cj=json.load(open(source+'/computations/verification/lineF/logs/certV_eta2_a4.json'))
# same Line F error terms; these are archived input bounds, not newly reconstructed here
eps=sum((arb(str(cj[k])) for k in ['delta1','delta2','Delta']),arb(0))
Xn=arb(str(cj['Xnorm']))
nRi=s/den
f=arb(mx)
b=f/(Xn*(nRi+1))
pen=eps*max(r,arb(1),b)*(nRi+1+1/b)
L=f+pen
print(json.dumps(dict(kind='done',cells=len(leaves),core=upper(mx),pen=upper(pen),Lambda=upper(L))),flush=True)
assert L<arb('1.9656353')
