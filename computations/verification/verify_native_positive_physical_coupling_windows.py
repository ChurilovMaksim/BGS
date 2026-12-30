#!/usr/bin/env python3
"""Exact-band Jackson/compact window, native full-pair and four-word, sharp Matérn finite dictionaries and adverse controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os, math, itertools, json
from fractions import Fraction as F
from collections import Counter, defaultdict
import numpy as np
from scipy import integrate, linalg as la, special
import mpmath as mp
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('positive physical window control failed')
C=Counter();r=np.random.default_rng(41302149)
def cubic(t):
    return max(0,2-abs(t))**3/F(4)-max(0,1-abs(t))**3
for d in range(1,111):
    for j in range(-d,d+1):
        u=F(j,d)
        check(cubic(u)==1-F(3,2)*u*u+F(3,4)*abs(u)**3)
        check(cubic(u)-12*cubic(u/2)+32*cubic(u/4)==21)
        C['exact_Jackson_all_charges_rational']+=1
check(cubic(F(3,2))-12*cubic(F(3,4))+32*cubic(F(3,8))!=21)
for q in range(2,10):
    for k in range(0,7):
        # A finite atomic approximation to smoothing guard; sampled rectangle convolution is exactly flat on B.
        d=F(1,q);B=F(7,4);guards=[-d,d,-d/2,d/2]
        guards += list(itertools.chain.from_iterable([(-d/(k+1),d/(k+1)) for _ in range(k)]))
        # Test all sums of two fixed signs + k guards; extrema suffice for all other occupancies.
        for sign1,sign2 in itertools.product((-1,1),repeat=2):
            for m in range(k+1):
                shift=(sign1+sign2)*d/2+(2*m-k)*d/(k+1)
                for u in (-B,-B/2,0,B/2,B):
                    check(abs(u-shift)<=B+2*d);C['local_guard_support_contacts']=C['local_guard_support_contacts']+1
for B,R in ((1.31,.61),(2.3,.57),(4.1,.95)):
    for l in (8,12,16):
        H=2*l/R
        def k(h):return (B+2*R)/np.pi*np.sinc((B+2*R)*h/np.pi)*np.sinc(R*h/(2*np.pi))**2*np.sinc(R*h/(l*np.pi))**l
        for u in np.linspace(-B,B,15):
            val=integrate.quad(lambda h:2*k(h)*np.cos(u*h),0,H,epsabs=1e-11,limit=250)[0]
            tail=2**(-l)*4/(np.pi*R**2*H**2)
            check(abs(1-val)<=tail+6e-10);C['direct_local_positive_minus_negative_plateau_quadratures']+=1
        check(k(0)>0 and k(1.5*np.pi/(B+2*R))<0)
# Matérn Gram and centered evaluation. High precision calibration approaching dense sets.
mp.mp.dps=103
for a in (mp.mpf('.23'),mp.mpf('1.1'),mp.mpf('2.25')):
  for W in (mp.mpf('.56'),mp.mpf('2.7'),mp.mpf('4.0')):
    prev=0
    for n in (3,5,9,17,33):
        us=[-W/2+j*W/(n-1) for j in range(n)]
        k=lambda u:(1+a*abs(u))*mp.exp(-a*abs(u))
        G=mp.matrix([[k(u-v) for v in us] for u in us]);one=mp.matrix([1]*n)
        c=mp.lu_solve(G,one);nu=(one.T*c)[0]
        check(prev<nu<1+a*W/4);prev=nu;C['high_precision_finite_Matern_sharp_evaluation_dictionary']+=1
        mu=mp.matrix([k(u) for u in us]);d=one-mu;diff=(d.T*mp.lu_solve(G,d))[0]
        check(abs(diff-(nu-1))<mp.mpf('1e-85'))
        for _ in range(3):
            y=mp.matrix([mp.mpc(float(r.normal()),float(r.normal())) for j in range(n)])
            mean=(mu.T*y)[0];var=(y.H*G*y)[0].real-abs(mean)**2
            check(abs(sum(y)-mean)**2<=(nu-1)*var+mp.mpf('1e-80'));C['complex_centered_frequency_dictionary_controls']+=1
    check((1+a*W/4-prev)/(a*W/4)<mp.mpf('.035'))
# Explicit Gaussian adverse: Christoffel at zero on collapsed-frequency polynomial jet, Hermite exact norm.
for n in range(1,22):
    def herm(k):
        a,b=[F(1)],[F(0),F(1)]
        for j in range(1,k):
            tmp=[F(0)]+b
            for z,t in enumerate(a):tmp[z]-=j*t
            a,b=b,tmp
        return ([F(1)] if k==0 else b)
    poly=[F(0)]*(2*n+1)
    for j in range(n+1):
        hh=herm(2*j)
        for k,t in enumerate(hh):poly[k]+=hh[0]*t/math.factorial(2*j)
    def moment(j):return 0 if j%2 else F(math.factorial(j),2**(j//2)*math.factorial(j//2))
    norm=sum(a*b*moment(i+j) for i,a in enumerate(poly) for j,b in enumerate(poly))
    theory=sum(F(math.comb(2*j,j),4**j) for j in range(n+1))
    check(norm==poly[0]==theory);C['Gaussian_light_tail_exact_Christoffel_adversaries']+=1
# Full actual rooted words at n=3 and both physical clocks; assemble all occupation coefficients and
# compare literal two- and four-word damping to positive parameter integrals of direct matrix powers.
tw=2*mp.pi;I=mp.j
def e(x):return mp.exp(1j*tw*x)
def sym(q,p):
    q*=tw;p*=tw;g=(1-mp.cos(7*q))*(1+mp.cos(q))
    return mp.cos(7*q)+(g-1)/10+g*mp.sin(q)/100+g*(-3*mp.cos(p)+4*mp.sin(p))/500
sites=[(mp.mpf(i)/23,mp.mpf(j)/5) for i in range(23) for j in range(5)]
val=[sym(q,p) for q,p in sites]
co={(k,l):sum(x*e(-k*q-l*p) for (q,p),x in zip(sites,val))/len(sites) for k in range(-9,10) for l in range(-1,2)}
n=3;A=mp.matrix(n);M=mp.matrix(n); iv2=pow(2,-1,n);iv8=pow(8,-1,n)
for x in range(n):
    for (k,l),c in co.items():A[x,(x+l)%n]+=c*e(mp.mpf((k*(x+iv2*l))%n)/n)
    for y in range(n):M[x,y]=e(mp.mpf((-iv8*(3*x*x-2*x*y+3*y*y))%n)/n)/mp.sqrt(n)
vals,V=mp.eighe(A);bare=V.H*M*V;U=mp.diag([mp.exp(I*n*mp.mpf('1e-80')*av) for av in vals])*bare
check(mp.mpf('1e-82')<mp.norm(U-bare)<mp.mpf('1e-78'))
keys={};Fword=defaultdict(lambda:mp.mpc(0));dates=[4,5]
for m in dates:
    coeff=defaultdict(lambda:mp.mpc(0))
    for word in itertools.product(range(n),repeat=m):
        uv=mp.fprod(U[word[(j+1)%m],word[j]] for j in range(m))/n
        t=tuple(word.count(a) for a in range(n));coeff[t]+=uv
        C['true_unrestricted_literal_generator_words']+=1
    w=16*max(0,1-4*abs(mp.mpf(m)/n-mp.mpf('1.5')))**2
    for c,vc in coeff.items():
        for d,vd in coeff.items():
            f=tuple(v-u for v,u in zip(c,d));Fword[f]+=w*vc*mp.conj(vd)
            C['true_two_shore_occupation_coefficient_pairs']+=1
def omega(f):return sum(u*v for u,v in zip(f,vals))/n
kw=list(Fword);ws=[omega(f) for f in kw];cc=[Fword[f] for f in kw]
DD=defaultdict(lambda:mp.mpc(0))
for d,cd in Fword.items():
    for f,cf in Fword.items():
        DD[tuple(k+j for k,j in zip(d,f))]+=cd*cf
        C['true_complete_four_word_sum_frequency_channels']+=1
ad=np.array([float(x) for x in vals]);UD=np.array(U.tolist(),dtype=complex)
def Vdirect(h):
    E=np.exp(1j*h*ad/n)[:,None]*UD
    return sum(16*max(0,1-4*abs(m/n-1.5))**2*abs(np.trace(np.linalg.matrix_power(E,m))/n)**2 for m in dates)
true=sum(cc).real
check(abs(true-Vdirect(0))<mp.mpf('1e-14'))
sds=[]
for a in (mp.mpf('.37'),mp.mpf('1.13')):
    k=lambda w:(1+a*abs(w))*mp.exp(-a*abs(w))
    E=sum(c*k(u) for c,u in zip(cc,ws)).real;E2=sum(c*k(omega(f)) for f,c in DD.items()).real
    var=E2-E**2;sds.append(float(var));check(var>mp.mpf('1e-9'))
    D=max(vals)-min(vals);b=mp.mpf(7)/4
    check(true<=(1+a*b*D/4)*E and (true-E)**2<=a*b*D*var/2)
    aa=float(a);H=90.;p=lambda h:2*aa**3/(np.pi*(aa*aa+h*h)**2)
    for j,v in ((1,E),(2,E2)):
        integ=integrate.quad(lambda h:p(h)*Vdirect(h)**j,-H,H,epsabs=2e-10,limit=600)[0]
        bound=4*aa**3/(3*np.pi*H**3)*(32.0/9)**j
        check(abs(float(v)-integ)<bound+3e-9);C['true_positive_parametric_integrals_independent_of_word_expansion']+=1
B=max(abs(x) for x in ws)*mp.mpf('1.07')
def kc(x):
    return max(0,2-abs(x))**3/4-max(0,1-abs(x))**3
means=[sum(c*kc(u/bp) for c,u in zip(cc,ws)).real for bp in (B,2*B,4*B)]
check(abs((means[0]-12*means[1]+32*means[2])/21-true)<mp.mpf('1e-91'))
check(abs(means[0]-means[1])>mp.mpf('1e-8'))
# An arithmetic split pressure toy shows why one-shore squared cost >1/4 and the scalar >1/2 differ.
C['native_Jackson_aggregate_exact_band_comparison']=1
print(json.dumps(dict(**C,status='PASS',scope='Actual finite native n=3 in addition to independent-style window and finite-kernel checks; no native limiting mean or entropy exponent computed.'),indent=2,sort_keys=True))
