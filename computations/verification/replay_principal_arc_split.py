#!/usr/bin/env python3
"""Exact tests of principal Dirichlet integer lift gluing across a bare edge."""
from random import Random
import json

def need(ok, explanation):
    if not ok:
        raise ArithmeticError(explanation)

def rec(n):
    u = [0, 1]
    while len(u) <= n:
        u.append(6 * u[-1] - u[-2])
    return u

def get(a, b, r):
    # r contains endpoint placeholders; d[j+1]-6d[j]+d[j-1]=r[j].
    l = len(r) - 1
    if l == 1:
        return [a, b]
    u = rec(l)
    num = u[l - 1] * a + b - sum(u[l - j] * r[j] for j in range(1, l))
    if num % u[l]:
        return None
    d = [a, num // u[l]]
    for j in range(1, l):
        d.append(6 * d[j] - d[j - 1] + r[j])
    need(d[-1] == b, "endpoint interpolation")
    return d

def force(d):
    return [0] + [d[j-1]-6*d[j]+d[j+1] for j in range(1,len(d)-1)] + [0]

def even_guard(n,b,H):
    # Prove (N+18k)*4 / 5^H<1, with lambda>5.
    return 4*(n+b)<5**H

def cases():
    rng = Random(496157)
    total = {'unstructured':0, 'compact':0, 'left_only':0,
             'right_only':0, 'full_principal':0, 'alias_controls':0}
    for n in (3,5,9,13,31,101,149,1009,65537):
        R = min(90,(n-1)//2)
        H = 1
        while not even_guard(n,R,H):
            H += 1
        l = 4*H+16
        j = l//2
        # A long bare segment containing reset edge j -> j+1.
        blank=range(j-H-2,j+H+4)
        for rep in range(750):
            case = rep%5
            if case == 0:
                a = rng.randrange(1-n,n); b = rng.randrange(1-n,n)
                r = [rng.randint(-R,R) if 0 < i < l and i not in blank and rng.random()<0.3 else 0 for i in range(l+1)]
                total['unstructured']+=1
            else:
                d = [rng.randint(-(R//9),R//9) if i not in range(j-H-3,j+H+5) else 0 for i in range(l+1)]
                a,b=d[0],d[l]
                r=force(d)
                total['compact']+=1
                if case==2:
                    a+=1
                    total['left_only']+=1
                if case==3:
                    b+=1
                    total['right_only']+=1
                if case==4:
                    # Insert an N-deck mismatch at the boundary, reduced force itself unchanged.
                    # Comparison is run again below with a different deck representative.
                    rr=list(r)
                    if n>=5 and a+1<n:
                        rr[1]+=n
                        test=get(a,b,rr)
                        if test is not None:
                            need(test[-1]==b, 'alias representative endpoint')
                        total['alias_controls']+=1
            need(all(r[i]==0 for i in blank),'bare window')
            z=get(a,b,r)
            gl=get(a,0,r[:j+1])
            gr=get(0,b,r[j+1:])
            need((z is not None)==(gl is not None and gr is not None),'exact principal gluing equivalence')
            if z is not None:
                total['full_principal']+=1
                need(z[j-1:j+3]==[0]*4,'integer zero reset plus adjacent neighbors')
                need(z==gl+gr,'literal split of exact solution')
    return total

if __name__ == '__main__':
    print(json.dumps({'scope':'exact Dirichlet integer lift and blank reset arithmetic; no analytic estimate or physical phase conflation',**cases()},indent=2))
