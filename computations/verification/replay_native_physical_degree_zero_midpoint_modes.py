#!/usr/bin/env python3
"""Exact finite midpoint tests; integer fixtures, no estimate by sampling."""
from itertools import product


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def sigma(v,w):
    return v[0]*w[1]-v[1]*w[0]


def act(v,j,n):
    x,y = v
    for _ in range(j):
        x,y = (3*x+2*y)%n,(4*x+3*y)%n
    return x,y


def midpoint(n,p,t):
    # Work in Z[X]/(X^n-1), X=e_n(1); X^(n/p)-periodic coefficient
    # differences vanish at X for this prime power n.
    G = list(product(range(n),repeat=2))
    half = pow(2,-1,n)
    phase = {(x,y):(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n for x,y in G}
    coeff = {(x,y):(3*x+5*y+x*y)%7-3 if x or y else 0 for x,y in G}
    A = {(x,y):[0]*n for x,y in G}
    for (a,b),c in coeff.items():
        for x in range(n):
            A[x,(x+b)%n][(a*(x+half*b))%n] += c
    count = 0
    for k in sorted({2,3,t,t+1,2*t}):
        h = k//2
        # C = M^h A M^(k-h) with each sqrt(n) normalization omitted.
        C = A
        for j in range(k):
            B = {v:[0]*n for v in G}
            for x,y in G:
                for z in range(n):
                    f,row = (phase[x,z],C[z,y]) if j<h else (phase[z,y],C[x,z])
                    for r,a in enumerate(row):
                        B[x,y][(r+f)%n] += a
            C = B
        for l1,l2 in ((0,0),(1,0),(0,1),(-1,2),(n//p,-n//p)):
            a,b = -l2,l1
            tr = [0]*n
            for x in range(n):
                for i,c in enumerate(C[(x+b)%n,x]):
                    tr[(i+a*(x+half*b))%n] += c
            diff = [sum(tr[i]*tr[(i+j)%n] for i in range(n)) for j in range(n)]
            for v in G:
                x,y = act(v,h,n)
                u = act(v,k,n)
                for w,c in coeff.items():
                    z = ((u[0]+w[0]-v[0])%n,(u[1]+w[1]-v[1])%n)
                    f = half*(sigma(u,z)-sigma(w,v))+l1*x+l2*y
                    diff[f%n] -= n**k*c*coeff[z]
            require(diff==diff[n//p:]+diff[:n//p],"midpoint physical-matrix fold")
            count += 1
    return count


def probes(n,q):
    # Compare P4 with the direct row-0 phase in W_-r W_v W_mu W_-w.
    H = list(product(range(0,n,n//q),repeat=2))
    modes = list(product(range(2*n),repeat=2)) if n==9 else [(1,0),(-2,3),(7,-5)]
    cases = 0
    for (a,b),(c,d) in product(H,repeat=2):
        if not (a or b):
            continue
        for (x,y),(i,j) in product(modes,product(range(2),repeat=2)):
            u,v = (x+a-c-n*i)%(2*n),(y+b-d-n*j)%(2*n)
            direct = u*v+a*(b-2*v)+x*(y+2*b-2*v)-c*(2*b+2*y-2*v-d)
            formula = n*(n*i*j+u*j-v*i)+a*d-b*c+x*(b+d)-y*(a+c)
            require((direct-formula)%(2*n)==0,"two-sided shifted symbol and fold")
            if (a+c+n*i)%(2*n)==(b+d+n*j)%(2*n)==0:
                require(((a-c-n*i)%(2*n),(b-d-n*j)%(2*n))==(2*a,2*b),
                        "zero translation leaves nonzero linear frequency")
            cases += 1
    return cases


def coarse(n,q,t,r):
    H = list(product(range(0,n,n//q),repeat=2))
    b = 2,-1
    count = 0
    for m in range(2*t):
        s = (m+1)//2-1
        for v in H:
            w = act(v,m,n)
            j = sigma(b,act(v,s%t,n))%n
            require(w==act(v,(m+2*r)%t,n)
                    and j==sigma(b,act(v,(s+r)%t,n))%n,"coarse marker period")
            # D_w M^(m-s) D_b M^s D_-v: pull D_w past M^(m-s).
            x = act(w,(s-m)%t,n)
            require(x==act(v,s%t,n) and sigma(b,x)%n==j,"projector eigenphase")
            count += 1
    for a in range(q):
        for v in ((1,0),(0,1)):
            w = act(v,a*t//q,n)
            require(((w[0]-v[0])%n,(w[1]-v[1])%n) in H,"long-return support")
    return count


if __name__=="__main__":
    folds = sum(midpoint(*row) for row in [(3,3,4),(7,7,3),(9,3,12)])
    phases = probes(9,3)+probes(49,7)
    marks = sum(coarse(*row) for row in [(9,3,12,4),(27,3,36,4),
                                         (49,7,21,3),(343,7,147,3)])
    print("PASS exact midpoint folds=%d, two-sided probes=%d, coarse marks=%d"
          % (folds,phases,marks))
