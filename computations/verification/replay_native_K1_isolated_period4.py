#!/usr/bin/env python3
"""Exact D144 cyclotomic mean-class replay for clocks not divisible by 3.

This certifies the finite period-four rectangle isolation, conditional on
the separate Galois conductor bound. It is not a trace-statistic test.
"""
D=Z=144
DEG,PERIOD=48,24


def mul(A,B):
    C={}
    for i,x in A:
        for j,y in B:
            k=(i+j)%Z
            C[k]=C.get(k,0)+x*y
    return list(C.items())


def fp(a,b):
    c2=[(7*a,1),(-7*a,1)]
    r4=mul([(0,2),(7*a,-1),(-7*a,-1)],[(0,2),(a,1),(-a,1)])
    sin2=[(a-36,1),(-a-36,-1)]
    mix10=[(b,-3),(-b,-3),(b+36,-4),(-b+36,4)]
    P=[0]*Z
    for i,x in ([(i,2000*x) for i,x in c2]+[(i,100*x) for i,x in r4]
                +[(i,5*x) for i,x in mul(r4,sin2)]+mul(r4,mix10)):
        P[i%Z]+=x
    return P


def red(P):
    P=P[:]
    for i in range(Z-1,DEG-1,-1):
        q=P[i];P[i]=0;P[i-DEG]-=q;P[i-DEG+24]+=q
    return tuple(P[:DEG])


def main():
    seen=set(); matches=[]; hist={}
    target=(-1709*PERIOD,)+(0,)*(DEG-1)
    for a in range(D):
        for b in range(D):
            if (a,b) in seen:
                continue
            orb=[];x,y=a,b;P=[0]*Z
            while (x,y) not in seen:
                seen.add((x,y));orb.append((x,y));P=[u+v for u,v in zip(P,fp(x,y))]
                x,y=(3*x-4*y)%D,(-2*x+3*y)%D
            h=len(orb)
            if (x,y)!=(a,b) or PERIOD%h:
                raise ArithmeticError('orbit closure')
            hist[h]=hist.get(h,0)+1
            if h%3 and red([(PERIOD//h)*v for v in P])==target:
                matches.append(orb)
    expected={1:4,2:14,4:280,8:144,12:768,24:384}
    if len(seen)!=D*D or hist!=expected or matches!=[[(48,24),(48,120),(96,120),(96,24)]]:
        raise ArithmeticError('exact mean-class certificate')
    print('PASS:',len(seen),'points; unique period-four mean class',matches[0])


if __name__ == '__main__':
    main()
