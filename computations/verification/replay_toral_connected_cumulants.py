#!/usr/bin/env python3
"""Independent stdlib checks: exact torus Fourier cumulants, polyspectra and cut costs."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
import hashlib, itertools, json, math
from pathlib import Path
from time import perf_counter


def add(z,w):return (z[0]+w[0],z[1]+w[1])
def mul(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def sm(c,z):return (c*z[0],c*z[1])
Z=(Q(0),Q(0)); roots=[(1,0),(0,1),(-1,0),(0,-1)]
def chi(m):return roots[m%4]
def vec(k,a):
    x,y=1,0
    if k>=0:
        for i in range(k):x,y=a*x+y,x
    else:
        for i in range(-k):x,y=y,x-a*y
    return (x,y)


def raw_support_checks():
    def parts(n):
        pp=[()]
        for i in range(n):
            new=[]
            for p in pp:
                new.append(p+((i,),))
                for j in range(len(p)):new.append(p[:j]+(p[j]+(i,),)+p[j+1:])
            pp=new
        return pp
    n=4;pp=parts(4);checks=disc=negative=0
    for clocks in itertools.product(range(4),repeat=n):
        for signs in [(1,1,-1,-1),(1,-1,1,-1),(1,1,1,-1),(-1,1,-1,1)]:
            v=[(s*x,s*y) for s,k in zip(signs,clocks) for x,y in [vec(k,1)]]
            zero={0}
            for h in range(1,1<<n):
                if all(sum(v[j][c] for j in range(n) if (h>>j)&1)==0 for c in (0,1)):
                    zero.add(h)
            edges=[h for h in zero if h and not any(g and g!=h and (g&h)==g for g in zero)]
            comp=1
            for _ in range(n):
                for h in edges:
                    if h&comp:comp|=h
            cn=sum((-1)**(len(p)-1)*math.factorial(len(p)-1) for p in pp
                  if all(sum(1<<j for j in b) in zero for b in p))
            if comp!=(1<<n)-1:
                assert cn==0;disc+=1
            if cn<0:negative+=1
            checks+=1
    assert add(vec(0,1),vec(1,1))==vec(2,1)        # actual connected 3-clock recurrence
    assert negative and disc
    return dict(raw_clock_sign_cases=checks,disconnected_zero_cumulants=disc,
                negative_primitive_tables=negative,unimodular_resonance_0_plus_1_equals_2=True)


def direct_fourier():
    k2=Q(1,2);k4=-Q(3,8);k6=Q(5,4);triples=guards=phasechecks=0;rows=[]
    def conv0(a,b):
        return sum(v*b.get((-x,-y),0) for (x,y),v in a.items())
    def triple(a,b,c):
        total=Q(0)
        for (x,y),v in a.items():
            for (p,q),u in b.items():
                w=c.get((-x-p,-y-q))
                if w is not None:total+=v*u*w
        return total
    for J,rho in [(2,Q(1,3)),(3,Q(1,2)),(4,Q(1,2)),(3,Q(2,3))]:
        R=2*J+1;lags=range(-R,R+1); time=range(-R,R+J+1)
        L={};Y={};h=[rho**j for j in range(J+1)]
        def hj(j):return h[j] if 0<=j<=J else Q(0)
        for k in lags:
            ll={}
            for j in range(J+1):
                v=vec(k+j,7);ll[v]=h[j]/2;ll[(-v[0],-v[1])]=h[j]/2
            yy=Counter()
            for v,a in ll.items():
                for w,b in ll.items():yy[add(v,w)]+=a*b
            m2=yy.pop((0,0));assert m2==k2*sum(z*z for z in h)
            L[k]=ll;Y[k]=yy
        def H(a,p=1):
            v=Z
            for j,b in enumerate(h):v=add(v,sm(b**p,chi(a*j)))
            return v
        totals={};square=Q(0)
        for k,l in itertools.product(lags,repeat=2):
            mix=triple(L[0],L[k],Y[l])
            quad=triple(Y[0],Y[k],Y[l])
            # Independent finite innovations/diagram computation, no vector labels.
            a=[hj(t) for t in time];b=[hj(t-k) for t in time];c=[hj(t-l) for t in time]
            ab=sum(x*y for x,y in zip(a,b));ac=sum(x*y for x,y in zip(a,c));bc=sum(x*y for x,y in zip(b,c))
            one42=sum(x*y*z*z for x,y,z in zip(a,b,c))
            mix2=k4*one42+2*k2*k2*ac*bc
            s42=ab*one42+ac*sum(x*y*y*z for x,y,z in zip(a,b,c))+bc*sum(x*x*y*z for x,y,z in zip(a,b,c))
            quad2=k6*sum(x*x*y*y*z*z for x,y,z in zip(a,b,c))+4*k4*k2*s42+8*k2**3*ab*ac*bc
            assert mix==mix2 and quad==quad2
            if max(abs(k),abs(l))>2*J:
                assert mix==quad==0;guards+=1
            square+=quad;triples+=2
            for u,v in [(0,0),(1,0),(0,1),(1,1),(1,2),(1,3),(3,2),(2,2)]:
                totals[u,v]=add(totals.get((u,v),Z),sm(mix,chi(u*k+v*l)))
        for (u,v),val in totals.items():
            four=sm(k4,mul(mul(H(u+v),H(-u)),H(-v,2)))
            pairs=sm(2*k2*k2,mul(mul(H(u+v),H(-u-v)),mul(H(-u),H(u))))
            assert val==add(four,pairs);phasechecks+=1
        exactmix=(1+7*rho)/(8*(1-rho)**4*(1+rho))
        exactquad=3*rho**2*(1+3*rho**2)/(2*(1-rho**2)**5)
        rows.append(dict(cutoff=J,rho=str(rho),finite_mixed=str(totals[0,0][0]),
            finite_square=str(square),infinite_mixed=str(exactmix),infinite_square=str(exactquad)))
    for rho in [Q(i,13) for i in range(13)]:
        a=1-rho**2
        assert k4/((1-rho)**2*a)+2*k2**2/(1-rho)**4==(1+7*rho)/(8*(1-rho)**4*(1+rho))
        assert k6/a**3+12*k4*k2*(1+rho**2)/a**4+8*k2**3*(1+4*rho**2+rho**4)/a**5==3*rho**2*(1+3*rho**2)/(2*a**5)
    return dict(direct_toral_primitive_product_cumulants=triples,guard_lag_pairs=guards,
                exact_complex_bispectrum_comparisons=phasechecks,closed_form_rational_checks=26,rows=rows)


def sharp_graphs():
    def compositions(n):
        for mask in range(1,1<<(n-1)):
            a=[1]
            for i in range(n-1):
                if (mask>>i)&1:a.append(1)
                else:a[-1]+=1
            yield a
    def cc(edges,vcount,skip=-1):
        col=list(range(vcount))
        def find(x):
            while col[x]!=x:x=col[x]
            return x
        for i,(l,r) in enumerate(edges):
            if i!=skip:col[find(l)]=find(r)
        return [find(i) for i in range(vcount)]
    tested=swaps=0
    for n in range(2,11):
        for p in compositions(n):
            r=len(p);b=min(n//2,n-r+1);bd=[2]*(b-1)+[n-2*(b-1)]
            assert min(bd)>=2
            e=list(zip([i for i,v in enumerate(bd) for _ in range(v)],
                       [b+i for i,v in enumerate(p) for _ in range(v)]))
            while True:
                c=cc(e,b+r);nc=len(set(c))
                if nc==1:break
                u=next(i for i in range(n) if len(set(cc(e,b+r,i)))==nc)
                v=next(i for i in range(n) if c[e[i][0]]!=c[e[u][0]])
                e[u],e[v]=(e[u][0],e[v][1]),(e[v][0],e[u][1]);swaps+=1
                assert len(set(cc(e,b+r)))==nc-1
            assert [sum(x==i for x,y in e) for i in range(b)]==bd
            assert [sum(y==b+i for x,y in e) for i in range(r)]==p
            assert b+r-1==min(n//2+r-1,n)
            tested+=1
    return dict(all_ordered_degree_lists_through_10=tested,degree_preserving_connectivity_swaps=swaps)


def cycle_receipts():
    rows=[];states=0
    for r in range(2,10):
        vertices=2*r; full=(1<<vertices)-1
        # Observation vertices 0..r-1, two-sided pair anchor r+i incident to
        # groups i, i+1. For r=2 this is the proper double edge diagram.
        e=[(g,r+i) for i in range(r) for g in (i,(i+1)%r)]
        prereq=[0]*r+[(1<<i)|(1<<((i+1)%r)) for i in range(r)]
        @lru_cache(None)
        def walk(mask):
            if mask==full:return Q(1)
            den=1
            if mask:
                den=sum(((mask>>u)&1)!=((mask>>v)&1) for u,v in e)
                assert den>0
            return sum(walk(mask|(1<<i)) for i in range(vertices)
                       if not(mask>>i)&1 and prereq[i]&mask==prereq[i])/den
        w=walk(0);assert w==Q(math.comb(2*r-2,r-1),2**(2*r-1))
        actual=w*Q(1,2)**r*(2**(r-1)*math.factorial(r-1))
        closed=Q(math.factorial(2*r-2),math.factorial(r-1)*4**r)
        assert actual==closed
        if r>=3:
            assert closed/math.factorial(r)==Q(math.comb(2*r-2,r-1),r*4**r)
        ct=walk.cache_info().currsize;states+=ct
        rows.append(dict(order=r,states=ct,one_diagram_cut_sum=str(w),full_cosine_residue=str(closed)))
    return dict(exact_cycle_DAG_states=states,orders=rows)


if __name__=='__main__':
    t=perf_counter()
    d=dict(script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
      raw=raw_support_checks(),direct=direct_fourier(),maximal_graphs=sharp_graphs(),cycles=cycle_receipts())
    d['elapsed_seconds']=round(perf_counter()-t,6);d['status']='PASS'
    print(json.dumps(d,indent=2,sort_keys=True))

