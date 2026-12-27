#!/usr/bin/env python3
"""Independent finite controls for open-mask words and exact hard-edge shifts.
None of these finite arithmetic exercises simulates a large native quantum tower."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from fractions import Fraction as F
import json


def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def transpose(a): return list(map(list,zip(*a)))
def mm(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def tr(a): return sum(a[i][i] for i in range(len(a)))
def diag(v): return [[x if i==j else 0 for j in range(len(v))] for i,x in enumerate(v)]
def subst(a,x):
    return [[v-(x if i==j else 0) for j,v in enumerate(row)] for i,row in enumerate(a)]
def sturm(n,x):
    # Negative pivots of J-I Gram minus xI by LDL^T with scalar rational pivots.
    q=F(0);neg=0
    for i in range(n):
        diag=(1 if i+1==n else 2)-x
        q=diag if i==0 else diag-1/q
        if q==0:raise ValueError("an exact leading pivot vanishes")
        neg+=q<0
    return neg
def det(a):
    a=[[F(x) for x in row] for row in a];d=F(1)
    for k in range(len(a)):
        z=next((i for i in range(k,len(a)) if a[i][k]),None)
        if z is None:return F(0)
        if z!=k:a[k],a[z]=a[z],a[k];d=-d
        q=a[k][k];d*=q
        for i in range(k+1,len(a)):
            t=a[i][k]/q
            for j in range(k+1,len(a)): a[i][j]-=t*a[k][j]
    return d

def run_tests():
    masks=words=0
    # Compare literal finite masked permutation matrices with a fresh
    # stationary run reconstruction and independent walk-height count.
    for n in range(2,8):
        U=[[int(i==(j+1)%n) for j in range(n)] for i in range(n)]
        for bit in product((0,1), repeat=n):
            if all(bit):continue  # a one-sided infinite run, excluded by hypothesis
            masks+=1
            P=diag(bit);D=mm(P,mm(U,P));S=(transpose(D),D)
            blocks=[]
            for j in range(n):
                if bit[j] and not bit[(j-1)%n]:
                    l=1
                    while bit[(j+l)%n]:l+=1
                    blocks.append(l)
            p=[sum(all(bit[(j+s)%n] for s in range(t+1)) for j in range(n)) for t in range(n+3)]
            for l in range(1,n+1):
                assert blocks.count(l)==p[l-1]-2*p[l]+p[l+1]
            for t in range(n+2):
                assert p[t]==sum(max(l-t,0) for l in blocks)
            frontier=[(eye(n),0,0,0)]
            for k in range(1,6):
                nx=[]
                for A,h,lo,hi in frontier:
                    for side,step in enumerate((-1,1)):
                        hn=h+step;ln=min(lo,hn);un=max(hi,hn)
                        B=mm(S[side],A)
                        expected=sum(max(l-(un-ln),0) for l in blocks) if hn==0 else 0
                        assert tr(B)==expected
                        nx.append((B,hn,ln,un));words+=1
                frontier=nx
    # Recover the exact characteristic polynomial under the Laurent
    # substitution lambda=2-t-t^-1 without numerics. For l=0 the result
    # is 1, for l=1 t+t^-1−1. Recurrence is multiplication by (t+t^-1)
    # followed by subtraction of the l-2 expression.
    p0={0:1};p1={-1:1,0:-1,1:1};chars=0
    for l in range(1,121):
        assert p1=={j:(-1 if (j+l)%2 else 1) for j in range(-l,l+1)}
        # Multiplication by t^l(1+t) recovers t^(2l+1)+1 exactly.
        cm={}
        for j,c in p1.items():
            for e in [l+j,l+j+1]:cm[e]=cm.get(e,0)+c
        assert {k:v for k,v in cm.items() if v}=={0:1,2*l+1:1}
        nn={}
        for j,c in p1.items():
            for e in [j-1,j+1]:nn[e]=nn.get(e,0)+c
        for j,c in p0.items():nn[j]=nn.get(j,0)-c
        p0,p1=p1,{k:v for k,v in nn.items() if v};chars+=1
    # Independent dense Gaussian elimination at distinct rational values
    # against the tridiagonal determinant. No floating point eigensolver.
    dets=0
    for l in range(1,19):
        J=[[int(i==j+1) for j in range(l)] for i in range(l)]
        K=subst(J,1);H=mm(transpose(K),K)
        for x in [F(0),F(1),F(2),F(3),F(1,7),F(11,13)]:
            p0,p1=1,1-x
            for _ in range(2,l+1):p0,p1=p1,(2-x)*p1-p0
            assert det(subst(H,x))==p1
            dets+=1
    # Unit-radius edge is not generically just one singular value per block.
    assert sturm(32,F(1,25))==2
    # Negative control: positive exponential run tails do not imply a
    # pointwise positive w_l lower bound for all l.
    def delta(j):
        # w_{2l}=2^{-l}, w_odd=0, summed from ceil(j/2).
        return F(2,2**((j+1)//2))
    assert all(delta(j)==delta(j+1) for j in range(1,32,2))
    assert all(delta(j)-delta(j+1)>0 for j in range(2,32,2))
    print(json.dumps({"status":"pass","arithmetic":"exact integer/Fraction","proper_binary_masks":masks,"literal_matrix_word_traces":words,"laurent_hard_edge_characteristic_polynomials":chars,"dense_rational_characteristic_checks":dets,"negative_control_two_small_singulars_J32_at_one_fifth":True,"negative_control_sparse_run_lengths":True,"native_tower_simulated":False},sort_keys=True))
if __name__=="__main__":run_tests()
