if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact canonical integral and double-duration rounding controls."""
from fractions import Fraction
from pathlib import Path
import json


def integral(k):
    z=2*k+1
    a,b,c=Fraction(5,4),Fraction(3,2),Fraction(7,4)
    def F(t): return 16*t**(z+3)/(z+3)-40*t**(z+2)/(z+2)+25*t**(z+1)/(z+1)
    def G(t): return 16*t**(z+3)/(z+3)-56*t**(z+2)/(z+2)+49*t**(z+1)/(z+1)
    return 16*(F(b)-F(a)+G(c)-G(b))


def main():
    rows=[];ints=[]
    for k in range(1,9):
        I=integral(k)
        assert I>0
        ints.append({'k':k,'I':str(I)})
        for N in (41,1681):
            for lam in (5,6):
                L=1;r=0
                while L<N*N:
                    L*=lam;r+=1
                r+=2;L*=lam**2
                h2=Fraction(N*N,L)
                assert Fraction(1,lam**3)<=h2<=Fraction(1,lam**2)
                if N*5//4-k*r<=0:
                    continue
                total=Fraction()
                for m in range((5*N+3)//4,7*N//4+1):
                    d=m-k*r
                    w=16*Fraction(max(0,N-2*abs(2*m-3*N)),N)**2
                    total+=w*Fraction(m,N)**2*Fraction(d,N)**(2*k-1)/N
                # Integral approximation with d shift is finite control only.
                err=abs(total-I)
                assert err <= I*Fraction(10*k*k*r,N)+Fraction(1000,N)
                rows.append({'N':N,'k':k,'lambda':lam,'r':r,'h2':str(h2),'normalized_scale_error':float(err)})
    out={'exact_integrals':ints,'rounding_scale_fixture_count':len(rows),'scope':'finite exact canonical integral and integer duration rounding only','cases':rows}
    Path(__file__).with_name('double_log_insertion_order_one_bin_gram_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))


if __name__=='__main__':
    main()
