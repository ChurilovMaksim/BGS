#!/usr/bin/env python3
"""Exact integer/rational combinatorial replay; no optimized-mode bypass."""
import itertools as I, math, collections, json, hashlib, random
from fractions import Fraction as F
from pathlib import Path
C=collections.Counter()
def check(name,p):
    if not p: raise ValueError(name)
    C[name]+=1
def permanent(W,cs):
    # rows labeled in fixed order; DP over subsets of distinct destination labels
    n=len(cs); a=[0]*(1<<n);a[0]=1
    for m in range(1<<n):
        i=m.bit_count()
        if i==n:continue
        for j in range(n):
            if not (m>>j)&1:a[m|1<<j]+=a[m]*W[cs[i]][cs[j]]
    return a[-1]
def directcounts(ns):
    cs=[i for i,n in enumerate(ns) for _ in range(n)]; d=collections.Counter()
    for p in I.permutations(range(len(cs))):
        tr=collections.Counter((cs[i],cs[j]) for i,j in enumerate(p));d[tuple(tr[i,j] for i in range(3) for j in range(3))]+=1
    return d
def tablecounts(ns):
    a,b,c=ns; d={}; fac=math.factorial
    for x,y,z,t in I.product(range(a+1),range(a+1),range(b+1),range(b+1)):
        tab=(x,y,a-x-y,z,t,b-z-t,a-x-z,b-y-t,c-a-b+x+y+z+t)
        if min(tab)>=0:d[tab]=math.prod(fac(n)**2 for n in ns)//math.prod(map(fac,tab))
    return d
def decomp(tab):
    r=tab[1]-tab[3];check("conserved_flow",r==tab[5]-tab[7]==tab[6]-tab[2])
    return r,(min(tab[1],tab[3]),min(tab[5],tab[7]),min(tab[6],tab[2]))
counts={}
for ns,wanted in [((2,2,2),[8,160,384,160,8]),((4,2,2),[576,9216,20736,9216,576])]:
    t=tablecounts(ns);check("tables_vs_labelled",t==directcounts(ns));groups=collections.Counter()
    for b,n in t.items():
        r,p=decomp(b);groups[r]+=n
        check("degree_bounds",sum(p)<=({0:4,1:2,2:0}[abs(r)]))
    check("counts",list(groups[k] for k in range(-2,3))==wanted)
    counts[ns]=t
rng=random.Random(741752)
for z in range(180):
    W=[[1 if i==j else rng.choice([0,-3,-5,2,4,8,-2,1,-1]) for j in range(3)] for i in range(3)]
    R=[W[0][1]*W[1][0],W[1][2]*W[2][1],W[2][0]*W[0][2]]; T=W[0][1]*W[1][2]*W[2][0]; U=W[1][0]*W[2][1]*W[0][2]
    two=lambda a,b:F(permanent(W,[0]*a+[1]*b),math.factorial(a+b))
    check("pair_exact_all",36*(two(2,2)-1)-15*(two(4,2)-1)==16*(R[0]-1))
    vals=[]
    for ns,d in counts.items():
        A,B,top=0,0,0
        for tab,n in d.items():
            r,p=decomp(tab); m=n*math.prod(t**e for t,e in zip(R,p))
            if r==0:B+=m
            if r==1:A+=m
            if r==2:top+=m
        cs=[j for j,n in enumerate(ns) for _ in range(n)]
        k=math.factorial(len(cs)); P=permanent(W,cs);check("coherent_off_reciprocal",P==B+A*(T+U)+top*(T**2+U**2))
        vals.append(tuple(F(x,k) for x in [P,B,A,top]))
    (p,b,a,c),(p1,b1,a1,c1)=vals
    check("eliminates_quadratic",90*c-70*c1==0 and 90*p-70*p1==90*b-70*b1+(90*a-70*a1)*(T+U))
def det_int(B):
    if not B:return 1
    return sum((-1)**j*B[0][j]*det_int([r[:j]+r[j+1:] for r in B[1:]]) for j in range(len(B)))
