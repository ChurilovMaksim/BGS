#!/usr/bin/env python3
"""Independent exact arithmetic replay of the marked primitive-edge coefficient.
No finite physical trace, Egorov theorem, or asymptotic pair law is tested.
"""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
from math import sqrt,pi

def need(ok):
    if not ok: raise ArithmeticError("finite assertion failed")

ga0=(Q(0),Q(0))
def gadd(a,b):return (a[0]+b[0],a[1]+b[1])
def gmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gcon(a):return (a[0],-a[1])
def gs(s,z):return (s*z[0],s*z[1])
def add(p,q):
    r=dict(p)
    for k,z in q.items():r[k]=gadd(r.get(k,ga0),z)
    return {k:z for k,z in r.items() if z!=ga0}
def mul(p,q):
    r={}
    for (a,b),z in p.items():
        for (c,d),v in q.items():
            w=(a+c,b+d);r[w]=gadd(r.get(w,ga0),gmul(z,v))
    return {k:z for k,z in r.items() if z!=ga0}
def sc(s,p):return {k:gs(s,z) for k,z in p.items()}
def ct(s):return {(0,0):(Q(s),Q(0))}
def trigpair(k,l,z):return {(k,l):z,(-k,-l):gcon(z)}
def cosq(k):return trigpair(k,0,(Q(1,2),Q(0)))
def sinq(k):return trigpair(k,0,(Q(0),-Q(1,2)))
def T(n):k,l=n;return 3*k+2*l,4*k+3*l
def Ti(n):k,l=n;return 3*k-2*l,-4*k+3*l

# Elements (a,b) stand for a+b sqrt(2). No irrational float in any check.
def K(a=0,b=0): return (Q(a),Q(b))
def ka(x,y):return x[0]+y[0],x[1]+y[1]
def ks(a,x):return a*x[0],a*x[1]
def km(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def leq0(x):
    a,b=x
    if a<=0 and b<=0:return True
    if a>=0 and b>=0:return a==0 and b==0
    return a*a>=2*b*b if a<0 else a*a<=2*b*b
def absval(x):return ks(-1,x) if leq0(x) else x
def sq(x):return km(x,x)

def run():
    r=mul(add(ct(1),sc(-1,cosq(7))),add(ct(1),cosq(1)))
    rs={k:gs(1 if k[0]%2==0 else -1,z) for k,z in r.items()}
    co_p=trigpair(0,1,(-Q(3,10),-Q(2,5)))
    g=add(add(add(cosq(7),sc(Q(1,10),r)),sc(Q(1,100),mul(r,sinq(1)))),
          add(sc(Q(1,100),mul(rs,co_p)),ct(-Q(1,10))))
    need(len(g)==32 and g[(7,0)]==(Q(9,20),0) and (0,0) not in g)
    need(all(abs(k)<=9 and abs(l)<=1 and g[(-k,-l)]==gcon(g[(k,l)])
             for k,l in g))
    diag=sum((z[0]**2+z[1]**2)*Q(6*k*k+3*l*l-8*k*l,8)
             for (k,l),z in g.items())
    need(diag==Q(4794867,320000))
    A=Q(0);B=diag;pairs={}
    for n,z in g.items():
        m=T(n); k,l=n
        if m not in g:continue
        val=gmul(z,gcon(g[m]))[0]
        pairs[(n,m)]=str(val)
        A-=4*k*k*val
        B+=Q(6*k*k+3*l*l,4)*val
    need(pairs=={((1,-1),(1,1)):"-7/4000000",((-1,1),(-1,-1)):"-7/4000000"})
    need((A,B)==(Q(7,500000),Q(29967903,2000000)))
    # Independent finite truncation: directly enumerate all Fourier amplitudes,
    # combine collisions, square, and compare with the infinite exact variance.
    # B_R's Fourier factor 2πi is removed; exact V/π² is 4 × squared sum.
    lamInv=K(3,-2)
    for R in [1,2,4,8,16]:
        gR={}
        for (k,l),z in g.items():
            af=K(Q(k,2),-Q(l,4));bf=K(-Q(k,2),-Q(l,4))
            pp=(k,l);pm=Ti((k,l))
            for j in range(R):
                for p,ar in ((pp,af),(pm,km(bf,lamInv))):
                    wr,wi=gR.get(p,(K(),K()))
                    gR[p]=(ka(wr,ks(z[0],ar)),ka(wi,ks(z[1],ar)))
                pp,pm=T(pp),Ti(pm);af,bf=km(af,lamInv),km(bf,lamInv)
        v=K()
        for a,b in gR.values():v=ka(v,ks(4,ka(sq(a),sq(b))))
        err=absval(ka(v,ks(-1,(A,B))))
        gap=K(1)
        for j in range(R):gap=km(gap,lamInv)
        # 2*(200 sqrt3)^2/π²<27000 in units V/π².
        need(leq0(ka(err,ks(-27000,gap))))
    # One deliberately conservative rational interval for sqrt2, sqrt3 and pi.
    rt2lo=Q(1414213562,10**9);rt3up=Q(1732050808,10**9); pilo=Q(333,106)
    need(rt2lo**2<2 and rt3up**2>3 and 3<pilo<Q(22,7))
    def eb(R,kappa):
        return 400*rt3up*(3-2*rt2lo)**R+1500*rt3up*kappa*(400+Q(2800,6)*(7**R-1))
    e4=eb(4,Q(1,10**12));tau=Q(1,10**80)
    e48=eb(48,tau/(2*pilo))
    need(e4<Q(604,1000) and Q(63,20)*pilo-e4>9)
    need(e48<Q(2,10**34))
    evar=400*rt3up*e48
    # Fixed high charge j=10^78 at literal tau: b=j*tau=1/100.
    g1=sum((abs(a)+abs(b))*(abs(k)+abs(l)) for (k,l),(a,b) in g.items())
    need(g1==Q(7491,1000))
    piup=Q(355,113);rt2up=Q(1414213563,10**9)
    need(rt2up**2>2 and rt3up*piup*g1<41)
    need(pilo**2*(A+rt2lo*B)-evar>Q(2091,10))
    need(piup**2*(A+rt2up*B)+evar<Q(2092,10))
    need(Q(2091,10**5)*(1-Q(41**2,30000))>Q(197,10000))
    need((piup**2*(A+rt2up*B)+evar)/10000<Q(2092,100000))
    ecomplex=evar+(400*rt3up)**4*tau*tau/24
    ecos=evar/2+(200*rt3up)**4*tau*tau/24
    need(ecomplex<Q(2,10**31) and ecos<Q(1,10**31))
    return dict(nonzero_ordinary_modes=len(g),forward_intersections=len(pairs),
                exact_V_over_pi_squared=[str(A),str(B)],basis=["1","sqrt(2)"],
                finite_Qsqrt2_norm_checks=[1,2,4,8,16],
                high_charge_fixed="10^78",high_charge_loss_interval=["0.0197","0.02092"],
                e4_certified_upper="0.604",e48_certified_upper="2e-34",
                literal_normalized_modulus_error_below="2e-31",
                literal_normalized_cosine_error_below="1e-31",
                illustrative_float_V=pi*pi*(float(A)+sqrt(2)*float(B)),
                self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                exclusions=["no physical quantum traces","no long-time or Lean verification"])
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
