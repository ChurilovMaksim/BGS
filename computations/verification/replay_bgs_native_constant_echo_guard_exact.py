"""Finite exact dual lattice identities for the early-window strip."""
from fractions import Fraction as F
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("constant echo strip replay")


def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def mv(a,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in a)


def sub(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))


def transpose(a):
    return tuple(zip(*a))


def det(a):
    (x,y),(z,w)=a
    return x*w-y*z


def invariant(k):
    return 2*k[0]**2-k[1]**2


def main():
    eye=((1,0),(0,1))
    L=((3,-4),(-2,3))
    Lm=eye
    rep=0
    for m in range(1,81):
        Lm=mm(Lm,L)
        A=sub(Lm,eye)
        Adual=transpose(A)
        d=det(A)
        need(d<0)
        for k in product(range(-4,5),repeat=2):
            if k==(0,0):
                continue
            need(invariant(k)!=0)
            z=mv(Adual,k)
            need(invariant(z)==d*invariant(k))
            need(2*max(abs(z[0]),abs(z[1]))**2>=abs(d))
            rep+=1
    print(f"Dual-lattice product invariant and shortest-frequency guard: {rep} exact integer cases")
    print("Fixed-radius strip normalization uses only these arithmetic identities")
if __name__=="__main__":
    main()
