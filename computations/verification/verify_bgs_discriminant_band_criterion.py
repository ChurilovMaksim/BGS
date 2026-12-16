"""Finite replay for the discriminant/form-factor criterion.

Exact rational constants plus independent floating checks of finite periodic
identities. This does not check the analytic proof or the actual D_N=O(N).
"""
import cmath
import math
from fractions import Fraction as F

exact = 0
numeric = 0

def need(ok, label, is_exact=True):
    global exact, numeric
    if not ok:
        raise ArithmeticError(label)
    if is_exact:
        exact += 1
    else:
        numeric += 1

def pval(p, t):
    s = 0
    for a in p[::-1]:
        s = s*t + a
    return s

def deriv(p):
    return tuple(i*a for i,a in enumerate(p) if i)

def integral(p, a, b):
    return sum(F(c, i+1)*(b**(i+1)-a**(i+1)) for i,c in enumerate(p))

L,C,R = F(5,4),F(3,2),F(7,4)
h_l=(0,0,400,-640,256)
h_r=(0,0,784,-896,256)
mass=F(0)
for h,a,b,z,h2_expect in ((h_l,L,C,L,(800,-3840,3072)),
                            (h_r,C,R,R,(1568,-5376,3072))):
    hp=deriv(h)
    h2=deriv(hp)
    need(pval(h,z)==0 and pval(hp,z)==0, "support endpoint derivative")
    need(h2==h2_expect, "regular second distributional derivative")
    need(pval(h2,a)>0 and pval(deriv(h2),a)>0, "positive density")
    mass += integral(h2,a,b)
jump=pval(deriv(h_r),C)-pval(deriv(h_l),C)
need(mass==576 and jump==-576, "exact two components")
TV=mass+abs(jump)
need(TV==1152 and F(8,3)/TV==F(1,432), "strict threshold")
need(integral(h_l[2:],L,C)+integral(h_r[2:],C,R)==F(8,3), "band mass")

def w(t):
    return 16*max(0, 1-4*abs(t-F(3,2)))**2

def g(x):
    if x==0:
        return 8/3
    a=math.pi*x/2
    return math.cos(3*math.pi*x)*16*(1-math.sin(a)/a)/(a*a)

def disc_power(angles):
    n=len(angles)
    return math.exp(sum(2*math.log(2*abs(math.sin(math.pi*float(a-b))))
                        for i,a in enumerate(angles) for b in angles[i+1:]))

def determinant(M):
    A=[p[:] for p in M]
    d=1
    for j in range(len(A)):
        k=max(range(j,len(A)),key=lambda k:abs(A[k][j]))
        if k!=j:
            A[k],A[j]=A[j],A[k]
            d=-d
        p=A[j][j]
        d *= p
        for i in range(j+1,len(A)):
            a=A[i][j]/p
            for l in range(j+1,len(A)):
                A[i][l]-=a*A[j][l]
    return d

for N in range(3,21):
    z=tuple(F(j,N) for j in range(N))
    mns=[(m,float(w(F(m,N)))) for m in range(N,2*N) if w(F(m,N))>0]
    need(all(m%N!=0 for m,_ in mns), "regular clock supported exponents")
    for beta in (F(0), F(1,9), F(1,2), F(9,10)):
        a=[z[j]+(beta/N)*F((j*j+17*j)%19,19) for j in range(N)]
        seq=a+[u+1 for u in a]
        x=[[(seq[j+l]-seq[j])*N for j in range(N)] for l in range(1,N)]
        for l,d in enumerate(x,1):
            need(sum(d)==N*l, "ordered spacing mean")
            for j,u in enumerate(d):
                need(0<u<N and x[N-l-1][(j+l)%N]==N-u, "inverse cyclic pair")
        # Independent Fourier trace and circular-kernel evaluation.
        V=sum(W*abs(sum(cmath.exp(2j*math.pi*float(m*y))
                        for y in a))**2/N**2 for m,W in mns)
        disc=disc_power(a)
        D=N*math.log(N)-math.log(disc)
        B=[]
        for l,ds in enumerate(x,1):
            y0=float(l)
            f0=-math.log(2*math.sin(math.pi*y0/N))
            fp0=-math.pi/(N*math.tan(math.pi*y0/N))
            for x0 in ds:
                xx=float(x0)
                fx=-math.log(2*math.sin(math.pi*xx/N))
                B.append(fx-f0-fp0*(xx-y0))
        need(abs(sum(B)-D)<5e-10 and min(B)>=-1e-12, "log defect", False)
        need(V>=-1e-10 and V<=1152*D/N+1e-8, "canonical inequality", False)
        K=48
        def p_kernel(t):
            return sum(g(t+k*N) for k in range(-K,K+1))
        # Absolute tail bound |g(u)|<=128/(pi^2 u^2); both directions.
        trunc=sum(p_kernel(float((y-v)%1)*N) for y in a for v in a)/N
        need(abs(trunc-V) < 256/(math.pi**2*N*(K-1))+2e-9,
             "independent full periodization", False)
        for l in range(1,N):
            y=l+0.37 if l<N-1 else l-0.37
            G2=-sum((2*math.pi*m/N)**2 * W*math.cos(2*math.pi*m*y/N)
                    for m,W in mns)/N
            f2=(math.pi/N/math.sin(math.pi*y/N))**2
            need(abs(G2)<=1152*f2+1e-8, "periodized curvature", False)
        if N<=10:
            po=[F(j+3, sum(range(3,3+N))) for j in range(N)]
            need(sum(po)==1, "spectral weights normalized")
            Z=[cmath.exp(2j*math.pi*float(y)) for y in a]
            G=[[sum(float(p)*v**(j-i) for p,v in zip(po,Z))
                 for j in range(N)] for i in range(N)]
            d=determinant(G)
            d0=disc*math.prod(map(float,po))
            need(abs(d-d0)<1e-10 and -math.log(d.real)>=D-1e-10,
                 "Krylov Gram direction", False)

print(f"{exact} exact rational checks; {numeric} floating identity/inequality checks")
