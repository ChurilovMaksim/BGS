"""Finite exact replay: Fejer packet multiplicities and Bernoulli thinning."""
from fractions import Fraction as Q
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("exact packet thinning identity")


def add(a,b):
    return (a[0]+b[0],a[1]+b[1])


def scale(a,c):
    return (a[0]*c,a[1]*c)


def square(a):
    return a[0]*a[0]+a[1]*a[1]


def main():
    cc=0
    for R in range(1,8):
        pairs=list(product(range(R+1),repeat=2))
        dct={}
        for b,c in product(pairs,repeat=2):
            d=(c[0]-b[0],c[1]-b[1])
            dct[d]=dct.get(d,0)+1
        for d in product(range(-R,R+1),repeat=2):
            check(dct[d]==(R+1-abs(d[0]))*(R+1-abs(d[1])))
            cc+=1
    phases=((1,0),(0,1),(-1,0),(0,-1))
    checks=0
    for n in (3,5,7,9):
        prob=[Q((i*3+2)%11,10) for i in range(n)]
        for m in range(1,2*n):
            z=[phases[((7*i+2)*m)%4] for i in range(n)]
            expected=Q(0)
            for bits in product((False,True),repeat=n):
                pr=Q(1)
                val=(0,0)
                for bit,p,y in zip(bits,prob,z):
                    pr*=p if bit else 1-p
                    if bit: val=add(val,y)
                expected+=pr*Q(square(val),n*n)
            mean=(0,0)
            for p,y in zip(prob,z):
                mean=add(mean,scale(y,p/n))
            exact=square(mean)+sum(p*(1-p)/n**2 for p in prob)
            check(expected==exact)
            checks+=1
    print(cc,"Fejer entries and",checks,"exact finite thinning identities")
if __name__=="__main__":
    main()
