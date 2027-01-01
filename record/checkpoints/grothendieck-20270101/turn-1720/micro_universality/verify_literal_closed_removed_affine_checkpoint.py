#!/usr/bin/env python3
"""Exact finite affine/deck-root controls only, not the analytic/Wiener estimates."""
from fractions import Fraction as F
from random import Random
import json
rng=Random(1701)
def req(c,x):
    if not c:raise ArithmeticError(x)
# Each eigen-direction in rational toy hyperbolic linear map diag(lam, 1/lam).
# Check precise affine solve and scaled coefficients.
cases=checks=0
for lam0 in (5,6,7,9):
    for l in range(2,17):
        for D in range(l+1,l+12):
            m=l+D
            for lam in (F(lam0),F(1,lam0)):
                z=F(rng.randrange(-17,18),19)
                C=F(rng.randrange(-17,18),23)
                B=(1-lam**l)*z
                x=(lam**D*B+C)/(1-lam**m)
                y=lam**l*x+B
                req(lam**D*y+C==x,("close",lam,l,D,B,C))
                req(lam**l*z+B==z,"standalone")
                req(x-z==((lam**D-1)*z+C)/(1-lam**m),"x-z formula")
                dzx=(lam**D-1)/(1-lam**m)
                dzy=(1-lam**l)/(1-lam**m)
                # Compare exact finite difference to coefficients.
                u=F(1,31)
                xp=(lam**D*(1-lam**l)*(z+u)+C)/(1-lam**m)
                yp=lam**l*xp+(1-lam**l)*(z+u)
                req((xp-z-u)-(x-z)==dzx*u,"x-z affine")
                req(yp-y==dzy*u,"retained y affine")
                for j in range(l):
                    base=max(F(1,lam0)**j,F(1,lam0)**(l-j))
                    req(abs(lam**j*dzx)<=2*base,("removed shift",lam,l,D,j))
                    checks+=1
                for j in range(D):
                    base=max(F(1,lam0)**j,F(1,lam0)**(D-j))
                    req(abs(lam**j*dzy)<=2*base,("retained shift",lam,l,D,j))
                    checks+=1
                cases+=1;checks+=5
# True integer L and exact rational fixed-grid points; late carrier equivalence.
def mm(A,B):return [[sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)] for i in range(2)]
def mv(A,z):return tuple(sum(A[i][j]*z[j] for j in range(2)) for i in range(2))
def powm(A,n):
    if n<0:
        A=[[A[1][1],-A[0][1]],[-A[1][0],A[0][0]]]
        n=-n
    out=[[1,0],[0,1]]
    for _ in range(n):out=mm(out,A)
    return out
L=[[3,-4],[-2,3]]
carrier=0
for l in range(1,16):
    M=powm(L,l);a=M[0][0]-1;b=M[0][1];c=M[1][0];d=M[1][1]-1
    det=a*d-b*c
    for _ in range(35):
        n1,n2=rng.randrange(-50,51),rng.randrange(-50,51)
        z=(F(d*n1-b*n2,det),F(-c*n1+a*n2,det))
        req(tuple(Mz-u for Mz,u in zip(mv(M,z),z))==(n1,n2),"closed grid")
        for j in range(l):
            u,v=mv(powm(L,j),z),mv(powm(L,j-l),z)
            req(all((a-b).denominator==1 for a,b in zip(u,v)),("carrier",l,j))
            carrier+=1
print(json.dumps({
 "status":"PASS","affine_branch_cases":cases,"affine_formula_and_shift_checks":checks,
 "true_integer_closed_grid_late_carrier_checks":carrier,
 "scope":"Exact finite affine branch solve/shift directions and actual bare integer closed-grid carrier. No analytic polynomial A norm or native residual proof formalized."
},sort_keys=True,indent=2))
