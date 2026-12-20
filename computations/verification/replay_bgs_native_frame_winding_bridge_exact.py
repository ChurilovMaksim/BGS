"""Finite exact arithmetic checks for the compatible-fibre character cocycle."""
from random import Random

L=((3,-4),(-2,3))
Li=((3,4),(2,3))
I=((1,0),(0,1))
def product(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def difference(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def determinant(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def apply(a,v):
    return tuple(sum(x*y for x,y in zip(r,v)) for r in a)
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def transpose(a):
    return tuple(zip(*a))
def adj(a):
    return ((a[1][1],-a[0][1]),(-a[1][0],a[0][0]))
def main():
    rng=Random(960)
    pp=[I]; qq=[I]
    for _ in range(10):
        pp.append(product(pp[-1],L));qq.append(product(qq[-1],Li))
    checked=0
    for m in range(2,11):
        F=difference(pp[m],I)
        d=abs(determinant(F))
        for _ in range(80):
            x=(rng.randrange(d),rng.randrange(d))
            char=tuple(y%d for y in apply(adj(transpose(F)),x))
            if any(z%d for z in apply(transpose(F),char)):
                raise ArithmeticError('compatibility')
            seq=[(rng.randrange(-5,6),rng.randrange(-5,6)) for _ in range(m)]
            left=sum(dot(char,apply(qq[t+1],step)) for t,step in enumerate(seq))
            y=(0,0)
            for step in seq:
                v=apply(L,y)
                y=tuple(a+b for a,b in zip(v,step))
            if (left-dot(char,y))%d:
                raise ArithmeticError((m,seq,char,left,y))
            checked+=1
    print(f'exact compatible character / winding cocycle: {checked} controlled records')
if __name__=='__main__':
    main()
