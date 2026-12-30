#!/usr/bin/env python3
"""Finite algebra/numerical controls only; no source for any convergence theorem."""
import sys
if sys.flags.optimize:
    raise SystemExit("refusing optimized Python: verification must fail closed")
from fractions import Fraction as F
import itertools, json, math
import mpmath as mp
mp.mp.dps = 135

def check(ok, msg):
    if not ok: raise ArithmeticError(msg)

# Rational polynomial evaluator at i and -i represented by pairs; no
# floating arithmetic in the positivity, displacement or boundary identities.
def mul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def add(z,w): return (z[0]+w[0],z[1]+w[1])
def scale(k,z): return (k*z[0],k*z[1])
def prod(zs):
    z=(F(1),F(0))
    for w in zs: z=mul(z,w)
    return z

def score_rat(t,u): return (1+t*u)/(t-u)
def exact():
    counts = dict(cot_differences=0, positive_halfplanes=0,
                  inner_schwarz_centers=0, macromicro_fourier=0, signed_gaps=0)
    grid=sorted(set(F(p,q) for p in range(-4,5) for q in range(1,4)))
    for t,u,v in itertools.product(grid,repeat=3):
        if t!=u and t!=v:
            check(score_rat(t,u)-score_rat(t,v)==(u-v)*(1+t*t)/((t-u)*(t-v)),"cot difference")
            counts["cot_differences"]+=1
        if v>0:
            den=(t-u)**2+v*v
            raw=(t*v*(t-u)+(1+t*u)*v)/den
            check(raw==v*(1+t*t)/den and raw>0,"Herglotz positivity")
            counts["positive_halfplanes"]+=1
    # Polynomial denominator p=prod(t_j-u), P=p*sum b_j(1+t_j u)/(t_j-u).
    # If T has uniform boundary origin, H=P/p: H(i)=i*sum b_j. Test with
    # nontrivial multiplicities and positive unequal rational weights, both halves.
    for q in range(1,7):
        for seed in range(35):
            t=[grid[(seed+3*j*j+2*j)%len(grid)] for j in range(q)]
            b=[F(1+(2*j+seed)%5,1+(seed+j)%3) for j in range(q)]
            for sg in (-1,1):
                f=[(s,F(-sg)) for s in t]
                p=prod(f); P=(F(0),F(0))
                for j in range(q):
                    P=add(P,scale(b[j],mul((F(1),sg*t[j]),prod(f[:j]+f[j+1:]))))
                check(P==mul((F(0),sg*sum(b)),p),"unnormalized Cauchy width")
                counts["inner_schwarz_centers"]+=1
    for m in [17,31,43]:
        for k,l in itertools.product(range(-7,8),repeat=2):
            check((k+m*l==0)==(k==l==0),"slow-fast Fourier resonance")
            counts["macromicro_fourier"]+=1
    for t in grid:
        if t:
            check((t+1/t)**2 - 4 == (t-1/t)**2,"antipodal drift negative channel")
            counts["signed_gaps"]+=1
    return counts

I=mp.j
pi=mp.pi
def nc(z): return mp.nstr(abs(z),5)
def circ_checks():
    varying=folds=0; worst=mp.mpf(0); closure=mp.mpf(0)
    for n in [3,5,8,11,16]:
        a=[mp.mpf((j*j+2*j+1)%(n+1))*n/(n+1) for j in range(n)]
        for s in [mp.mpf(13)/29,mp.mpf(67)/73]:
            for z in [mp.mpc('.31','.19'),mp.mpc('-1.7','-.27'),mp.mpf('.13')]:
                def q(z0):
                    return mp.fprod((1-mp.exp(2*pi*I*(s+z0-b)/n))/
                                    (1-mp.exp(2*pi*I*(s-b)/n)) for b in a)
                H=pi/n*sum(mp.cot(pi*(b-s-z)/n) for b in a)
                err=abs(mp.diff(q,z)/q(z)-(pi*I-H))
                worst=max(worst,err)
                check(err<mp.mpf('1e-105'),"orientation or normalization")
                # Moving the origin and separately moving z must re-root the same Q.
                u=mp.mpf(23)/71
                qu=mp.fprod((1-mp.exp(2*pi*I*(s+u+z-b)/n))/
                            (1-mp.exp(2*pi*I*(s+u-b)/n)) for b in a)
                err=abs(qu-q(u+z)/q(u)); closure=max(closure,err)
                check(err<mp.mpf('1e-105'),"root change cocycle")
                varying+=1
    for n in [2,3,7,12,23]:
        for z in [mp.mpc('.127','.1'),mp.mpc('.721','-.6')]:
            left=sum(mp.cot(pi*(j-z)/n) for j in range(n))
            check(abs(left-n*mp.cot(-pi*z))<mp.mpf('1e-110'),"cot multiplication")
            folds+=1
    return dict(compact_ratio_and_reroot=varying,folding=folds,
                max_derivative_error=nc(worst),max_reroot_error=nc(closure))

