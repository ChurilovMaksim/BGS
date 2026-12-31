"""Finite arithmetic controls; no simulated fixture proves native asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations, permutations, product
from fractions import Fraction
from math import gcd, sin, factorial
from random import Random
import json

P = 2147483647
B = [[(0,0,0),(1,0,0),(0,1,0),(0,0,1)],[(0,0,0),(2,1,-1),(-1,2,2)]]
VEC = [[1,1,1,2],[1,2,2]]
G = [3,-2]
D = 3

def rank(a):
    a=[[x%P for x in z] for z in a]; r=0
    for j in range(len(a[0]) if a else 0):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None: continue
        a[i],a[r]=a[r],a[i]; inv=pow(a[r][j],-1,P)
        for i in range(r+1,len(a)):
            h=a[i][j]*inv%P; a[i]=[(a[i][k]-h*a[r][k])%P for k in range(len(a[i]))]
        r+=1
        if r==len(a): break
    return r

def prod(a,b): return [[sum(x*y for x,y in zip(row,col))%P for col in zip(*b)] for row in a]
def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def qedges(bs): return [(j,a,b,sub(v,w)) for j,block in enumerate(bs) for a,v in enumerate(block) for b,w in enumerate(block) if a!=b]

def controls():
    rng=Random(902311); e=qedges(B); assert len({q for *_,q in e})==len(e)
    qset=[q for *_,q in e]; assert rank(qset)==D
    # Rational Householder dense orthogonals. Odd squared norm prohibits any
    # vanishing principal minor, including after arbitrary permutations.
    raw=[[0]*D for _ in range(14)]; nested=0; differentiated=0
    for j,(block,body) in enumerate(zip(B,VEC)):
        h=sum(v*v for v in body); n=len(body)
        for m in range(1,n+1):
            for I in combinations(range(n),m):
                assert h-2*sum(body[i]**2 for i in I)!=0; nested+=1
        mat=[[((i==l)-2*x*y*pow(h,-1,P))%P for l,y in enumerate(body)] for i,x in enumerate(body)]
        a=[pow(2,v[0],P)*pow(5,v[1],P)*pow(11,v[2],P)%P for v in block]
        u=[[x*a[i]%P for x in row] for i,row in enumerate(mat)]
        inv=[[x*pow(a[l],-1,P)%P for l,x in enumerate(row)] for row in mat]; assert prod(u,inv)==eye(n)
        f=t=eye(n)
        for m in range(1,14):
            f=prod(u,f); t=prod(inv,t); pf=sum(f[i][i] for i in range(n))%P; pt=sum(t[i][i] for i in range(n))%P
            for d in range(D):
                hf=sum(block[i][d]*f[i][i] for i in range(n)); ht=sum(block[i][d]*t[i][i] for i in range(n)); raw[m][d]=(raw[m][d]+m*G[j]*(hf*pt-pf*ht))%P; differentiated+=1
    calendars=0
    for r in range(1,4):
        for S in combinations(range(1,14),r):
            assert rank([raw[i] for i in S])==r; calendars+=1
    assert rank([raw[0],raw[1]])==1
    filtered=0; saturated=0
    for nrows in range(1,6):
        for _ in range(37):
            dates=sorted(rng.sample(range(1,14),rng.randrange(nrows,10))); C=[[rng.randrange(-5,6) for _ in dates] for _ in range(nrows)]
            if _%7==0 and nrows>1: C[-1]=[2*x for x in C[0]]
            assert rank(prod(C,[raw[m] for m in dates]))==min(D,rank(C)); filtered+=1; saturated+=int(rank(C)>D)
    # Compact exhaustive affine-flag search on point configurations, including
    # nonvertex/interior points, plus a nonsimplicial 4D hypercube.
    p2=list(product(range(3),repeat=2)); directions=[w for w in product(range(-6,7),repeat=2) if w!=(0,0) and gcd(*w)==1]
    affine=0
    for l in range(3,10):
        for ids in combinations(range(9),l):
            s=[p2[i] for i in ids]; ar=lambda a:rank([sub(q,a[0]) for q in a[1:]])
            if ar(s)<2:continue
            assert any(len({dot(w,q) for q in s})==l and ar(sorted(s,key=lambda q:dot(w,q),reverse=True)[:3])==2 for w in directions); affine+=1
    for d in range(2,7):
        cube=list(product((0,1),repeat=d)); w=[2**(d+1)+2**a for a in range(d)]; s=sorted(cube,key=lambda q:dot(w,q),reverse=True); assert len({dot(w,q) for q in cube})==len(cube); assert rank([sub(q,s[0]) for q in s[1:d+1]])==d
    # Reject temptation to use an arbitrary untied toric ray: some top prefixes
    # are dependent; at least one exposed flag gives the required full rank.
    pos=neg=0
    for w in product(range(-6,7),repeat=3):
        a=sorted(qset,key=lambda v:dot(w,v),reverse=True)
        if len({dot(w,q) for q in a})!=len(a):continue
        rr=rank(a[:D]); pos+=int(rr==D); neg+=int(rr<D)
    assert pos and neg
    # Enumerate both Cauchy--Binet selections and all reorderings with signed filters.
    dominant=0
    for _ in range(24):
        r=3; h=sorted(rng.sample(range(1,12),6),reverse=True); C=[[rng.randrange(-2,3) for _ in h] for i in range(r)]; u=sorted(rng.sample(range(-4,35),7),reverse=True)
        if rank(C)!=r or u[2]<=0:continue
        bases=[x for x in combinations(range(len(h)),r) if rank([[row[j] for j in x] for row in C])==r]; top=bases[0]; greedy=[h[j] for j in top]
        assert all(all(a>=h[b] for a,b in zip(greedy,x)) for x in bases)
        expected=sum(a*b for a,b in zip(greedy,u)); winners=0
        for x,S in product(bases,combinations(u,r)):
            for slopes in permutations(S):
                val=sum(h[j]*v for j,v in zip(x,slopes)); assert val<=expected; winners+=int(val==expected); dominant+=1
        assert winners==1
    return dict(model_principal_minors=nested,model_clock_derivatives=differentiated,exact_modular_calendar_ranks=calendars,signed_filtered_ranks=filtered,saturated_rank_controls=saturated,exhaustive_affine_configurations=affine,cube_dimensions=5,admissible_flag_rays=pos,adverse_untied_rays=neg,dominance_terms=dominant)

def arch():
    # Exact character algebra on a reduced torus: projective phases, distinct
    # edges and their reversed orientations, signed gains, a nontrivial velocity matrix.
    m=sum(len(s)-1 for s in B); z=(0,)*m; e=[]; offs=0
    for j,block in enumerate(B):
        for a,b in combinations(range(len(block)),2):
            nu=[0]*m
            if a<len(block)-1:nu[offs+a]+=1
            if b<len(block)-1:nu[offs+b]-=1
            e.append((j,tuple(nu),sub(block[a],block[b])))
        offs+=len(block)-1
    def add(a,b):return tuple(x+y for x,y in zip(a,b))
    def mul(a,b):
        c={}
        for u,i in a.items():
            for v,j in b.items():
                w=add(u,v);c[w]=c.get(w,0)+i*j
        return {k:v for k,v in c.items() if v}
    def row(coeff,d):
        a={}
        for h,c in enumerate(coeff,1):
            if not c:continue
            for j,nu,q in e:
                for sign in (-1,1):
                    v=tuple(sign*h*x for x in nu);a[v]=a.get(v,0)+sign*h*c*G[j]*q[d]
        return {k:v for k,v in a.items() if v}
    x=[row((1,),d) for d in range(D)]; gram=[[2*sum(G[j]**2*q[a]*q[b] for j,nu,q in e) for b in range(D)] for a in range(D)]; assert rank(gram)==D
    for a,b in product(range(D),repeat=2):assert -mul(x[a],x[b]).get(z,0)==gram[a][b]
    nterms=0
    for C in [((1,0,0),(0,1,0),(0,0,1)),((2,0,-1),(-2,3,1),(0,-1,2)),((0,0,-1,2),(0,2,0,1),(3,-1,1,-1))]:
        rows=[[row(c,d) for d in range(D)] for c in C]; ct=0; positive=negative=False
        for s in permutations(range(D)):
            first=mul(rows[0][s[0]],rows[1][s[1]]); last=rows[2][s[2]]; sign=(-1)**sum(s[i]>s[j] for i in range(D) for j in range(i+1,D));ct+=sign*sum(v*last.get(tuple(-k for k in key),0) for key,v in first.items()); nterms+=len(first)*len(last)
        assert ct==0
        for t in range(1,100):
            y=[sin(t*(a+1)*1.12231+0.371*t*t) for a in range(m)]; A=[[-2*sum(c*h*G[j]*sin(h*dot(nu,y))*q[d] for h,c in enumerate(coeff,1) for j,nu,q in e) for d in range(D)] for coeff in C]; det=sum((-1)**sum(s[i]>s[j] for i in range(3) for j in range(i+1,3))*A[0][s[0]]*A[1][s[1]]*A[2][s[2]] for s in permutations(range(3)));positive|=det>1e-6;negative|=det< -1e-6
        assert positive and negative
    checks=0
    for eps in (.07,.035,.0175):
        y=[eps*t for t in (.27,.34,-.67,.43,-.21)]; v=[sum(G[j]*dot(nu,y)*q[d] for j,nu,q in e) for d in range(D)]; assert sum(x*x for x in v)>eps**2
        for h,d,k in product((1,2,5),range(D),(1,2)):
            exact=sum(G[j]*sin(h*dot(nu,y))*q[d] for j,nu,q in e); approx=sum(G[j]*sum((-1)**(l-1)*(h*dot(nu,y))**(2*l-1)/factorial(2*l-1) for l in range(1,k+1))*q[d] for j,nu,q in e);err=sum(abs(G[j]*q[d])*(h*abs(dot(nu,y)))**(2*k+1)/factorial(2*k+1) for j,nu,q in e); assert abs(exact-approx)<=err+5e-14;checks+=1
    # Counterexample controls: an absent block can reduce the spanned dimension;
    # rank zero determinants prove no sign change, and the cubic Taylor order is real.
    assert rank([sub(u,v) for u,v in combinations(B[1],2)])==2
    assert abs(sin(.01)-.01)/.01**3>Fraction(1,7)
    return dict(exact_gradient_gram_entries=D*D,periodic_determinant_constant_term_summands=nterms,opposite_sign_filter_banks=3,taylor_remainder_checks=checks)

def main():
    out=dict(controls(),**arch());print(json.dumps(out,sort_keys=True));return out
if __name__=='__main__':main()
