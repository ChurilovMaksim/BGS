"""Exact native quarter-grid derivatives and midpoint winding pulses."""
from fractions import Fraction as F


def need(x):
    if not x:
        raise ArithmeticError("echo pulse control")


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def jet(x,y):
    # x,y are in quarter-turn units, derivatives in angular variables.
    R={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
    iunit=((1,0),(0,1),(-1,0),(0,-1))
    out=[(0,0) for _ in range(5)]
    for k in range(-9,10):
        for l in (-1,0,1):
            if l==0:
                re=2000*(abs(k)==7)+100*R.get(k,0)-400*(k==0)
                im=5*(R.get(k+1,0)-R.get(k-1,0))
            else:
                r=(-1 if k%2 else 1)*R.get(k,0)
                re,im=-3*r,-4*l*r
            z=mul((re,im),iunit[(k*x+l*y)%4])
            factors=((0,k),(0,l),(-k*k,0),(-k*l,0),(-l*l,0))
            for j,u in enumerate(factors):
                t=mul(z,u)
                out[j]=(out[j][0]+t[0],out[j][1]+t[1])
    need(all(y==0 for x,y in out))
    return [x for x,y in out]


L=((3,-4),(-2,3))


def mv(a,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in a)


def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def inv(a):
    (x,y),(z,w)=a
    d=x*w-y*z
    return ((F(w,d),F(-y,d)),(F(-z,d),F(x,d)))


def main():
    X=(1,1)
    Y=(0,0)
    L_v=mv(L,(2,0))
    need(all(x%4==0 for x in sub(mv(L,mv(L,X)),X)))
    rows=[]
    for p in (mv(L,X),mv(L,mv(L,X)),mv(L,Y)):
        q=tuple(x+y for x,y in zip(p,L_v))
        diff=sub(jet(*q),jet(*p))
        need(all(x%4==0 for x in diff))
        rows.append(tuple(x//4 for x in diff))
    need(rows==[(12528,0,260,96,0),(-12528,0,-260,-96,0),(0,0,87824,0,0)])
    I=((1,0),(0,1))
    P=[I]
    for _ in range(25):
        P.append(mm(L,P[-1]))
    checks=0
    for m in range(3,25):
        A=tuple(sub(row,iden) for row,iden in zip(P[m],I))
        for t0 in range(1,m):
            for rho in ((0,1),(0,-1),(0,2)):
                u=mv(P[m-t0],rho)
                e=mv(inv(A),u)
                r=[mv(P[t],e) if t<t0 else sub(mv(P[t],e),mv(P[t-t0],rho))
                   for t in range(m+1)]
                need(r[0]==r[-1])
                for i in range(m):
                    need(sub(r[i+1],mv(L,r[i]))==((0,-rho[1]) if i==t0-1 else (0,0)))
                need(sub(mv(P[t0],u),rho)==mv(A,rho))
                checks+=1
    print("Three actual quarter-grid angular derivative jets: exact integer checks")
    print(f"Midpoint periodic winding and chord reindex lattice: {checks} exact pulse cases")


if __name__=="__main__":
    main()
