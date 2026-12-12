#!/usr/bin/env python3
"""Sharp trigonometric bracket, actual discrete mesh, and positive lower-product controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import deque
import numpy as np,math,itertools as it,random,json
def mv(T,v):return(T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
def mul(T,S):return(T[0]*S[0]+T[1]*S[2],T[0]*S[1]+T[1]*S[3],T[2]*S[0]+T[3]*S[2],T[2]*S[1]+T[3]*S[3])
def mp(T,k):
    A=(1,0,0,1)
    while k:
        if k&1:A=mul(A,T)
        T=mul(T,T);k//=2
    return A
def dist(v):return (v+.5)%1-.5
def fern(b,x):
    xx=dist(x);return b*(np.sinc(b*xx)/np.sinc(xx))**2
def brackets():
    ct=ends=0;worst=0.;lower=1e10;qs=1e10
    for b in (2,3,7,9,16,31,58,101,300):
        aa=np.maximum(0,1-np.abs(np.arange(1-b,b))/b);jj=np.convolve(aa,aa);jj/=jj[2*b-2]
        n=np.arange(2-2*b,2*b-1);j0=len(n)//2
        for st,w in ((.0,.07),(.125,.375),(.63,.67),(.99,.026),(14/37,1/401)):
            x=np.r_[np.arange(1001)/1001.,st%1,(st+w)%1,st+1e-14,(st+w-1e-14)%1];A=(x-st)%1<w
            H=np.empty(len(n),complex);H[j0]=w
            z=n!=0;H[z]=(np.exp(-2j*np.pi*n[z]*st)-np.exp(-2j*np.pi*n[z]*(st+w)))/(2j*np.pi*n[z])
            p=(np.exp(2j*np.pi*x[:,None]*n)@(H*jj)).real
            G=np.zeros_like(x)
            for a in (st,st+w):
                t=x-a;Q=(fern(b,t)+fern(b,t+1/(2*b)))/b
                pos=Q*(1+b*abs(dist(t)))**2;qs=min(qs,float(pos.min()));assert min(pos)>1/math.pi**2-1e-11
                G+=40*Q
            err=np.maximum(p-G-A,A-(p+G));worst=max(worst,float(err.max()))
            assert max(err)<1e-10
            ct+=len(A);ends+=4
        # Exact kernel normalizing mass, which enters the proof that 40 is a sufficient bracket factor.
        ff=sum(F((b-abs(k))**2,b*b) for k in range(1-b,b));assert ff==F(2*b*b+1,3*b)
    r=random.Random(938712);ex=0;bad=0;positive=0
    for _ in range(16000):
        a,b=r.randrange(2),r.randrange(2)
        u,v=a+F(r.randrange(21),11),b+F(r.randrange(19),13)
        l,h=a-F(r.randrange(27),9),b-F(r.randrange(23),7)
        lo=u*v-(u-l)*v-u*(v-h);assert lo<=a*b<=u*v;ex+=1
        bad+=l*h>a*b;positive+=lo>0
    # Finite mean and L1 budgets at a resolved rectangle, exact signed arithmetic.
    b=10**8;d=F(160,b);w1,w2=F(1,100),F(1,271)
    a,b=w1+d,w2+d;L=a*b-2*d*b-2*d*a
    assert 0<L<w1*w2<a*b and (a*b-L)/(w1*w2)<F(1,400)
    return dict(polynomial_pointwise_tests=ct,endpoint_endpoint_near_cases=ends,largest_violation=worst,smallest_Q_lower_ratio=qs,exact_signed_Bonferroni=ex,naive_product_lower_actually_fails=bad,strict_positive_Bonferroni=positive,exact_relative_mean_width_for_resolved_demo=str((a*b-L)/(w1*w2)))
def lattice():
    out=[];nt=0;pts=0;cert=0;packing=0
    for R in ((3,4,2,3),(-3,-4,-2,-3),(2,1,1,1),(-2,-1,-1,-1),(6,7,-1,-1)):
        for j in range(1,14):
            Q=mp(R,j);B=(Q[0]-1,Q[1],Q[2],Q[3]-1);det=B[0]*B[3]-B[1]*B[2];D=abs(det)
            if D>70000:break
            gen=[(B[3],-B[2]),(-B[1],B[0])];seen={(0,0)};todo=deque(seen)
            while todo:
                a=todo.popleft()
                for g in gen:
                    w=((a[0]+g[0])%D,(a[1]+g[1])%D)
                    if w not in seen:seen.add(w);todo.append(w)
            assert len(seen)==D
            centered=[tuple((v+(D//2))%D-D//2 for v in x) for x in seen]
            q=lambda v:v[0]*mv(R,v)[1]-v[1]*mv(R,v)[0]
            mns=[];wt={}
            for p in centered:
                x,y=mv(B,p);assert x%D==0 and y%D==0
                k=(x//D,y//D);assert q(p)==(D*D//det)*q(k)
                if p!=(0,0):assert abs(q(p))>=D;mns.append(max(map(abs,p)));cert+=1
            for z in (1,2,5,12,24):
                # side z/(5 sqrt D), centered at 0; at most a fixed number of sites independent of m.
                frac=F(z,5)
                ct=sum(100*max(map(abs,p))**2<=z*z*D for p in centered)
                assert ct>=1 and ct<=400*(1+frac)**2
                wt[str(frac)]=ct;packing+=1
            nt+=1;pts+=D
            out.append(dict(R=R,m=j,grid_order=D,min_sup_num_over_D=min(mns) if mns else None,smallest_separation_times_sqrt_D=min(mns)/math.sqrt(D) if mns else None,centered_mesh_squares=wt))
    return dict(grids=nt,points=pts,nonzero_integer_quadratic_certificates=cert,finite_cell_count_tests=packing,cases=out)
def main():
    a=brackets();b=lattice()
    print(json.dumps({'scope':'Floating trigonometric endpoint guards plus exact kernel normalization, rational signed bracket and finite actual compatible-grid integer separation. No empirical asymptotic process claim.','positive_brackets':a,'actual_grid':b},indent=2,sort_keys=True)+'\n',end="")
if __name__=='__main__':main()