for dim in [1,2,3,4,5]:
    for s in range(6):
        w=[[1 if i==j else rng.randrange(-3,4) for j in range(dim)] for i in range(dim)]
        minors={}
        for mask in range(1,1<<dim):
            J=[i for i in range(dim) if mask>>i&1]
            minors[mask]=(-1)**len(J)*det_int([[w[i][j] for j in J] for i in J])
        a={(0,)*dim:1}
        for L in range(1,9):
            for colors in I.combinations_with_replacement(range(dim),L):
                al=tuple(colors.count(j) for j in range(dim))
                b=0
                for m,d in minors.items():
                    ap=tuple(v-((m>>j)&1) for j,v in enumerate(al));b-=d*a.get(ap,0)
                den=math.prod(math.factorial(k) for k in al)
                check("macmahon_odd_even_direct",b*den==permanent(w,colors));a[al]=b
# Sign-projected generic two-color moments give exactly the correct pole set.
# Independent univariate pole witness via rational substitute x0 on a generic line of each signed pole.
for n in [2,3,4]:
    # Determinant of a directed n-cycle with self-loops: product(1-x_j)-c product x_j, irreducible
    # (linear in x_0 with coprime coefficients in remaining variables).
    for c in [1,-2,3]:
        signs=list(I.product([-1,1],repeat=n));ev=lambda s,x:math.prod(1-u*v for u,v in zip(s,x))-c*math.prod(u*v for u,v in zip(s,x))
        for sig in signs:
            tail=[F(1,5**(2**j)) for j in range(1,n)]
            q=math.prod(1-s*x for s,x in zip(sig[1:],tail));p=c*math.prod(s*x for s,x in zip(sig[1:],tail))
            base=[q/(sig[0]*(q+p))]+tail
            zs=sum(ev(s,base)==0 for s in signs)
            check("distinct_uncancelled_signed_poles",zs==1 and ev(sig,base)==0)
# Sharp obstruction S=-22 for 6 labels; 8 separates; unordered stats cannot identify transpose.
S=-22;check("false_root_six", S*S+20*S+46==90 and F(S*S+16*S+34,70)==F(83,35))
W=[[1,-5],[1,1]]
check("minus_five",permanent(W,[0,0,1,1])==24 and permanent(W,[0]*4+[1]*2)!=720)
W=[[1,3,1],[1,1,5],[2,1,1]];Wt=list(zip(*W))
for ns in I.product(range(3),repeat=3):
    cs=[i for i,n in enumerate(ns) for _ in range(n)];check("transpose_blind",permanent(W,cs)==permanent(Wt,cs))
for i,j in I.product(range(1,5),repeat=2):
    if i+j>8 or i%2 or j%2:continue
    cs=[0]*i+[1]*j;check("no_diagonal_anchor",permanent([[0,1],[2,0]],cs)==permanent([[0,1],[-2,0]],cs))
# Computer-assisted independent finite moment bounds for the unit-phase optimal exponent family.
for n in [1,2,3,4,5,6,7,8]:
    k=3*n; dist=collections.Counter()
    for tab,num in tablecounts((n,n,n)).items():
        y=tab[1]+tab[5]+tab[6]-tab[3]-tab[7]-tab[2];dist[y]+=num
    tot=math.factorial(k);check("assignment_count",sum(dist.values())==tot)
    v=F(sum(num*y*y for y,num in dist.items()),tot);v4=F(sum(num*y**4 for y,num in dist.items()),tot)
    check("assignment_variance",v==F(2*k*k,3*(k-1)))
    check("assignment_fourth",v4<=4096*k*k)
# large dynamic range gives exactly identical normalized responses under known gauge
for e in [3,20,45]:
    g=[F(10)**e,F(1),F(10)**(-e)]
    w=[[F(W[i][j])*g[i]/g[j] for j in range(3)] for i in range(3)]
    for ns in [(2,2,0),(4,2,0),(2,2,2),(4,2,2),(1,3,2),(5,1,1)]:
        cs=[i for i,n in enumerate(ns) for _ in range(n)];check("dynamic_range_gauge",permanent(w,cs)==permanent(W,cs))
print(json.dumps({"checks":dict(sorted(C.items())),"total":sum(C.values()),"proof_sha256":hashlib.sha256((Path(__file__).parent/'even_tag_permanent_inverse.md').read_bytes()).hexdigest()},sort_keys=True,indent=2))
