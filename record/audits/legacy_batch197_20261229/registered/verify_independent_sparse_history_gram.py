"""Independent exact two-shore Gram check by literal shift/modulation on indices."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')

from itertools import permutations, product
from math import gcd
import json

def insist(b):
    if not b: raise ArithmeticError('independent exact sparse-date Gram mismatch')

def check_pair(N,r,pi,si,marks):
    s=2*r;ins=[0]*s
    for i,j in enumerate(si):ins[j]=i
    invpi=[0]*s
    for i,j in enumerate(pi): invpi[j]=i
    perm=[invpi[j] for j in si];cycles=[];visited=set()
    for i in range(s):
        if i in visited:continue
        cyc=[];j=i
        while j not in visited:visited.add(j);cyc.append(j);j=perm[j]
        cycles.append(cyc)
    ee=[sum(v<r for v in cyc)-sum(pi[v]<r for v in cyc) for cyc in cycles];d=0
    for e in ee:d=gcd(d,e)
    gnum=N**len(cycles)
    # group phase sums exactly in Z[x]/Phi_N, for N = 3 or 9.
    prime=3;gap=N//prime; degree=2*gap
    for a,b in marks:
        hist=[0]*N
        for x in product(range(N),repeat=s):
            yy=[x[ins[j]] for j in range(s)];xx=list(x)
            exponent=b*(sum(x[:r])-sum(yy[:r]))
            for i in range(r):xx[i]=(xx[i]+a)%N;yy[i]=(yy[i]+a)%N
            if all(xx[i]==yy[pi[i]] for i in range(s)):hist[exponent%N]+=1
        for j in reversed(range(degree,N)):
            h=hist[j];hist[j]=0;hist[j-gap]-=h;hist[j-2*gap]-=h
        expected=gnum if a*d%N==0 and b*d%N==0 else 0
        insist(hist==[expected]+[0]*(N-1))
    return d

def main():
    ncases=ntor=0
    for r in (1,2):
        n=3;perms=list(permutations(range(2*r)));marks=list(product(range(n),repeat=2))
        for pi in perms:
            for si in perms:
                d=check_pair(n,r,pi,si,marks);ncases+=len(marks)
    r=3;n=3;pi=(3,4,5,0,1,2);si=(4,5,3,1,2,0)
    for n,marks in [(3,list(product(range(3),repeat=2))),(9,[(3,6),(1,3),(3,1)])]:
        insist(check_pair(n,r,pi,si,marks)==3);ntor+=len(marks)
    print(json.dumps({'status':'PASS','exact_odd_shift_modulation_Gram_matrix_elements':ncases,'exact_nonprimitive_order_three_exponent_elements':ntor,'method':'direct vector-index shifts and exact cyclotomic reductions; no native gap or asymptotic simulation'},sort_keys=True))
if __name__=='__main__':main()