def native_matrices(n):
    k2=pow(2,-1,n); k8=pow(8,-1,n)
    def cyc(v): return mp.exp(2*pi*I*(v%n)/n)
    r={}
    for k,c in [(0,F(1)),(7,F(-1,2)),(-7,F(-1,2))]:
        for j,d in [(0,F(1)),(1,F(1,2)),(-1,F(1,2))]: r[k+j]=r.get(k+j,0)+c*d
    def rat(q): return mp.mpf(q.numerator)/q.denominator
    coef={(7,0):mp.mpf('.5'),(-7,0):mp.mpf('.5'),(0,0):mp.mpf('-.1')}
    def inc(k,l,c): coef[k,l]=coef.get((k,l),mp.mpf(0))+c
    for k,v in r.items():
        w=rat(v)
        inc(k,0,w/10); inc(k+1,0,w/(200*I)); inc(k-1,0,-w/(200*I))
        inc(k,1,w*(-3-4*I)/1000); inc(k,-1,w*(-3+4*I)/1000)
    A=mp.zeros(n);M=mp.zeros(n)
    for x in range(n):
        for (k,l),c in coef.items(): A[x,(x+l)%n]+=c*cyc(k*(x+k2*l))
        for y in range(n):M[x,y]=cyc(-k8*(3*x*x-2*x*y+3*y*y))/mp.sqrt(n)
    check(mp.norm(A-A.H)<mp.mpf('1e-120'),"Hermitian literal kick")
    U=mp.expm(I*mp.mpf('1e-80')*n*A)*M
    check(mp.norm(U.H*U-mp.eye(n))<mp.mpf('1e-120') and
          mp.norm(U-M)>mp.mpf('1e-84'),"literal nonzero kick/unitarity")
    return U,M

def native_checks():
    out=[]
    for n in [3,5,9]:
        U,M=native_matrices(n);Id=mp.eye(n)
        worst=mp.mpf(0); spots=0
        for frac in [mp.mpf(17)/101,mp.mpf(37)/193]:
            s=n*frac
            def char(a):
                return mp.det(Id-mp.exp(2*pi*I*(s+a)/n)*U.H)
            den=char(0)
            for z in [mp.mpf(0),mp.mpc('.27','.11')]:
                w=mp.exp(2*pi*I*(s+z)/n)
                Hmat=(U+w*Id)*(U-w*Id)**(-1)
                H=pi*I/n*sum(Hmat[j,j] for j in range(n))
                d=mp.diff(lambda arg:char(arg)/den,z)/(char(z)/den)
                err=abs(d-(I*pi-H));worst=max(worst,err)
                check(err<mp.mpf('1e-102'),"literal determinant derivative")
                if not mp.im(z):check(abs(mp.im(H))<mp.mpf('1e-105'),"real score")
                spots+=1
        out.append(dict(N=n,spots=spots,norm_kick=nc(mp.norm(U-M)),max_error=nc(worst)))
    return out

if __name__=="__main__":
    print(json.dumps({"scope":"finite controls, not asymptotic proof", "exact":exact(),
                      "circular":circ_checks(),"native_135_decimal_digits":native_checks()},
                     indent=2,sort_keys=True))
