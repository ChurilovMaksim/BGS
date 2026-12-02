#!/usr/bin/env python3
"""Finite arithmetic audit of the near-affine shadow coding. Not a Gibbs proof."""
from collections import deque
from math import comb

L = (3,-4,-2,3)
LI = (3,4,2,3)
C = (1,-2,-1,1)
R = (1,0,0,-1)


def mat(a,b):
    return tuple(sum(a[i*2+k]*b[k*2+j] for k in range(2))
                 for i in range(2) for j in range(2))


def mp(a,x,d):
    return ((a[0]*x[0]+a[1]*x[1])%d,(a[2]*x[0]+a[3]*x[1])%d)


def add(x,y,d):
    return ((x[0]+y[0])%d,(x[1]+y[1])%d)


def sub(x,y,d):
    return add(x,(-y[0],-y[1]),d)


def orbit(x,a,n,d):
    xs=[]
    for _ in range(n):
        xs.append(x)
        x=mp(a,x,d)
    return xs


def check(ok,why):
    if not ok:
        raise ArithmeticError(why)


def roots(m):
    a,b,c,e=(1,0,0,1)
    for _ in range(m):
        a,b,c,e=mat((a,b,c,e),L)
    d=abs((a-1)*(e-1)-b*c)
    generators=[(1-e,c),(b,1-a)]
    points={(0,0)}
    todo=deque(points)
    while todo:
        for g in generators:
            x=add(todo[0],g,d)
            if x not in points:
                points.add(x)
                todo.append(x)
        todo.popleft()
    check(len(points)==d,"period-group size")
    return d,points


def norm(x,d):
    return max(min(y,d-y) for y in x)


def encode(y,v,d,m,eps):
    bad=tuple((j, (9*z[0]//d,9*z[1]//d))
              for j,(z,t) in enumerate(zip(orbit(y,L,m,d),v))
              if norm(sub(z,t,d),d)*eps>d)
    return bad


def main():
    cases=degrees=nonperiodic=checks=0
    for m in range(1,6):
        denom,pts=roots(m)
        d=denom*13
        pts={tuple(u*13 for u in x) for x in pts}
        for v in [(0,0),(1,0),(3,4),(denom,-2*denom),(denom//3,denom)]:
            v=add((0,0),v,d)
            nonperiodic+=v not in pts
            vo=orbit(v,L,m,d)
            for a,sigma in [(C,1),(R,-1),(mat(C,R),-1)]:
                x=min(pts,key=lambda u: sub(u,(d//2,d//3),d))
                xo=orbit(x,L if sigma==1 else LI,m,d)
                track=[add(mp(a,u,d),t,d) for u,t in zip(xo,vo)]
                for eps in (64,96):
                    row=set()
                    col={}
                    y0=mp(a,x,d)
                    for w in pts:
                        y=add(y0,w,d)
                        code=encode(y,track,d,m,eps)
                        direct=encode(w,vo,d,m,eps)
                        check(tuple(j for j,_ in code)==tuple(j for j,_ in direct),"affine mask")
                        checks+=1
                        if len(code)<=2:
                            check(code not in row,"distinct row code")
                            row.add(code)
                            # In the column y, a shift of x by a^{-1}w gives
                            # the same mismatch as the corresponding row difference w.
                            det=a[0]*a[3]-a[1]*a[2]
                            ai=tuple(det*t for t in (a[3],-a[1],-a[2],a[0]))
                            x1=sub(x,mp(ai,w,d),d)
                            code1=tuple((j, (9*z[0]//d,9*z[1]//d))
                                        for j,z in enumerate(orbit(x1,L if sigma==1 else LI,m,d))
                                        if j in {k for k,_ in code})
                            check(code1 not in col,"distinct column code")
                            col[code1]=x1
                    cap=sum(comb(m,j)*81**j for j in range(min(m,2)+1))
                    check(len(row)==len(col)<=cap,"finite bound")
                    cases+=1
                    degrees+=len(row)+len(col)
    print(f"PASS {checks} exact affine mask checks, {cases} row-column cases, "
          f"{degrees} retained codes; {nonperiodic} open translation tracks.")


if __name__=="__main__":
    main()
