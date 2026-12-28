#!/usr/bin/env python3
"""Independent exact cyclic-tiling and noninvariant test/Palm controls for ba7cfeb1."""
import os,sys
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('REFUSED: optimized interpreter')
from fractions import Fraction as Q
import itertools,json

def ck(p,s):
    if not p: raise ArithmeticError(s)

def main():
    ct=0
    for L in range(1,7):
        for m in range(10*L,15*L+1):
            # One distinguished date 0 and the maximal number of complete equal blocks;
            # the terminal remainder extends the last block.
            full=(m-1)//L
            blocks=[set(range(1+j*L,1+(j+1)*L)) for j in range(full)]
            blocks[-1]|=set(range(1+full*L,m))
            for u in range(10*L,m+1):
                for i in range(m):
                    a={(i+j)%m for j in range(u)};v=sum(len(b) for b in blocks if b<=a)
                    ck(v>=u-4*L-1 and v*2>=u,"wraparound partial blocks and missing date")
                    ct+=1
    # Finite disjoint prime and imprimitive cycles, with a noninvariant displacement-based test.
    # All coefficients and selector are constant on each cycle, but T is not.
    n=12; cycles=[[0,1,2],[3,4,5,6],[7,8],[9,10,11]]
    m=12
    loc={x:(c,i) for c in cycles for i,x in enumerate(c)}
    def f(x,j):
        c,i=loc[x];return c[(i+j)%len(c)]
    col=[0,1,0,1,0,2,1,0,2,2,1,0];A=[Q(-2,3),Q(1,6),Q(3,5),Q(-1,4)]
    amp={x:a for c,a in zip(cycles,A) for x in c}
    def witness(x,y):return col[x]==col[y]
    def t(x,y):return int((x-y)%4==0)
    pairs=[(x,y) for x in range(n) for y in range(n)]
    v=sum(amp[x]*amp[y]*t(x,y) for x,y in pairs)
    rhs=Q(0);wrong=Q(0);same=0
    for x,y in pairs:
        vs=[(f(x,j),f(y,k)) for j,k in itertools.product(range(m),repeat=2)]
        hits=sum(witness(z,w) for z,w in vs);ck(hits>0,"all complete pairs have witnesses")
        if witness(x,y):
            r=Q(m*m,hits);avg=Q(sum(t(z,w) for z,w in vs),m*m)
            rhs+=amp[x]*amp[y]*r*avg
            wrong+=amp[x]*amp[y]*r*t(x,y)
            same+=1
    ck(v==rhs and v!=wrong,"averaged rerooting test is necessary, including proper repeats")
    print(json.dumps({"source_sha256":"ba7cfeb18d12a48e6c11a4a5fe90deb57626b8c21c7d5041b25bccdb431fc7f6","tiling_wraps":ct,"palm_pairs":len(pairs),"witness_pairs":same,"true_weighted_palm":str(v),"wrong_noninvariant_test":str(wrong),"status":"PASS"},sort_keys=True))
if __name__=="__main__":main()
