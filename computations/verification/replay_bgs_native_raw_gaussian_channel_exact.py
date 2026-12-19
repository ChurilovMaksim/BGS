"""Finite exact exponent orientation and hard/soft pointwise loss controls."""
from itertools import product
from fractions import Fraction as F

def need(ok):
    if not ok:
        raise ArithmeticError("raw cutoff replay")
freq=0
for k,b,a in product(range(-7,8),repeat=3):
    mode=4*k+a-3*b
    # Finite branch sum is over fourth roots e((a−3b)r/4).
    rr=[0]*4
    for r in range(4):
        rr[((a-3*b)*r)%4]+=1
    zero=(rr[0]==rr[2] and rr[1]==rr[3])
    need(zero==((a-3*b)%4!=0))
    if mode==0:
        need(a==3*b-4*k)
        need(F(b-3*a,4)==3*k-2*b)
    freq+=1
# Exact scalar soft-vs-hard inequality for both possible projections.
num=0
for N in range(3,60):
    for j in range(N+1):
        d=F(j,N)
        need((1-d)**2<=1-d*d)
        if j<N:
            eta=1-d*d
            need(d*d<= (1-d*d)/eta)
        num+=1
print(f'exact branch-frequency and soft aperture controls: {freq}, {num}')
