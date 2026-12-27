"""Exact independent audit: digit arithmetic, Weyl dimensions, direct cyclic words.
The last enumeration does not use predecessor-conjugacy formulas or original verifier.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from itertools import combinations, product
from collections import defaultdict
from fractions import Fraction as F
from math import prod,comb

def digits(x,M,k):
    out=[]
    for _ in range(k):out.append(x%M);x//=M
    return out
cases=0
for M,k in product(range(2,11),range(1,5)):
    N=M**k; d=(N-1)//(M-1)
    for x in range(N):
        X=digits(x,M,k);Y=digits(N-1-x,M,k)
        assert Y==[M-1-v for v in X]
        if M%2==0: assert all(a!=b for a,b in zip(X,Y))
        if M>=3:assert all(a!=b for a,b in zip(X,digits((x+d)%N,M,k)))
        cases+=1
for k in range(1,9):
    N=2**k
    for l in range(N):assert sum(2*(l-j)%N==0 for j in range(N))==2
print('FUP exact digit/complement/repunit tests',cases,'and 510 binary Gram rows')
# Verify boundary-line geometry with exact rational test points, including skew lines.
def cell(x,M):return int((x%1)*M)
skew=0
for M in range(2,12):
 for x in (F(i,257) for i in range(1,257)):
    y=((1-M)*x)%1
    for k in range(1,6):
        assert cell(x,M)!=cell(y,M)
        x=x*M%1;y=y*M%1;skew+=1
print('FUP exact skew-line digit tests',skew)
# Clock Weyl dimensions independent product formula and residue alternant tests.
def dim(w):
    return prod(F(w[i]-w[j]+j-i,j-i) for i in range(len(w)) for j in range(i+1,len(w)))
for n in range(3,101):
    a=n*(n-1)//2;b=n*(n+1)//2
    ds=dim([2]+[0]*(n-2)+[-2]);dc=dim([2]+[0]*(n-3)+[-1,-1])
    da=dim([1,1]+[0]*(n-4)+[-1,-1]) if n>=4 else 0
    assert ds==F(n*n*(n-1)*(n+3),4)
    assert da==F(n*n*(n+1)*(n-3),4)
    assert dc==F((n*n-1)*(n*n-4),4)
    assert 1+(n*n-1)+ds==b*b and 1+(n*n-1)+da==a*a
    assert (n*n-1)+dc==a*b
    assert 2+4*(n*n-1)+ds+da+2*dc==n**4
    assert F(1,n*n-1)>1/dc
print('TRACE014 exact Weyl dimension and spectrum max checks for N=3..100')
# Four-cut kernel via direct cyclic labels, not predecessor-conjugacy.
def canon(w):
    # For forced rank=2, m>4 means m-2 distinct letters; a unique singleton
    # exists and roots canonically. Use min singleton even at m=5 (3-cycle).
    singleton=next((v for v in sorted(set(w)) if w.count(v)==1),None)
    if singleton is None:return min(w[i:]+w[:i] for i in range(len(w)))
    i=w.index(singleton);return w[i:]+w[:i]
def headsout(w,H):
    a,b,c,d=H
    A=w[a:b];B=w[b:c];C=w[c:d];D=w[d:]+w[:a]
    return canon(A+D+C+B)
def audit_classes(m,classes):
    w=list(range(m))
    for cl in classes:
        for i in cl:w[i]=cl[0]
    w=tuple(w)
    outs=defaultdict(list)
    for H in combinations(range(m),4):
        if len({w[i] for i in H})==4:outs[headsout(w,H)].append(H)
    pairs=0
    for group in outs.values():
        for h,hp in combinations(group,2):
            support=set(sum((list(cl) for cl in classes),[]))
            matches=[]
            for a in range(m):
                pos=lambda j:(a+j)%m
                if support!={pos(0),pos(1),pos(2),pos(3)}:continue
                if not (w[pos(0)]==w[pos(2)]!=w[pos(1)]==w[pos(3)]):continue
                for z in range(m):
                    if z in support or z==pos(4):continue
                    h1={pos(0),pos(1),pos(4),z}
                    h2={pos(0),pos(3),pos(4),z}
                    if {frozenset(h1),frozenset(h2)}=={frozenset(h),frozenset(hp)}:matches.append((a,z))
            assert matches,(m,classes,h,hp)
            pairs+=1
    return pairs
pair_config=pair_matches=trip_config=trip_matches=0
for m in range(5,13):
    for a,b,c,d in combinations(range(m),4):
        for classes in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
            pair_matches+=audit_classes(m,classes);pair_config+=1
for m in range(5,11):
    for a,b,c in combinations(range(m),3):
        # both orientations have identical forced word; double the check
        trip_matches+=2*audit_classes(m,((a,b,c),));trip_config+=2
assert (pair_config,pair_matches,trip_config,trip_matches)==(3858,280,650,0)
print('FORMAL002 direct-word independent configurations',pair_config,'unordered matches',pair_matches,'oriented triples',trip_config,'matches',trip_matches)
# m=4 excludes all because forced classes have fewer than four values.
assert audit_classes(4,((0,2),(1,3)))==0
assert audit_classes(4,((0,1,2),))==0
# Triangle-free product type, explicit no conjugacy.
for m in range(9,25):
 def perm(start):
    a,b,c,d=((start+i)%m for i in range(4));P=list(range(m))
    P[a]=c;P[c]=a;P[b]=d;P[d]=b;return P
 def sizes(P):
    todo=set(range(m));ans=[]
    while todo:
        i=min(todo);j=i;l=0
        while j in todo:todo.remove(j);j=P[j];l+=1
        if l>1:ans.append(l)
    return sorted(ans)
 for t in range(1,m):
    cyc=sizes([perm(0)[perm(t)[i]] for i in range(m)])
    dist=min(t,m-t)
    assert cyc==({1:[3],2:[3,3],3:[2,2,3]}.get(dist,[2,2,2,2]))
print('TRACE016 local-flip permutation type checks PASS')
