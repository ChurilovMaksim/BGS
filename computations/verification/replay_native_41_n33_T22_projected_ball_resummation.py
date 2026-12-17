#!/usr/bin/env python3
"""Exact rational guards for T22 nested Weyl-ball resummation."""

def replay_mixed():
    """Exact guard for mixed-parent all-order block Jacobi projected subtotals."""
    from fractions import Fraction as Q
    from math import factorial


    def need(x,name):
        if not x:
            raise RuntimeError(name)


    p=41
    N=p**33
    T=5*p**32
    w=Q(9*N,20*10**80)
    need(sum(Q(373,100)**j/factorial(j) for j in range(36))>41,"log p < 3.73")
    for k in (13,14):
        out={}
        for d in (9,10,11):
            Pd=p**d
            Td=5*p**(d-1)
            group=p**(11-d)
            M=p**(33-2*d)
            need(Pd*Td*M==T,"macro clock/visit identity")
            C=(1+Q(373*d,100))/3+Q(1,2)
            out[d]=Q(20,p)+k*T*w*w*(4*C+Q(1,2)+Q(2,Pd)+(group-1))
            print(k,d,format(float(out[d]),".14g"))
        need(out[9]<278 and out[10]<Q(1547,100) and out[11]<10,"macro model caps")
        need(out[10]+out[11]<26,"mixed parent signed cap")
        if k==13:
            need(out[10]<Q(144,10) and out[11]<Q(92,10)
                 and out[10]+out[11]<24,"k13 sharper mixed cap")
    d=10;t=16-d
    D4=T*(p-1)*(p-2)*(p-3)*p**(3*(32-d))*(p-1)*(p-3)*p**(2*(t-1)+3*d)
    from math import comb
    need(comb(13,8)*D4*w**8*(1-Q(3,p**d))>212*10**15,"bare mixed positive guard")
    print("Signed d10-minus-d11 mixed subtotal bound <26 (k13 <24).")
    print("Literal selected positive bare mixed primitive class k13 >2.12e17.")


def replay_mixed_independent():
    from fractions import Fraction as F
    from math import comb, factorial
    p=41
    N=p**33
    P11=p**11
    P10=p**10
    T=5*p**32
    s=F(N,10**80)
    w=F(9,20)*s
    def guard(x, what):
        if not x:
            raise ArithmeticError(what)
    guard(sum((F(373,100)**i/factorial(i) for i in range(11)),F(0))>41,"log")
    def cp(e):
     return (1+e*F(373,100))/3+F(1,2)
    def S(e,k):
     return F(20,p)+k*w*w*T*(4*cp(e)+F(1,2)+F(2,p**e)+(p-1 if e==10 else 0))
    guard(S(10,13)<F(144,10) and S(10,14)<F(155,10),"d10 coarse trace")
    guard(S(10,13)+S(11,13)<24 and S(10,14)+S(11,14)<26,"mixed trace")
    d=10
    t=16-d
    D=T*(p-1)*(p-2)*(p-3)*p**(3*(32-d))*(p-1)*(p-3)*p**(2*(t-1)+3*d)
    pos=D*w**8*comb(13,8)*(1-F(3,p**(16-t)))
    q=p**(33-d)
    td=5*p**(d-1)
    x=13**2*w**2*q
    pair=td*x/(1-x)
    guard(td*q==T and pair<F(194,100),"pairable")
    guard(pos>F(2128,1000)*10**17+24+pair,"large mixed null compensation")
    print("d10",float(S(10,13)),float(S(10,14)))
    print("mixed",float(S(10,13)+S(11,13)),float(S(10,14)+S(11,14)))
    print("d10 mixed positive bare",float(pos))
    print("mixed pairable bound",float(pair))


def replay_pure_independent():
    from fractions import Fraction as F
    from math import comb, factorial
    p=41
    N=p**33
    P=p**11
    T=5*p**32
    L=5*p**21
    s=F(N,10**80)
    w=F(9,20)*s
    def guard(x, what):
        if not x:
            raise ArithmeticError(what)
    guard(3<F(22,7), "pi bounds use elementary 3<pi<22/7")
    guard(sum((F(373,100)**i/factorial(i) for i in range(11)),F(0))>41,"log")
    cp=(1+11*F(373,100))/3+F(1,2)
    guard(cp==F(1451,100),"conditional coefficient")
    for k,lim in ((13,F(92,10)),(14,F(10))):
        bound=F(20,p)+k*w*w*T*(4*cp+F(1,2)+F(2,P))
        guard(bound<lim,"pure subtotal")
        print(k,"pure subtotal envelope",float(bound))
    d=11
    q=p**(33-d)
    td=5*p**(d-1)
    M=L//td
    KK=p**(33-2*d)
    guard(M==KK and q==M*P and td*q==T,"divisor")
    x=13**2*w*w*q
    pair=td*x/(1-x)
    guard(pair<F(194,100),"absolute pairable minus empty")
    D=T*(p-1)**2*(p-2)*(p-3)**2*p**(3*(32-d)+2*(15-d)+3*d)
    pos=D*w**8*comb(13,8)*(1-F(3,p**4)-F(1000,P))
    guard(pos>F(12663,10000)*10**14+F(92,10)+pair,"compensated strict lower")
    print("d11 positive inside projection",float(pos))
    print("d11 pairable envelope",float(pair))


if __name__ == "__main__":
    replay_mixed()
    replay_mixed_independent()
    replay_pure_independent()

