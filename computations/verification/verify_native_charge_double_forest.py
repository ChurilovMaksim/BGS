#!/usr/bin/env python3
"""Exact Gaussian/integer checks for charge/word Parseval, hidden singleton
summation, conditional two-network bounds, two distinct equality systems,
canonical negative load, and true bare cat group incidence. Synthetic signed
weights are explicitly not physical W6 coefficients or a proof of their FUP."""
import sys
if sys.flags.optimize or not __debug__:
    raise RuntimeError("Run ordinary Python without -O/-OO/PYTHONOPTIMIZE.")
from itertools import product, permutations, combinations
from functools import lru_cache
from collections import defaultdict, Counter
from math import factorial,prod,lcm
from fractions import Fraction as Q
import json
Z=(0,0);ONE=(1,0);root=[ONE,(0,1),(-1,0),(0,-1)]
def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,t):return (x[0]*t,x[1]*t)
def norm(x):return x[0]*x[0]+x[1]*x[1]
def ss(xs):
    a=Z
    for z in xs:a=plus(a,z)
    return a
def pp(xs):
    a=ONE
    for z in xs:a=mul(a,z)
    return a
def ck(x,msg):
    if not x:raise ArithmeticError(msg)
def patt(vals):
    ids={}
    return tuple(ids.setdefault(x,len(ids))for x in vals)
@lru_cache(None)
def parts(k):return sorted({patt(v)for v in product(range(k),repeat=k)})
@lru_cache(None)
def mu(p,q):
    # q coarser than p; count p-blocks per q-block.
    for a,b in combinations(range(len(p)),2):
        if p[a]==p[b] and q[a]!=q[b]:return 0
    return prod((-1)**(r-1)*factorial(r-1)for r in (len({p[j]for j in range(len(p))if q[j]==z})for z in set(q)))
