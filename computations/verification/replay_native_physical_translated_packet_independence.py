"""Integer/rational guards for the translated and affine packet theorems.
No simulation of a growing-clock trace, leaf regularity or defect limit.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def need(ok):
    if not ok:
        raise ArithmeticError("translated packet arithmetic check failed")


def plus(z,w):
    return z[0]+w[0],z[1]+w[1]


def times(z,w):
    return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]


def scale(a,z):
    return a*z[0],a*z[1]


def sq(z):
    return z[0]**2+z[1]**2


def conj(z):
    return z[0],-z[1]


def det(A):
    a,b,c,d=A
    return a*d-b*c


def adj(A):
    a,b,c,d=A
    return d,-b,-c,a


def trp(A):
    a,b,c,d=A
    return a,c,b,d


def act(A,v):
    a,b,c,d=A
    x,y=v
    return a*x+b*y,c*x+d*y


def symbol():
    a={}
    def add(k,z):
        a[k]=plus(a.get(k,(0,0)),z)
    for k in (-7,7):
        add((k,0),(F(1,2),0))
    add((0,0),(-F(1,10),0))
    r=Counter()
    for i,x in [(0,1),(7,-F(1,2)),(-7,-F(1,2))]:
        for j,y in [(0,1),(1,F(1,2)),(-1,F(1,2))]:
            r[i+j]+=x*y
    for i,x in r.items():
        add((i,0),(F(x,10),0))
        for s in (-1,1):
            add((i+s,0),(0,-s*F(x,200)))
            add((i,s),scale((1-2*(i%2))*F(x,1000),(-3,-4*s)))
    return {k:z for k,z in a.items() if z!=(0,0)}


def strip_and_phase(count):
    tau=F(1,10**80)
    a=symbol()
    need(len(a)==32 and all(abs(x)+abs(y)<=9 and abs(y)<=1 for x,y in a))
    need(a[1,0]==(F(1,20),-F(1,200)))
    need(a[2,0]==(0,-F(1,400)))
    need(a[0,1]==(-F(3,1000),-F(4,1000)))
    need(a[7,0]==a[-7,0]==(F(9,20),0))
    need(all(a[-x,-y]==conj(z) for (x,y),z in a.items()))
    # Rational l1 bound via separating the pure q terms into real and
    # imaginary parts and noting the off-axis factors are multiples of 3+4i.
    cost=F(0)
    for (x,y),z in a.items():
        if abs(x)==7 and y==0:
            continue
        if y==0:
            cost+=abs(z[0])+abs(z[1])
        else:
            need(sq(z)==(F(5,3)*z[0])**2)
            cost+=F(5,3)*abs(z[0])
    need(cost<=F(28,100))
    main=2*7**2*F(2,3)*F(9,20)**2
    need(main==F(1323,100))
    need(main>(3+10**9*tau)**2)
    need(main+(9*cost)**2<20)
    need(F(25,16)*20<(6-10**9*tau)**2)
    # Reverse and forward strip exclusions including the j=1 witness.
    S=(3,4,2,3)
    ST=trp(S)
    IT=trp(adj(S))
    reflect=(1,0,0,-1)
    D=(3,-4,2,-3)
    for k in ((1,0),(2,0),(7,0),(0,1),(3,4)):
        left=scale(det(D),act(trp(adj(D)),k))
        need(left==act(IT,act(reflect,k)))
        forward=k
        reverse=act(ST,left)
        for j in range(251):
            if j==(1 if k==(3,4) else 0):
                target=(1,0) if k==(3,4) else k
                need(forward==target and reverse==act(reflect,target))
                need(forward in a and reverse in a)
            else:
                need(abs(forward[1])>=3 and abs(reverse[1])>=3)
                need(forward not in a and reverse not in a)
            count["two_sided_strip_checks"]+=2
            forward=act(IT,forward)
            reverse=act(ST,reverse)
    # Sign witness in units of (2/3)^(3/2).
    b1=times((0,-1),a[1,0])
    b2=times((0,-2),a[2,0])
    J=times(b2,times(conj(b1),conj(b1)))[0]
    need(J==F(99,8000000) and J/2>3*10**9*tau)
    need(F(2,3)*sq(b1)/36>F(1,1000)**2)
    need(F(1,3)*sq(a[0,1])>F(1,1000)**2)
    z=(-F(3,5),F(4,5))
    for _ in range(3):
        z=times(z,z)
    gap=sq(plus(z,(-1,0)))
    need(gap==F(672,625)**2 and gap>1>(16*10**12*tau)**2)
    need(5**200>10**80)
    need(20000*F(5,4)+200*10**5+40*F(5,4)<10**8)
    count["literal_symbol_terms"]+=len(a)


def graph_bounds(count):
    lo,hi=F(29,5),F(6)
    need((lo-3)**2<8<(hi-3)**2)
    tau=F(1,10**80)
    e=F(1,10**6)
    need(10**3*4000*tau<e)
    need(hi+2*e<7)
    den=lo-e-e/10
    need(den>5)
    need((1/lo+e)/10+e<den/10)
    need(e/10+1/lo+e<F(1,4))
    need(7/den**2<1)
    need(e*max(1/(lo-F(1,2)),2/(1-2/lo))<F(1,10**5))
    count["graph_margin_sets"]+=1


def sign(a,b):
    # sign(a+b sqrt(2)) for integers a,b.
    if not b:
        return (a>0)-(a<0)
    if a<0:
        return -sign(-a,-b)
    if b>0:
        return 1
    return 1 if a*a>2*b*b else -1


def pell(count):
    near=set()
    for b in range(-100000,100001):
        for norm in (-1,1):
            v=2*b*b+norm
            if v<0 or isqrt(v)**2!=v:
                continue
            for a in {isqrt(v),-isqrt(v)}:
                x,y=3*a-4*b,2*a-3*b
                need(x*x-2*y*y==norm)
                f=sign(x,y)
                if sign(2*f*x-1,2*f*y)>0 and sign(2-f*x,-f*y)>0:
                    near.add((a,b))
                    need(abs(x)==1 and y==0)
                count["quadratic_units"]+=1
    need(near=={(3,2),(-3,-2)})
    need(F(5,2)**2<8)


def covers(count):
    matrices=((1,0,0,1),(0,1,1,0),(3,-4,2,-3),(2,1,1,4),
              (2,1,0,3),(3,0,-2,2),(-3,1,1,2),(4,1,0,2))
    frequencies=tuple(product(range(-3,4),repeat=2))
    dual={}
    for A in matrices:
        d=abs(det(A))
        ker={tuple(x%d for x in act(adj(A),u))
             for u in product(range(d),repeat=2)}
        need(len(ker)==d)
        for k in frequencies:
            x,y=act(trp(adj(A)),k)
            dual[A,k]=(F(x,det(A)),F(y,det(A)))
            e=Counter((k[0]*q+k[1]*p)%d for q,p in ker)
            need(len(set(e.values()))==1)
            need((len(e)==1)==(x%d==y%d==0))
            count["inverse_fibre_characters"]+=1
            for v in frequencies:
                j=act(trp(A),k)
                w=act(adj(A),v)
                need(j[0]*w[0]+j[1]*w[1]==det(A)*(k[0]*v[0]+k[1]*v[1]))
                count["cotangent_pairings"]+=1
    for A,B in product(matrices,repeat=2):
        for l,r in product(frequencies,repeat=2):
            u,v=dual[A,l],dual[B,r]
            pulled=all(s.denominator==1 for s in u+v) and plus(u,v)==(0,0)
            direct=all(s.denominator==1 for s in u) and act(trp(B),u)==scale(-1,r)
            need(pulled==direct)
            count["two_cover_fourier_tests"]+=1


if __name__=="__main__":
    counts=Counter()
    graph_bounds(counts)
    strip_and_phase(counts)
    pell(counts)
    covers(counts)
    print("PASS",dict(sorted(counts.items())))
