"""Finite exact replay for the cyclic minimizer test; not an asymptotic proof."""
from collections import Counter
from itertools import product

S = (3, 4, 2, 3)
W = (0, -1, 1, 6)

def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def powers(A,n):
    out=[(1,0,0,1)]
    for _ in range(n):
        out.append(mul(out[-1],A))
    return out

def period(P):
    a,b,c,d=P
    return (a-1,b,c,d-1)

def det(P):
    a,b,c,d=P
    return a*d-b*c

def residue(D,b):
    a,c,d,e=D
    x,y=b
    h=abs(det(D))
    return ((e*x-c*y)%h,(-d*x+a*y)%h)

def valid(x):
    m=len(x)
    if not -2*m <= sum(x) <= 2*m-1:
        return False
    for i in range(m):
        s=0
        for n in range(1,m):
            s+=x[(i+n-1)%m]
            if not -2*n-1 <= s <= 2*n:
                return False
    return True

def check(m):
    Sp,Wp=powers(S,m),powers(W,m)
    DS,DW=period(Sp[m]),period(Wp[m])
    seen=set()
    winds=Counter()
    for x in product(range(-3,3),repeat=m):
        if not valid(x):
            continue
        r=residue(DW,(sum(a*p[0] for a,p in zip(x,Wp)),sum(a*p[2] for a,p in zip(x,Wp))))
        if r in seen:
            raise SystemExit((m,"duplicate abstract representative",x))
        seen.add(r)
        a,b=sum(xj*p[1] for xj,p in zip(x,Sp)),sum(xj*p[3] for xj,p in zip(x,Sp))
        winds[residue(DS,(a,b))]+=1
    g=2 if m%2 else 4
    if len(seen)!=abs(det(DW)) or len(winds)*g!=abs(det(DS)) or set(winds.values())!={g}:
        raise SystemExit((m,len(seen),len(winds),Counter(winds.values())))
    for r in winds:
        for i in range(1,g):
            shift=residue(DS,(i,0))
            q=tuple((a+b)%abs(det(DS)) for a,b in zip(r,shift))
            if q in winds:
                raise SystemExit((m,"seed cosets overlap",r,i))
    print(f"PASS m={m}: {len(seen)} exact quotient representatives; every physical label has {g} canonical words")

for m in range(3,8):
    check(m)
