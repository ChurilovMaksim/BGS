"""Finite exact sparse cyclic cluster and dual alias controls."""
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("signed blank cluster replay")


def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def mv(a,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in a)


def main():
    patterns=0
    for m in range(4,14):
        for R in range(1,(m-1)//3+1):
            for mask in range(1<<m):
                J=[j for j in range(m) if mask>>j&1]
                starts=sum(all(not(mask>>((j-t)%m)&1) for t in range(1,R+1)) for j in J)
                far=sum(min(b-a,m-b+a)>R for i,a in enumerate(J) for b in J[i+1:])
                need(abs(bool(J)-starts)<=far)
                patterns+=1
    I=((1,0),(0,1))
    L=((3,-2),(-4,3))  # L^T
    P=[I]
    for _ in range(45):
        P.append(mm(P[-1],L))
    z=list(product(range(-3,4),repeat=2))
    hits=0
    for m in (21,31,45):
        (a,b),(c,d)=tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(P[m],I))
        D=a*d-b*c
        for t in range(8,m-7):
            for x,y in product(z,repeat=2):
                u0,u1=mv(P[t],y)
                u,v=x[0]+u0,x[1]+u1
                kn=(d*u-b*v,-c*u+a*v)
                if all(k%D==0 for k in kn):
                    need(x==y==(0,0))
                hits+=1
    print(f"Cyclic Bernoulli cluster inequality: {patterns} exact indicator patterns")
    print(f"Balanced short dual representatives: {hits} exact finite alias checks")
if __name__=="__main__":
    main()
