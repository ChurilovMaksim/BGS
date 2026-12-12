"""Exact coefficient and margin checks for the geometric alpha_* bracket."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from collections import defaultdict
def main():
    def atan_inv(n, terms):
        lo = sum(Q((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(terms))
        hi = lo + Q((-1)**terms, (2*terms+1)*n**(2*terms+1))
        return min(lo,hi), max(lo,hi)
    a,b = atan_inv(5,16)
    c,d = atan_inv(239,8)
    pi_lo,pi_hi = 16*a-4*d,16*b-4*c
    assert Q('3.14159') < pi_lo < pi_hi < Q('3.14160')
    sq2_lo,sq2_hi = Q('1.41421'),Q('1.41422')
    assert sq2_lo**2 < 2 < sq2_hi**2
    # H=2 log(1+sqrt(2))=4 atanh(sqrt(2)-1).
    def H_bounds(z):
        p = sum(4*z**(2*j+1)/(2*j+1) for j in range(18))
        return p,p+4*z**37/(37*(1-z*z))
    H_lo,H_hi = H_bounds(sq2_lo-1)[0],H_bounds(sq2_hi-1)[1]
    assert Q('1.762') < H_lo < H_hi < Q('1.763')
    r = {0:Q(1),1:Q(1),7:Q(-1),6:Q(-1,2),8:Q(-1,2)}
    def evaluate_r(qsign, second=False):
        return sum(c*qsign**j*(-4*j*j if second else 1) for j,c in r.items())
    assert evaluate_r(1) == evaluate_r(-1) == 0
    assert evaluate_r(1,True)==392 and evaluate_r(-1,True)==8
    A=196+evaluate_r(-1,True)/10+evaluate_r(1,True)*Q(3,500)
    assert A == Q(24894,125) and A*pi_lo/(2*sq2_hi)>221
    # r(x)*sin(x), with s_{-j}=-s_j.
    s=defaultdict(Q)
    for j,u in r.items():
        for k in [1+j,1-j]:
            if k:
                s[abs(k)] += (u/2 if k>0 else -u/2)
    s={k:-4*k*k*v/100 for k,v in s.items() if v}
    cc={j:-4*j*j*c/10 for j,c in r.items() if j}
    cc[7]-=196
    pp={j:(2-4*j*j)*c for j,c in r.items()}
    assert cc=={1:Q('-.4'),6:Q('7.2'),7:Q('-176.4'),8:Q('12.8')}
    assert s=={1:Q('-.04'),2:Q('-.08'),5:Q('-.25'),6:Q('-.72'),8:Q('1.28'),9:Q('.81')}
    assert pp=={0:2,1:-2,7:194,8:127,6:71}
    common=set(cc)&set(s)
    assert common=={1,6,8} and all(abs(s[j]/cc[j])==Q(1,10) for j in common)
    assert Q('1.005')**2>Q('1.01')
    T_hi=(abs(cc[7])+sum(abs(cc[j])*Q('1.005') for j in common)+
          sum(abs(u) for j,u in s.items() if j not in common)+sum(map(abs,pp.values()))/100)
    assert T_hi < Q('202.01') and T_hi*pi_hi/(2*sq2_lo)<Q('224.5')
    tau,R=Q(1,10**80),Q(1,10**19)
    assert 3*10**10*tau/(R-tau)<Q(1,2)
    V_hi=Q(62677248488,32000000)*pi_hi**2
    assert V_hi<19332
    assert V_hi*tau*tau/2+4*Q('.06')*(tau/R)**3/(1-tau/R)<tau
    assert 2*(2*H_lo-226*tau)>Q('7.04')
    assert 220/(4*H_hi)>31 and 225/Q('7.04')<32
    print("fixed Hessian / pi^2 =",A,"uniform T upper =",T_hi)
    print("certified: 31 tau < 1/2 - alpha_* < 32 tau")

if __name__=="__main__":
    main()
