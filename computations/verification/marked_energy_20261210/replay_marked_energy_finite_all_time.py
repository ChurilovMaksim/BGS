#!/usr/bin/env python3
"""Exact native constants and a high-precision actual centered-word diagnostic.
These are finite N and m tests, not asymptotic CUE tests. Requires mpmath for
matrix diagnostics, not the exact rational part.
"""
from fractions import Fraction as Q
import hashlib,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'primitive_edge_20261210'))
from replay_primitive_edge_normalization import need,add,mul,ct,sc,cosq,sinq,gs,trigpair

def native():
    r=mul(add(ct(1),sc(-1,cosq(7))),add(ct(1),cosq(1)))
    rs={k:gs(1 if k[0]%2==0 else -1,z) for k,z in r.items()}
    co=trigpair(0,1,(-Q(3,10),-Q(2,5)))
    return add(add(add(cosq(7),sc(Q(1,10),r)),sc(Q(1,100),mul(r,sinq(1)))),
               add(sc(Q(1,100),mul(rs,co)),ct(-Q(1,10))))
def main():
    g=native()
    c=[sum((abs(a)+abs(b))*(abs(k)+abs(l))**p for (k,l),(a,b) in g.items())
       for p in (1,2)]
    need(c==[Q(7491,1000),Q(51871,1000)])
    tau=Q(1,10**80);piup=Q(355,113)
    raw=(piup*c[0])**2*tau*tau*10**154+piup**2*c[1]*tau
    norm=(raw+106*tau*tau*10**154)/(1-106*tau*tau)
    need(raw<Q(56,100000) and norm<Q(67,100000))
    # m=1 is included explicitly. All tests are original centered products of
    # translated physical midpoint Weyl kicks, not synthetic traceless matrices.
    import mpmath as mp
    mp.mp.dps=112
    e=lambda z:mp.exp(2j*mp.pi*z)
    mpq=lambda x:mp.mpf(x.numerator)/x.denominator
    rt2=mp.sqrt(2);lam=3+2*rt2;un=mp.mpf('.5');up=-1/(2*rt2)
    sn=-un/lam;sp=up/lam
    rows=[]
    for N in (3,5,7):
        M=mp.matrix(N); roots=[e(mp.mpf(h)/N) for h in range(N)]
        inv8=pow(8,-1,N);inv2=pow(2,-1,N)
        for x in range(N):
            for y in range(N):
                M[x,y]=roots[-inv8*(3*x*x-2*x*y+3*y*y)%N]/mp.sqrt(N)
        def A(dq,dp):
            a=mp.matrix(N)
            for (k,l),(re,im) in g.items():
                z=(mpq(re)+1j*mpq(im))*e((k*dq+l*dp)/N)*(-1 if k*l%2 else 1)
                for x in range(N):a[x,(x+l)%N]+=z*roots[k*(x+inv2*l)%N]
            return a
        for tt in ('1e-80','0.001'):
            t=mp.mpf(tt);U=mp.expm(1j*N*t*A(0,0))*M
            for m in ((1,N,2*N) if N<=5 else (1,N+1)):
                d=[((lam**-j*un+lam**-(m-1-j)*sn)/(1-lam**-m),
                    (lam**-j*up+lam**-(m-1-j)*sp)/(1-lam**-m)) for j in range(m)]
                need(sum(max(abs(x),abs(y)) for x,y in d)<=1/rt2+mp.mpf('1e-105'))
                prs=[]
                for sig in (-1,1):
                    P=mp.eye(N)
                    for x,y in d:P=P*mp.expm(1j*N*t*A(sig*x,sig*y))*M
                    prs.append(sum(P[i,i] for i in range(N)))
                Um=U**m;actual=abs(sum(prs)/2-sum(Um[i,i] for i in range(N)))
                ub=(N*t*t*(mp.pi*mpq(c[0]))**2+abs(t)*mp.pi**2*mpq(c[1]))
                need(actual<=ub*(1+mp.mpf('1e-25')))
                rows.append(dict(N=N,m=m,tau=tt,amplitude_error=mp.nstr(actual,7),bound=mp.nstr(ub,7)))
    return dict(exact_C_over_two_pi_powers=[str(x) for x in c],exact_range_max_N="1e308",
                normalized_root_energy_error_bound="0.00067*sqrt(B)",mpmath=mp.__version__,
                precision_dps=mp.mp.dps,finite_trace_rows=rows,
                self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                exclusions=["no asymptotic law","stress coupling 0.001 is not literal BGS"])
if __name__=="__main__":print(json.dumps(main(),sort_keys=True))
