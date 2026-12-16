from fractions import Fraction as Q
import json
from math import factorial
D = 10**80
A = Q(1151, 1000)
p = 41
def check(ok, label):
    if not ok:
        raise ArithmeticError(label)
# From the exponential series, e>27/10, e<11/4, so
# log(41)<15/4 and log(5/41)<-2.
partial = sum(Q(1, factorial(j)) for j in range(6))
check(Q(27,10) < partial < partial + Q(7,4320) < Q(11,4), "e bounds")
check(27**15 > 10**15*p**4 and Q(11,4)**2 < 8 < Q(41,5), "logarithm guards")
w = sum(16*(1-4*abs(Q(5*k,41)-Q(3,2)))**2 for k in range(11,15))
check(w == Q(16*2228,1681), "clock weights")
out=[]
for n,e,g,L,H,bcap,zcap,vmin in [
    (31,Q(1,1600),Q(9,10),116,612,Q(15,10**6),Q(99666,10**5),Q(2106,100)),
    (32,Q(1,200),Q(999,1000),121,149,Q(1,20),Q(6592,10000),Q(921,100))]:
    N = p**n
    T = 5*N//p
    s = Q(N,D)
    check(Q(15*n,4)-2 < L, "clock length logarithm")
    check((1/e + 2*(1+L)/(1-e))/3 < H, "cotangent average")
    check((A*s)**3*T/(3*e) < 1-g, "Cayley cubic remainder")
    b = s*s*A*A*N*H**2/(4*g*g)
    check(b < bcap, "bad barrier count")
    lost = (2*bcap*(8*n+1)*Q(5,41) if n==31
            else Q(40,41)*(2*bcap+Q(1,40))+Q(1,N))
    check(1-(88*e)**2/2-2*lost > zcap, "phase-unwound trace")
    check(w*zcap**2 > vmin, "canonical lower bound")
    out.append({"exponent":n,"canonical_gt":str(vmin)})
for n in (1,2):
    N=p**n
    T=5*N//p
    z=next(t for t in range(17,N,41) if t*t%N==2)
    lam=(3+2*z)%N
    seen=set()
    counts=[0]*T
    for i in range(N):
        if i in seen:
            continue
        x=i
        ell=0
        while x not in seen:
            seen.add(x)
            x=x*lam%N
            ell+=1
        check(x==i and T%ell==0,"dilation orbit")
        for j in range(0,T,T//ell):
            counts[j]+=1
    check(counts == [8*sum(j%p**r==0 for r in range(n))+(j==0)
                      for j in range(T)],"bare profile")
print(json.dumps({"scope":"finite","canonical":out,"small_rank_profile_fixtures":2},sort_keys=True))

