#!/usr/bin/env python3
"""Directed exact level-29 native hard Fejer certificate, at literal tau."""
from fractions import Fraction as Q
from math import isqrt, factorial
import json

D=10**100
def up(x):
    x=Q(x)
    return Q(isqrt((x.numerator*D**2)//x.denominator)+1,D)
def lo(x):
    x=Q(x)
    return Q(isqrt((x.numerator*D**2)//x.denominator),D)
def ck(test, tag):
    if not test: raise RuntimeError(tag)
def q10(x):
    x=Q(x)
    return (x.numerator*10**18+x.denominator-1)//x.denominator
def exp_lo(x, k=32):
    return sum(Q(x)**j/factorial(j) for j in range(k))
def exp_up(x, k=32):
    return exp_lo(x,k)+Q(x)**k/factorial(k)/(1-Q(x,k+1))
def wsum(f,d,q):
    vals=[f(j) for j in range(d+2)]
    out=Q(0)
    for k in range(d+1):
        out+=vals[0]*q**k/(1-q)**(k+1)
        vals=[b-a for a,b in zip(vals, vals[1:])]
    ck(vals==[0],"finite difference degree")
    return out

n=29;p=41;N=p**n;T=5*N//p;h=8*T;L=10**15
rh=p**(n//2)
rN=up(N); lrN=lo(N); N4=up(rN)
s=Q(N,10**80);a=Q(1151,1000); pi=Q(157,50); pi_hi=Q(22,7)
sigma=Q(66037,160000); b=150*s;kap=s*s*T
ck(T%2==1 and T<10**51 and 4*L*rh<T and 2*L<rh and T<2**160,"arithmetic cutoff")
H=Q(9,8)+128*(n-1); G=Q(9,8)+32*(n-1)
ck(a*a*(up(2*H)+up(2*G)*(1+Q(6*L,T)))<180 and 125*a<150 and b<Q(1,10),"old dynamic")
h1=s*up(sigma*Q(T,8*L)); h2=180*kap/Q(14*L,5); d2=2*b*h1+b*s; c=s+d2
gamma=up(sigma*kap)+180*kap/lo(L)
Gam=rN*gamma
xi=180*rN*kap/lo(L)
E4=2*(1+8*(n//2)); ER=2*(1+16*(n//2))
C4=a*up(up(E4))*s*N4*up(T)
Kbase=2*C4+xi
S=L; K2=Q(0); K4=Q(0); St4=Q(0); St2=Q(0); cnt=0
while S:
    C=(S+15)//16 if S>1 else 0
    f=(up(Q(1,2*C)) if C else 1)/pi
    F=2*up(2*C+1)+up(2*(S-C))
    K2+=Gam*f
    K4+=Kbase*f
    St4+=Kbase*Kbase*f*F
    St2+=Gam*Gam*f*F
    S=C;cnt+=1
# One common seam via three factor-four Markov screens.
seam_skew=up(4*cnt*Gam*Gam*40/(2*pi*pi*T))
ck(exp_lo(Q(7,3),10)>10 and 1+15*Q(7,3)<40 and L==10**15,"harmonic sum by grouping log decades")
bridge_nuc=4*N*42*L*gamma*up(2*L+1)/T
bridge_hs=2*Gam*up(Q(L*(L+1),T))+pi_hi*Gam*L*up(2*L+1)/(2*T)
# S4 of physical first dynamic far gauge by weighted dyadic Weyl bands.
dy4=up(up(E4))/(1-up(Q(1,2))) + up(up(Q(8*L*rh,T)))/(1-up(up(Q(1,2))))
hf4=a*s*N4*up(T)*dy4/lo(8*L)
dyrow=up(ER)/(lo(8*L)*(1-up(Q(1,2))))+160*up(Q(2*rh,T))
# All low multipliers at |j|<=L; both dynamic high conjugations use hf4.
rawR4=C4*up(2*L+1)/T
Y4=2*b*hf4+b*rawR4
Yl4=xi*up(2*L+1)/T
Yh4=rN*d2+Yl4
dy1hs=T*(2*rN*b**3+4*b*hf4**2+8*b*b*rN*h1)
dy2hs=T*(rN*h2*(2*rawR4+Y4+Yl4)+(rawR4+Yl4)*Yh4)
Ehs=dy1hs+dy2hs+bridge_hs+St4
Enuc=N*T*(2*b**3+2*b*h1*h1+4*b*b*h1+h2*(2*c+d2)+c*d2)+bridge_nuc+St2
dZ=rN*(h1+h2)+K2
V4=C4+xi
Kpow2=max(2*dZ,Gam)
tail2=2*rN*h2+2*seam_skew+xi*(1+2/pi)
tail4=max(2*(K4+hf4+rN*h2),V4)
ck(Ehs<1500000 and Enuc<161*10**25 and dZ<544*10**10 and Gam<781*10**10 and V4<111,"one-step norms")
ck(2*dZ<11*10**12 and Gam+Ehs<782*10**10,"power A")
ck(Q(1,2)*tail4**2+tail2<50001,"power R2")
ck(Q(1,2)*Kpow2**2+rN*tail2<601*10**23,"power R1")
ck(a*a*s*s*T*(up(up(E4))+2*dy4/lo(8*L))**2<Q(6,10**20),"physical L entry fourth")
ck(a*s*up(T)*(up(ER)+2*dyrow)<Q(13,10**10),"physical L row")
# Hard gate, circular wrap, nearest-root rounding, cluster leakage.
eps=a*s
ck(10*eps*rN<Q(1,100) and 10*pi_hi*rN/T<Q(1,100) and Q(1,10)/lrN<Q(1,100),"wide Poisson")
ck(Q(100,99)**2*Q(10001,10000)*Q(100,199)*Q(47,10)<3,"wide local cap")
ck(2*(pi-1)>pi_hi and Q(51,100)**2<Q(1,100)*(2*pi-Q(51,100))**2 and (Q(1,2)+Q(2,T))**2*pi_hi**2<3,"circle separation")
D2=(782*10**10)**2
ck((Gam+pi_hi*Ehs/2)**2<D2,"nearest-grid angle spread")
gbar=8*n+1
freq={0:Q(4,5),**{j:Q(8,p**j) for j in range(1,n)},n:Q(1,T)}
ck(sum(freq.values())==1 and sum(v*p**j for j,v in freq.items())==gbar
  and sum(v*up(p**j) for j,v in freq.items())<3
  and sum(v*p**j*up(p**j) for j,v in freq.items())<10*lrN,"period g moments")
mismatch=Ehs**2+V4**4
corr=4*mismatch+8*dZ**2
Ic=2*gbar+24*corr/lrN
S=25000
ck(Ic<S,"actual bin cluster square mass")
BH=6*16*2*S*D2
Btheta=Q(26,25)*16*2*S*D2
# Exact canonical signed bare contraction and physical terminal shadow.
A=lambda t: 11*10**12+782*10**10*t
C=6*(4*A(20)*20*rN+6*A(20)**2*2*gbar+4*A(20)**3*6+A(20)**2*64*S)
bare=Q(40,41)*(20*(2*(N*41+1640)-2*N)-3936*(2*N*N-N-2*(N*41+1640)))/(57600*N**2)
frozen_shadow=T*(4*BH+4*C)/N**2
drive=55*h*Btheta/N**2
K=2*(41**9-1)
ck(Q(7*N+1,4*T)<15 and 41**9>16*1024**4 and 41**(n-9)-2>4,"carrier, exact atom support")
ex=4*T*Q(2*(S**2+S)+2*K*K+4*K*(S+1),N**2)
# Cyclic time and true inverse. Same period moments for every T-block.
def caps(t):
    ell=Q(6,10**20)*(1+t)**2
    rho=Q(13,10**10)*(1+t)
    r2=1500000*t+50001*(1+t)**2
    r1=161*10**25*t+601*10**23*(1+t)**2
    return A(t),ell,rho,r2,r1
def work(j):
    A1,ell,rho,r2,r1=caps(j+1)
    alpha=rN*ell
    beta=2*rho*r1+r2**2
    return 88*rN*A1+20*gbar*A1*A1+4*(gbar*alpha**2+6*alpha*beta+beta**2)
cr=5
q=1/exp_lo(Q(cr,8),12)
rad=wsum(work,8,q)
A1,ell,rho,r2,r1=caps(1)
BP2=18*(4*A1*20*rN+6*A1**2*2*gbar+8*A1*(rN*ell*gbar+3*r2**2)+8*(N*gbar*ell**2+r2**4))
ec=exp_up(cr)
Apeak=2*(ec-1-cr)/cr**2+4*ec/h
V=4*(ec+exp_up(cr-2))
Kell=up(Apeak*V)+Q(51,100)*8*Apeak/pi
ck(Kell<103,"outward shifted radial envelope")
ward=Q(h,N)*(16*Q(BH,N)+4*Kell*(8*rad/N+8*BP2/N))
final=bare+frozen_shadow+drive+ex+ward
ck(BH<Q(N,10**14) and drive<Q(1,10**12) and ex<Q(1,10**8),"angular, atom charges")
ck(rad/N<Q(144,10**8) and BP2/N<Q(12,10**8) and ward<Q(1,200),"Ward charges")
ck(frozen_shadow<Q(56,10000) and final<Q(-122,1000),"finite true sign")
print(json.dumps({
 "n":n,"Lambda":L,"q_up_q18":q10(q),"nuclear_res_upper":q10(Enuc),
 "gamma_hs_upper":q10(Gam),"gauge_hs_upper":q10(dZ),
 "dynamic1_hs_upper":q10(dy1hs),"dynamic2_hs_upper":q10(dy2hs),
 "bridge_hs_upper":q10(bridge_hs),"static_hs_upper":q10(St4),
 "one_step_hs_upper":q10(Ehs),"row_limit_guard":q10(a*s*up(T)*(up(ER)+2*dyrow)),
 "residual2_taylor_plus_y":q10(Q(1,2)*tail4**2+tail2),
 "residual1_taylor_plus_y":q10(Q(1,2)*Kpow2**2+rN*tail2),
 "I_cluster_q18":q10(Ic),"BH_over_N_q18":q10(Q(BH,N)),
 "frozen_shadow_q18":q10(frozen_shadow),"adapted_drive_q18":q10(drive),
 "atom_removal_q18":q10(ex),"rad_over_TN_q18":q10(rad/N),
 "BP2_over_N_q18":q10(BP2/N),"ell1_q18":q10(Kell),
 "true_ward_q18":q10(ward),"final_signed_q18":q10(final)
},sort_keys=True))
