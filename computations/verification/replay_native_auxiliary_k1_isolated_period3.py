#!/usr/bin/env python3
"""Exact cyclotomic mean-class enumeration on the whole denominator-784 torus.

This verifies the finite isolation step, not the Galois conductor bound or
Lindemann--Weierstrass argument. All computations use integers.
"""
D = Z = 784
DEG, STEP, PERIOD = 336, 56, 168


def mul(A,B):
    out={}
    for i,x in A:
        for j,y in B:
            k=(i+j)%Z
            out[k]=out.get(k,0)+x*y
    return list(out.items())


cache={}


def qparts(a):
    if a in cache:
        return cache[a]
    c2=[(7*a,1),(-7*a,1)]
    r4=mul([(0,2),(7*a,-1),(-7*a,-1)],[(0,2),(a,1),(-a,1)])
    sin2=[(a-196,1),(-a-196,-1)]
    rows=([(i%Z,2000*x) for i,x in c2]
          +[(i,100*x) for i,x in r4]
          +[(i,5*x) for i,x in mul(r4,sin2)])
    cache[a]=(r4,rows)
    return cache[a]


def addf(P,a,b):
    r4,rows=qparts(a)
    for i,x in rows:
        P[i]+=x
    for i,x in r4:
        P[(i+b)%Z]-=3*x
        P[(i-b)%Z]-=3*x
        P[(i+b+196)%Z]-=4*x
        P[(i-b+196)%Z]+=4*x


def key(P,fac):
    P=[v*fac for v in P]
    for i in range(Z-1,DEG-1,-1):
        q=P[i]
        if q:
            P[i]=0
            for j in range(6):
                P[i-DEG+STEP*j]-=q*((-1)**j)
    return tuple(P[:DEG])


def main():
    target_points=[(280,672),(504,672),(392,224)]
    P=[0]*Z
    for a,b in target_points:
        addf(P,a,b)
    target=key(P,PERIOD//3)
    seen=bytearray(D*D); matches=[]; hist={}
    for a in range(D):
        for b in range(D):
            if seen[a*D+b]:
                continue
            x,y=a,b; orb=[]; P=[0]*Z
            while not seen[x*D+y]:
                seen[x*D+y]=1
                orb.append((x,y))
                addf(P,x,y)
                x,y=(3*x-4*y)%D,(-2*x+3*y)%D
            h=len(orb)
            if (x,y)!=(a,b) or PERIOD%h:
                raise ArithmeticError('orbit closure')
            hist[h]=hist.get(h,0)+1
            if key(P,PERIOD//h)==target:
                matches.append(orb)
    expected={1:4,2:14,3:64,4:24,6:224,8:16,12:384,21:448,24:256,42:1568,84:2688,168:1792}
    if sum(seen)!=D*D or hist!=expected or matches!=[target_points]:
        raise ArithmeticError('exact mean-class certificate')
    print('PASS:',D*D,'points;',sum(hist.values()),'orbits; unique target orbit',matches[0])


if __name__ == '__main__':
    main()
