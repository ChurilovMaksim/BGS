"""Exact rational gates for finite n35–41 exceptional-set proof; not an analytic replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
def li(s):return int(s) if "e" not in s else int(s.split("e")[0])*10**int(s.split("e")[1])
rows={35:("1e45",F(1,10**6),F(1,10**8)),36:("1e45",F(1,10**6),F(2,10**8)),37:("3e44",F(3,10**6),F(1,10**7)),38:("9e43",F(1,10**5),F(3,10**7)),39:("3e43",F(3,10**5),F(2,10**6)),40:("8e42",F(1,10**4),F(6,10**6)),41:("23e41",F(1,3000),F(3,10**5))}
# Simple Archimedean pi bracket suffices.
assert (F(6,25)*F(314,100))**2/2-(F(6,25)*F(22,7))**4/24 > F(27,100)
assert sum(F(7,3)**j/F(__import__('math').factorial(j)) for j in range(12))>10
for n,(ls,b,q) in rows.items():
 N=41**n;L=li(ls);H=5*41**(n-1); beta=F(N,10**80); K=1800; c=F(K)/(beta*beta*N)
 assert 0<beta<=F(1,10**12) and 0<c<=F(46,1000)
 l0=0;t=F(1)
 while t<N:l0+=1;t*=F(29,5)
 M=2*l0+1; g=F(269,1000*M)
 assert 270*M<=L<H and 2-g>2*b
 D=F(2*N,L*L)+F(41*(1+16*n),5*L)
 assert D<q**4
 kappa=2*D/b**4
 lower=2*g-4*b-4*kappa-4*q
 upper=c*(F(9,4)+F(84,5)*L*beta*beta)**2
 assert lower>upper>0
 # Coarser elementary log10 prefactor: N<10^67 => pref 3.4e9 N^5/K < 10^342.
 assert F(3400000000)*N**5/K < 10**342
 m=(5*N+3)//4; assert 342-F(K*(m-1),N)/F(7,3)<-500
 # rational outward decimal certificate table in units 10^-6
 scale=10**6
 low_int=(lower*scale).numerator//(lower*scale).denominator
 up_int=-((-upper*scale).numerator//(-upper*scale).denominator)
 print(n,L,b,q,'M',M,'E_lower>',F(low_int,scale),'E_upper<',F(up_int,scale),'margin>',F(low_int-up_int,scale))