def synthetic():
    parsevals=whole=collapsed=bounded=exact=twochars=allcells=cases=0
    for k in (2,3,4):
      for q in (1,2,4):
        cases+=1
        g=range(4);w=range(4);m=2;wr=lambda x:(x//2,x%2)
        def xword(i,x,w):
            w0,w1=wr(w)
            p0=1+(x+i)%3;p1=1+(x*x+2*i)%3
            return (p0 if w0 else 4-p0)*(p1 if w1 else 4-p1)
        def beta(i,x):return scale(root[(x*x+i*x+i)%4],1+(2*x+i)%3)
        vec=lambda i,x,b:scale(beta(i,x),xword(i,x,b))
        mb2=[];bvec=[]
        for i in range(k):
            bychi=[[ss(mul(root[(c*x)%4],vec(i,x,b))for x in g)for b in w]for c in g]
            M=max(sum(map(norm,row))for row in bychi);mb2.append(M)
            for qq in (1,2,4):
                V=[[ss(vec(i,x,b)for x in g if x%qq==a)for b in w]for a in range(qq)]
                h=4//qq
                for c in range(qq):
                    for b in w:
                        ck(ss(mul(root[(h*c*a)%4],V[a][b])for a in range(qq))==bychi[h*c][b],"charge Fourier pullback")
                        parsevals+=1
                e=sum(norm(z)for row in V for z in row)
                ck(qq*e==sum(norm(z)for c in range(qq)for z in bychi[h*c])and e<=M,"unweighted charge-index norm")
                if qq==q:bvec.append(V)
                if qq==4:
                    ck(e==sum(norm(beta(i,x))*sum(xword(i,x,b)**2 for b in w)for x in g),"positive root u-energy")
                parsevals+=1
            # A genuine nonuniform whole-cell partition of Z4: {0,2}, {1},{3}.
            cells=[(0,2),(1,),(3,)]
            acc=sum(norm(ss(vec(i,x,b)for x in cell))for cell in cells for b in w)
            ck(acc<=2*M,"adaptive whole cells from two quotient levels");whole+=1
        dim=q*4;allz=list(range(dim))
        # graph on the k shore labels, rooted tree with row and col degree 2
        edges=[(0,j)for j in range(1,k)]
        def graphlist(offset):
            out=[]
            for z0 in allz:
                for deltas in product(range(2),repeat=k-1):
                    zz=(z0,)+tuple((z0+offset+j+e)%dim for j,e in enumerate(deltas))
                    ph=root[(sum((j+1)*v for j,v in enumerate(zz))+offset)%4]
                    out.append((zz,ph))
            return out
        gmaps=[graphlist(t)for t in range(4)]
        @lru_cache(None)
        def tab(off):
            r=defaultdict(list)
            for z,ph in gmaps[off]:
                r[tuple(v//4 for v in z)].append((tuple(v%4 for v in z),ph))
            return r
        xs=list(product(g,repeat=k));original={};exactd=defaultdict(lambda:Z)
        for x in xs:
            ci=tuple(v%q for v in x)
            raw=ss(scale(ph,prod(xword(i,x[i],ww[i])for i in range(k)))for ww,ph in tab(0)[ci])
            v=mul(pp(beta(i,x[i])for i in range(k)),raw);original[x]=v
            pg=patt(tuple(min(t,(-t)%4)for t in x));pa=patt(tuple(t%2 for t in x))
            exactd[(pg,pa)]=plus(exactd[(pg,pa)],v)
        aggregated=ss(mul(ph,pp(bvec[i][z[i]//4][z[i]%4]for i in range(k)))for z,ph in gmaps[0])
        ck(aggregated==ss(original.values()),"unconditional true signed aggregate in synthetic test");collapsed+=1
        # Visible-root masks may depend on constrained roots and not hidden ones.
        rt=[[],[(0,1,'g')],[(0,1,'a')],[(0,1,'g'),(0,1,'a')]]
        if k>=3:rt.append([(0,1,'g'),(1,2,'a')])
        if k>=4:rt+= [[(0,1,'a'),(2,3,'g')],[(0,1,'g'),(1,2,'a'),(2,3,'g')]]
        for es in rt:
            T=sorted({v for a,b,t in es for v in (a,b)});L=2
            def ok(x):return all((min(x[a],(-x[a])%4)==min(x[b],(-x[b])%4)if t=='g'else x[a]%2==x[b]%2)for a,b,t in es)
            direct=Z
            for x in xs:
                if not ok(x):continue
                off=sum((i+1)*x[i]for i in T)%4
                ci=tuple(v%q for v in x)
                v=ss(scale(ph,prod(xword(i,x[i],ww[i])for i in range(k)))for ww,ph in tab(off)[ci])
                direct=plus(direct,mul(v,pp(beta(i,x[i])for i in range(k))))
            collapsed_v=Z
            for xt in product(g,repeat=len(T)):
                tx=dict(zip(T,xt));testx=[tx.get(i,0)for i in range(k)]
                if not ok(testx):continue
                off=sum((i+1)*tx[i]for i in T)%4
                for zz,ph in gmaps[off]:
                    if not all(zz[i]//4==tx[i]%q for i in T):continue
                    fac=[vec(i,tx[i],zz[i]%4)if i in T else bvec[i][zz[i]//4][zz[i]%4] for i in range(k)]
                    collapsed_v=plus(collapsed_v,mul(ph,pp(fac)));collapsed+=1
            ck(direct==collapsed_v and norm(direct)<=2**k*L**len(T)*prod(mb2),"two conditional forests with visible root tests")
            bounded+=1
        # Full simultaneous geometric/arithmetic equality-only transforms and inversion.
        P=parts(k);equality={}
        for p,a in product(P,repeat=2):
            equality[p,a]=ss(v for (u,r),v in exactd.items()if mu(p,u)!=0 and mu(a,r)!=0)
        for p,a in product(P,repeat=2):
            recovered=ss(scale(v,mu(p,u)*mu(a,r))for (u,r),v in equality.items()if mu(p,u)and mu(a,r))
            ck(recovered==exactd[p,a],"product-poset Möbius exact with dependent equivalence systems")
            charge=sum(abs(mu(p,u)*mu(a,r))for u,r in product(P,repeat=2))
            ck(charge==factorial(len(set(p)))*factorial(len(set(a))),"exact factorial tariff")
            exact+=2
        for co in product(range(2),repeat=k):
            cells=[ss(v for x,v in original.items()if sum(a*b for a,b in zip(co,x))%4==j)for j in g]
            char=[ss(mul(root[(c*sum(a*b for a,b in zip(co,x)))%4],v)for x,v in original.items())for c in g]
            ck(4*sum(map(norm,cells))==sum(map(norm,char)),"complete quotient scores second Parseval")
            for c in g:
                ck(ss(mul(root[c*j%4],cells[j])for j in g)==char[c],"all product characters")
                twochars+=1
            allcells+=4
    # Without the premise for every true character zero twist can be exactly zero,
    # even with positive full-root squared mass. Arbitrary hidden signs same issue.
    z=[1,-1,1,-1]
    ck(sum(z)==0 and sum(t*t for t in z)==4 and sum(((-1)**j)*v for j,v in enumerate(z))==4,"negative: only trivial character or arbitrary hidden signs")
    return dict(cases=cases,coset_Fourier_energy_checks=parsevals,whole_cell_resolutions=whole,fully_signed_collapsed_terms=collapsed,two_sparse_graph_bounds=bounded,same_and_distinct_Mobius_checks=exact,second_true_character_checks=twochars,displacement_cells=allcells,negative_controls=2)
def torus():
    L=((3,-4),(-2,3));I=((1,0),(0,1))
    mm=lambda A,B:tuple(tuple(sum(A[i][u]*B[u][j]for u in range(2))for j in range(2))for i in range(2))
    A=I;cc={};per={};checks=tcc=0
    for m in range(1,5):
        A=mm(L,A);a,b=A[0][0]-1,A[0][1];c,d=A[1][0],A[1][1]-1;D=abs(a*d-b*c)
        roots0=[(u,v)for u in range(D)for v in range(D)if (a*u+b*v)%D==0 and(c*u+d*v)%D==0]
        ck(len(roots0)==D,"actual G_m determinant")
        cc[m]=[(Q(u,D),Q(v,D))for u,v in roots0];dd={}
        for u,v in roots0:
            s=[];xy=(u,v)
            while xy not in s:
                s.append(xy);x,y=xy;xy=((3*x-4*y)%D,(-2*x+3*y)%D)
            ck(xy==(u,v) and m%len(s)==0,"actual true bare orbit period")
            anchor=min((Q(x,D),Q(y,D))for x,y in s);dd[(Q(u,D),Q(v,D))]=anchor
        per[m]=dd
    for m,n in product(cc,repeat=2):
        geo=Counter(per[n].values())
        for x in cc[m]:
            ck(geo[per[m][x]]<=min(m,n),"equal orbit degree, even different clocks");checks+=1
        for N in (3,5,7,9,11,41):
            key=lambda xy:tuple((N*t)%1 for t in xy)
            fibres=Counter(map(key,cc[n]))
            for x in cc[m]:
                ck(fibres[key(x)]<=N*N,"physical odd tower torsion or different-clock torus multiplication");tcc+=1
    return dict(fixed_group_sizes={str(m):len(v)for m,v in cc.items()},geometry_degree_tests=checks,arithmetic_degree_tests=tcc)
def load():
    nb=0
    for q in range(1,65):
        for j in range(q+1):
            bound=Q(j,q)+(1-Q(j,q))*Q(1,6)
            if bound>=Q(1,3):ck(Q(j,q)>=Q(1,5),"duration load 1/5")
            nb+=1
    ck(Q(1,5)+(1-Q(1,5))*Q(1,6)==Q(1,3),"sharp two-point law")
    return nb
print(json.dumps(dict(source_sha256='de5fcb93c27ff6f22f57ea1e190f99a4f3c7feb0c6aab968c75d1d5ab2a64d91',signed_finite=synthetic(),actual_geometric_labels=torus(),duration_trials=load(),boundary="Gaussian amplitudes in joint signed tests are synthetic; toral conjugacy group, clock and N-torsion incidence tests use the actual native integer L.",status="PASS"),indent=2))
