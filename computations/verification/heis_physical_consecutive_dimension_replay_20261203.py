"""No third-party packages. Give the public 800-cell ternary replay path as argv[1]."""
from fractions import Fraction as Q
from math import gcd,isqrt,prod
import runpy
from pathlib import Path
def verify(t,*m):
    if not t: raise ArithmeticError(m)
def up(q,d=10**14):
    q=Q(q);n=isqrt(q.numerator*d*d//q.denominator)
    return Q(n,d) if n*n*q.denominator==d*d*q.numerator else Q(n+1,d)
N=3**108+2;q=5034582746116891729456744192724659405059798211;p=671633
R=211336679933748764127405750978003027846195149545124
verify(N==p*q)
# Each displayed prime certifies by Pocklington a factored part F|z−1 with F>sqrt(z).
# All exponents one. Witness a=2 for every entry; no conjectural/prp leaves.
D={q:[575783850483392645711424037],
575783850483392645711424037:[186700340623668173058179],
186700340623668173058179:[31479928357355747],
31479928357355747:[430103363],
430103363:[2029,263],
5514481187115914572891:[68653987417969],
68653987417969:[687309661],687309661:[224611],
3914237455087:[46761731],8330165387:[79273,52541]}
done=set()
def prime(z):
    if z in done:return
    if z not in D:
        verify(2<=z<10**8 and all(z%i!=0 for i in range(2,isqrt(z)+1)),'leaf',z)
    else:
        F=prod(D[z]);verify(len(D[z])==len(set(D[z])) and (z-1)%F==0 and F*F>z,'Pocklington product',z,F)
        verify(pow(2,z-1,z)==1,'Fermat',z)
        for f in D[z]:
            prime(f);verify(gcd(pow(2,(z-1)//f,z)-1,z)==1,'Pocklington gcd',z,f)
    done.add(z)
factors={2:2,7:1,13:1,3229:1,8330165387:1,3914237455087:1,5514481187115914572891:1}
for t in (*factors,p,q): prime(t)
verify(R==prod(k**v for k,v in factors.items()))
def ringpow(exp):
    a,b=3,2;u,v=1,0
    while exp:
        if exp%2:u,v=(u*a+2*v*b)%N,(u*b+v*a)%N
        a,b=(a*a+2*b*b)%N,(2*a*b)%N
        exp//=2
    return (u,v)
verify(ringpow(R)==(1,0) and all(ringpow(R//s)!=(1,0) for s in factors),'exact R')
verify(16*R<N<17*R and 32*R<2*N<33*R)
wk=runpy.run_path(str(Path(__file__).with_name('replay_ternary_post_heisenberg_interval_20261202.py')))
# Universal post-prime-weight tightened chronological bound: 3.3,54 (literal).
s2=Q(N**3,10**160);a=Q(33,10)*up(s2);K=Q(p+1,p)*Q(q+1,q);b=54*s2*K*2
eps=a*a+26*a*b+Q(11,2)*b*b
verify(eps<Q(11351,10**8),'squared return distance',float(eps))
low=Q(0)
for k in range(17,33):
    z=(wk['L']*k*R+N-1)//N
    amp=1-Q(k*k,2)*eps; verify(amp>0)
    low+=amp**2*wk['lo'][z]/wk['WU']
verify(low-1>Q(1059,100),'physical Q/W',float(low-1))
print('PASS',len(done),'primes checked; exact seven distinct order factors; 16 actual original-window returns; Q/W lower',float(low-1))
