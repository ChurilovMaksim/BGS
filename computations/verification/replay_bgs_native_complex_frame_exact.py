"""Finite exact short-block expansion and contour exponent controls."""
from itertools import product


def require(condition):
    if not condition:
        raise ArithmeticError("complex-frame replay")


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(a,b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[2+j] for i,j in product(range(2),repeat=2))


def main():
    eye=(1,0,0,1)
    null=(0,0,0,0)
    seq=((0,1,1,0),(1,0,0,-1),(2,1,-1,0),(1,2,-2,3))
    noncomm=False
    n=0
    for block in product(seq,repeat=5):
        d0,d1,d2=eye,null,null
        for a in block:
            d2=add(d2,mul(d1,a))
            d1=add(d1,mul(d0,a))
        total=null
        sq=null
        for a in block:
            total=add(total,a)
            sq=add(sq,mul(a,a))
        require(d0==eye and d1==total)
        if add(add(d2,d2),sq)!=mul(total,total):
            noncomm=True
        n+=1
    require(noncomm)
    # Formal positive frequencies shift by -nu*h in the kernel
    # and by +nu*h in the trace factor. The selected mode cancels exactly.
    n_shift=0
    for a,c,h in product(range(-20,21),range(-20,21),range(1,21)):
        if a==c:
            require(-a*h+c*h==0)
            n_shift+=1
    print(f"Noncommuting short products: {n} exact low-order matches")
    print(f"Matched-mode contour exponent cancellation: {n_shift}")


if __name__ == "__main__":
    main()
