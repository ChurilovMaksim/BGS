"""Finite exact tests of cover algebra and cyclic relabeling, not asymptotics."""
from fractions import Fraction as Q
from itertools import product
from random import Random

def need(ok):
    if not ok:
        raise ArithmeticError("cover identity failure")

def phase(N,j,k):
    return Q(-3*j*j+2*j*k-3*k*k+3*N*N,8*N)

gauss = 0
for N in (3,5,7,9,13,41,81):
    for j,k in product(range(N), repeat=2):
        t = j-3*k
        target = (-3*N+3*N*t*t)%8
        counts = [0]*8
        for r in range(4):
            counts[(-3*N*r*r+2*t*r)%8] += 1
        counts[target] -= 2
        need(all(counts[a]==counts[a+4] for a in range(4)))
        for s in range(4):
            need((phase(N,j+3*s*N,k+s*N)-phase(N,j,k)).denominator==1)
        need((phase(N,j+4*N,k)-phase(N,j,k)).denominator==1)
        need((phase(N,j,k+4*N)-phase(N,j,k)).denominator==1)
        gauss += 1

def trace_phase(N, word, r):
    tail = word[1:] + [word[0] + r*N]
    return sum(phase(N,j,k) for k,j in zip(word, tail))

R=Random(880)
rot=0
for m in range(3,15):
    for N in (3,7,41):
        for r in range(4):
            for _ in range(12):
                w=[R.randrange(4*N) for _ in range(m)]
                for a in range(m):
                    upd=w[a:]+[(q+(3**t*r%4)*N)%(4*N) for t,q in enumerate(w[:a])]
                    need((trace_phase(N,w,r)-trace_phase(N,upd,(3**a*r)%4)).denominator==1)
                    rot+=1
print(f'exact cover Gauss, wrap and covariance checks: {gauss} pairs')
print(f'exact twisted-path cut-rotation checks: {rot}')
