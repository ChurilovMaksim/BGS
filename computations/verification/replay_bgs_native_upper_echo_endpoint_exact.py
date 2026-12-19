"""Exact finite recurrence and endpoint telescoping for Ad traces."""
from fractions import Fraction as F


def need(x):
    if not x:
        raise ArithmeticError("upper echo endpoint replay")


I=((1,0),(0,1))
M=((0,1),(1,0))
K=((F(3,5),F(4,5)),(F(-4,5),F(3,5)))
D=((1,0),(0,-1))


def tr(a):
    return tuple(zip(*a))


def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def sub(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))


def scale(a,f):
    return tuple(tuple(x*f for x in r) for r in a)


def power(a,k):
    if k<0:
        return power(tr(a),-k)
    out=I
    for _ in range(k):
        out=mul(out,a)
    return out


def ad(a,b):
    return mul(mul(a,b),tr(a))


def ip(a,b):
    return F(sum(x*y for r,s in zip(a,b) for x,y in zip(r,s)),2)


def main():
    U=mul(K,M)
    count=0
    for m in range(2,32,2):
        X=I
        vals=[ip(D,D)]
        bs=[]
        ds=[]
        for t in range(m):
            Kt=ad(power(M,t),K)
            vk=ad(Kt,D)
            c=ip(D,vk)
            d=ip(D,ad(X,sub(vk,scale(D,c))))
            X=mul(X,Kt)
            vals.append(ip(D,ad(X,D)))
            need(vals[-1]==c*vals[-2]+d)
            bs.append(c)
            ds.append(d)
            h=m-t
            Ah=ad(mul(power(U,-h),power(M,h)),D)
            prev=ad(mul(power(U,1-h),power(M,h-1)),D)
            need(d==ip(D,ad(power(U,m),sub(prev,scale(Ah,c)))))
            count+=1
        for H in range(1,m+1):
            carry=vals[m-H]
            for t in range(m-H,m):
                carry=carry*bs[t]+ds[t]
            need(carry==vals[-1])
    print(f"Actual algebra of the right-interaction recurrence and endpoint source: {count} rational controls")
    print("Products of the final multipliers retain all earlier signed source terms")
if __name__=="__main__":
    main()
