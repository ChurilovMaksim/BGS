#!/usr/bin/env python3

"""Exact rational checks for selected finite T22 signed depth families.

Checks only finite formulas and bounds used in the analytic proof;
does not diagonalize the physical map or bound the complete trace."""

from collections import defaultdict
from fractions import Fraction as Q
from math import comb, factorial

def check(condition, message):
    if not condition:
        raise RuntimeError(message)

def exp_upper(x):
    n=48
    tail=x**(n+1)/factorial(n+1)/(1-x/(n+2))
    return sum(x**j/factorial(j) for j in range(n+1))+tail

def conv(a, b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            out[i+j] += c*d
    return out

def moment_poly(n):
    return [Q(comb(n,j+1)*(-n)**j, n*factorial(j)) for j in range(n)]

def gap_polys(k, beta):
    ps = [None]+[moment_poly(j) for j in range(1,k)]
    shifted = [None]
    for p in ps[1:]:
        shifted.append({(i,d-i):c*comb(d,i) for d,c in enumerate(p) for i in range(d+1)})
    polys = [{(0,0):Q(1)}]
    for a in range(1,k-1):
        out = defaultdict(Q, {(i,0):c for i,c in enumerate(ps[a+1])})
        for j in range(1,a):
            for (i,h), c in shifted[j].items():
                for (e,f), d in polys[a-j].items():
                    out[i+e,h+f+1] -= Q(a-j,h+f+1)*c*d
        polys.append(dict(out))
    result = []
    for p in polys:
        row = [Q(0)]*(1+max(i+j for i,j in p))
        for (i,j), c in p.items():
            coefficient = c*(2*beta)**(i+j)
            for z in range(j+1):
                row[i+z] += coefficient*comb(j,z)*(-1)**z
        result.append(row)
    return result

def pair_integral(a, b):
    return sum(c*d*Q(factorial(i)*factorial(j),factorial(i+j+1))
               for i,c in enumerate(a) for j,d in enumerate(b))

def alternating_actual(k,beta):
    polys=gap_polys(k,beta)
    weights=[Q(0)]*(k-1)
    for a, pa in enumerate(polys):
        for b in range(k-1-a):
            weights[a+b]+=pair_integral(pa,polys[b])
    integ=2*k*conv(weights,weights)[k-2]
    check(integ>0, "actual polynomial positive on full integral")
    x=k*beta
    e=sum((-x)**j/factorial(j) for j in range(26))
    r=x**26/factorial(26)
    check(0<x<1, "exp alternating")
    return integ*e,integ*(e+r)

def alternating_resonance(k,beta):
    n=24
    x=2*k*k*beta
    check(x<Q(23,5), "Bessel alternating range")
    h=[(-x)**j*Q(factorial(2*j),factorial(j)*factorial(j+1)) for j in range(n)]
    h2=conv(h,h)
    h4=conv(h2,h2)
    integ=2*k**4*sum(c/factorial(2*j+3) for j,c in enumerate(h4))
    # H is the trace of a unitary; truncation absolute error ≤r for L∈[0,k].
    r=x**n/(factorial(n)*factorial(n+1))
    check(r<Q(1,10**20), "Bessel tail")
    er=Q(k**4,3)*4*r*(1+r)**3
    return integ-er,integ+er

def verify_four_core():
    p=41;N=p**33;T=5*N//p;L=5*p**21;P=p**11
    s=Q(N,10**80)
    a=Q(1151,1000)
    w=Q(9,20)*s
    beta=T*s*s*Q(132066,640000)
    kappa=T*s*s*(Q(66033,160000)-Q(7,10**6))
    k=14
    err=k**3*s*a*kappa/6
    need_exp=Q(1)/(1-k*s*a)
    line=1-k*k*kappa/2
    check(err<Q(205,10**28) and line+err<-Q(12837,10**4),"line-only signed bound")
    check((k*s*a)**3*T*need_exp/6<Q(657,10**28),"line-only nonpairable absolute")
    print("Line-only at k14 below -1.2837; interline real >.2837; line nonpairable abs <6.57e-26.")
    k=13
    alpha=k*k*beta
    D=Q(3453,10**12)
    d=T*(p-1)**2*p**31//2
    weight=k**4*d*w**4
    check(alpha<Q(197,100) and weight<Q(14573,1000),"native marked mass")
    check(exp_upper(Q(197,100))<Q(718,100) and exp_upper(Q(591,100))<369,"e envelope")
    core=(4*alpha**2+17*alpha)*Q(718,100)
    both=(4*alpha**3+21*alpha**2)*Q(718,100)*D+alpha**2*369/(5*p**5)
    err=weight*(8*both+core*(7*Q(16,10**8)+Q(907,10**9)))
    check(err<Q(111,10**4),"crossed removal")
    al,ah=alternating_actual(k,beta)
    check(Q(1648308,10**5)<8*d*w**4*al<8*d*w**4*ah<Q(1648309,10**5),
          "real leading marked family integral")
    check(Q(1648308,10**5)-err-Q(1,10**6)>Q(1647,100),"real floor")
    print("T22 selected real nonpairable contribution at k13 >16.47.")

def shift(poly):
    ans=[Q(0)]*len(poly)
    for i,c in enumerate(poly):
        for j in range(i+1):
            ans[j]+=c*comb(i,j)*(-1)**j
    return ans

def trimconv(A,B,top):
    out=defaultdict(Q)
    for (a,i),u in A.items():
        for (b,j),v in B.items():
            if a+b<top:out[a+b,i+j]+=u*v
    return dict(out)

def model_P(k,beta,r):
    A=gap_polys(k,beta)
    lap=[]
    for shift1 in (False,True):
        terms=defaultdict(Q)
        for a,ap in enumerate(A):
            for i,c in enumerate(ap):
                if not shift1:
                    terms[a,i]+=c*factorial(i)
                else:
                    for j in range(i+1):
                        terms[a,j]+=c*comb(i,j)*factorial(j)
        lap.append(dict(terms))
    basic=[{(0,0):Q(1)}]
    shifted=[{(0,0):Q(1)}]
    for _ in range(r):
        basic.append(trimconv(basic[-1],lap[0],k))
        shifted.append(trimconv(shifted[-1],lap[1],k))
    G=[Q(0)]*(k+1)
    for h in range(r-1):
        poly=trimconv(basic[r-h],shifted[h],k)
        weight=(-1)**h*comb(r,h)
        for d in range(h+1,r):
            for (a,j),u in poly.items():
                if a+d<k:
                    G[a+d]+=weight*u*Q((d-h)**(j+r-1),factorial(j+r-1))
    return conv(G,G)[k]

def upper_exp(x):
    n=48
    return sum(x**j/factorial(j) for j in range(n+1))+x**(n+1)/factorial(n+1)/(1-x/(n+2))

def verify_larger_common_depth():
    p=41;N=p**33;T=5*p**32;P=p**16;Ps=p**11;U=P-P//p
    s=Q(N,10**80)
    beta=T*s*s*Q(132066,640000)
    w=Q(9,20)*s
    k=13;A=k*k*beta
    need_exp=Q(718,100)
    check(A<Q(197,100) and upper_exp(Q(197,100))<need_exp
          and upper_exp(Q(591,100))<369,"bath intensity")
    e0=sum((-k*beta)**j/factorial(j) for j in range(26))
    e1=e0+(k*beta)**26/factorial(26)
    lo=hi=err=tail=Q(0)
    for r in range(4,p+1):
        all_units=(U**r+(p-1)*(-P//p)**r)//P
        primref=all_units-3*U*U+3*U if r==4 else all_units
        root=T*(P**(r-1))
        for i in range(1,r):root*=p-i
        mass=root*all_units*w**(2*r)
        env=mass*k*Q(sum((j*(k-j))**(r-1) for j in range(1,k)),factorial(r-1))
        crude=mass*factorial(r-1)*k*comb(k+2*r-2,2*r-1)
        grid=crude*16*r*r/Ps*need_exp
        if r>=14:
            tail+=need_exp*env+grid
            continue
        lead=model_P(k,beta,r)*root*primref*w**(2*r)*factorial(r-1)*k
        if r%2==0:
            lo+=lead*e0;hi+=lead*e1
        else:
            lo-=lead*e1;hi-=lead*e0
        check(all_units>(Q(8,10) if r<=8 else Q(7,10))*P**(r-1),"unit closure denominator")
        exceptfrac=(Q(5*2**r,4*p**6)+Q(comb(2*r,r)*p,(p-r+1)*p**7)) if r<=8 else (Q(3*2**r,2*p**9)+Q(comb(2*r,r)*p,(p-r+1)*p**10))
        primitive_drop=Q(5*2**r,4*P)
        # One-orbit complete phase bound at q=11 uses sqrt(41)>32/5.
        check(Q(2*p,5*p**5)*Q(5,32)<Q(222,10**10),"primitive good frequency")
        D=Q(3453,10**12)
        both=(4*A**3+(8*r+5)*A*A)*need_exp*D+A*A*369/(5*p**5)
        core=(4*A*A+(8*r+1)*A)*need_exp*(Q(222,10**10) if r<=8 else Q(581,10**8))
        err+=(env+grid)*(both+core)+need_exp*crude*(exceptfrac+primitive_drop)+grid
        print("r",r,"nominal",float(lead*e0),flush=True)
    check(Q(229019,100000)<lo<=hi<Q(229021,100000),"signed center r4 through13")
    check(err<Q(361,100000),"crossing/grid/sieve sum")
    check(tail<Q(22,10000),"absolute tail all r=14..41")
    check(lo-err-tail-Q(1,10**4)>Q(2284,1000),"family lower")
    check(hi+err+tail+Q(1,10**4)<Q(2297,1000),"family upper")
    print("r4..13 signed center in (2.29019,2.29021), crossing/grid/sieve <.00361.")
    print("all r14 through 41 abs sum <.00220")
    print("whole r>=4 primitive alternating family: real in (2.284,2.297)")

def toy_phase():
    from itertools import permutations
    p=41; N=p**3
    x=[1,1+p,1+2*p]
    z=[(r+p*p*d)%N for r,d in zip(x,[1,2,-3])]
    ps=[(r,pow(r,-1,N)) for r in x]
    ms=[(-r,-pow(r,-1,N)) for r in z]
    check(all(sum(q[j] for q in ps+ms)%N==0 for j in (0,1)),"toy six-clock closure")
    for plus in permutations(ps):
        for minus in permutations(ms):
            seq=[q for pair in zip(plus,minus) for q in pair]
            phase=sum(a*d-b*c for j,(a,b) in enumerate(seq) for c,d in seq[j+1:])%N
            check(phase==0,"alternating exact Weyl phase")

def toy_lower_depth():
    from itertools import permutations
    p=5;N=p**9;d=3;Q0=p**4
    x=[1,1+p**d,1+2*p**d]
    for a0 in (1,2,3,4,Q0-1):
        for a1 in range((-2*a0)%p,Q0,p):
            a=[a0,a1,(-a0-a1)%Q0]
            check(all(t%p for t in a),"toy distinct-slope lifts")
            z=[(r+p**5*t)%N for r,t in zip(x,a)]
            ps=[(r,pow(r,-1,N)) for r in x]
            ms=[(-r,-pow(r,-1,N)) for r in z]
            check(all(sum(q[j] for q in ps+ms)%N==0 for j in (0,1)),"toy lower-depth closure")
            for plus in permutations(ps):
                for minus in permutations(ms):
                    seq=[q for pair in zip(plus,minus) for q in pair]
                    phase=sum(a*d-b*c for j,(a,b) in enumerate(seq) for c,d in seq[j+1:])%N
                    check(phase==0,"toy lower-depth alternating phase")

def verify_negative_split_depth():
    toy_lower_depth()
    toy_phase()
    from functools import lru_cache
    p=41;N=p**33;T=5*p**32;P=p**16
    s=Q(N,10**80)
    beta=T*s*s*Q(132066,640000)
    w=Q(9,20)*s
    D3=T*(p-1)*(p-2)*P**2*(P-P//p)*(P-2*P//p)
    k=13
    A=gap_polys(k,beta)
    R=[shift(a) for a in A]
    @lru_cache(None)
    def integ(side,a,b,c):
        ps=(A,R)[side-1]
        return sum(u*v*z*Q(factorial(i)*factorial(j)*factorial(l),factorial(i+j+l+2))
                   for i,u in enumerate(ps[a]) for j,v in enumerate(ps[b]) for l,z in enumerate(ps[c]))
    G=[Q(0)]*(k+1)
    for a in range(k):
        for b in range(k-a):
            for c in range(k-a-b):
                for h in (1,2):
                    if h+a+b+c<=k-1:
                        G[h+a+b+c]+=integ(h,*sorted((a,b,c)))
    I=conv(G,G)[k]
    e0=sum((-k*beta)**j/factorial(j) for j in range(26))
    e1=e0+(k*beta)**26/factorial(26)
    lo=2*k*D3*w**6*I*e0
    hi=2*k*D3*w**6*I*e1
    check(Q(384234833,10**8)<lo<hi<Q(384234835,10**8),"signed six-gap guard")
    alpha=k*k*beta
    mass=k**6*D3*w**6/6
    D=Q(3453,10**12)
    C=Q(14,10**11)
    check(alpha<Q(197,100) and mass<Q(6965,100),"native mass")
    check(exp_upper(Q(197,100))<Q(718,100) and exp_upper(Q(591,100))<369,"exp envelopes")
    crossed=mass*((4*alpha**3+29*alpha**2)*Q(718,100)*D
                 +alpha**2*369/(5*p**5)+(4*alpha**2+25*alpha)*Q(718,100)*C)
    check(crossed<Q(425,10**6),"absolute crossed remainder")
    err=crossed+Q(1,10**6)
    check(Q(3841,1000)<lo-err<hi+err<Q(3843,1000),"actual negative partner")
    for d in range(11,16):
        Dd=T*(p-1)*(p-2)*p**(2*(32-d))*(P-P//p)*p**d
        R=Q(p**(17-d),p-2)
        check(Q(Dd,D3)==R,"exact common-depth ratio")
        Ps=p**11
        check(Q(8,Ps)*2*15< Q(1,10**14),"clock comparison bound")
        check(Q(2*p,5*p**8)+Q(1,p**11)<Q(14,10**11),"lower period derivative guard")
        print("d=%d: normalized interval (-3.843,-3.841), ratio %s"%(d,R))
    print("Selected T22 real negative partner in (-3.843,-3.841).")
    print("Exact coherent model magnitude in (3.84234833,3.84234835).")

def verify_positive_split_depth():
    p=41;N=p**33;T=5*p**32;P=p**16;U=P-P//p
    s=Q(N,10**80)
    beta=T*s*s*Q(132066,640000)
    w=Q(9,20)*s
    k=13;A=k*k*beta
    j4=(U**4+(p-1)*(P//p)**4)//P-3*U*U+3*U
    D0=T*(p-1)*(p-2)*(p-3)*P**3*j4
    I=model_P(k,beta,4)
    exp_low=sum((-k*beta)**j/factorial(j) for j in range(26))
    nominal=D0*w**8*factorial(3)*k*I*exp_low
    check(nominal>Q(449228,10**5),"nominal magnitude")
    alpha=Q(197,100)
    check(A<alpha,"alpha bound")
    D=Q(3453,10**12)
    bb=(4*alpha**3+37*alpha**2)*Q(718,100)*D+alpha**2*369/(5*p**5)
    bc=(4*alpha**2+33*alpha)*Q(718,100)*Q(581,10**8)
    eps=Q(3,p**4)+Q(15,p**10)
    err=Q(7134,1000)*(bb+bc)+29*Q(818,100)*eps+Q(1,10**4)
    check(err<Q(25,1000) and nominal-err>Q(446,100),"signed all-order positive")
    for d in range(11,16):
        t=16-d
        Dd=T*(p-1)*(p-2)*(p-3)*p**(3*(32-d))*(p-1)*(p-3)*p**(2*(t-1)+3*d)
        R=Q(Dd,D0)
        if d==11: check(Q(446,100)*R>5975*10**13,"d11 positive scale")
        if d==15: check(Q(446,100)*R>7480,"d15 positive scale")
        print(d,"model",float(nominal*R),"strict selected lower",float(Q(446,100)*R))

def verify_joint_complement():
    p = 41
    ratio = sum(Q(p**(17-d),p-2) for d in range(11,16))
    check(Q(3841,1000)*ratio>479*10**6,"five depth sectors negative magnitude")
    check(Q(3843,1000)*ratio<4798*10**5,"five depth sectors finite absolute cap")
    remainder = 1+Q(".026678319")-Q("16.47")+Q("3.843")-Q("2.284")
    remainder += 4798*10**5-5975*10**13
    check(remainder < -597*10**14,"uncounted real nonpairable complement")
    print("Combined retained sectors force uncounted real nonpairable sum below -5.97e16.")


if __name__ == "__main__":
    verify_four_core()
    verify_larger_common_depth()
    verify_negative_split_depth()
    verify_positive_split_depth()
    verify_joint_complement()
