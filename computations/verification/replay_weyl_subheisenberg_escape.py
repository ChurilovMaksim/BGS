#!/usr/bin/env python3
"""Independent exact orbit/annulus and escape-set checks, no spectral fit."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math, json, random, itertools as it
from collections import Counter

def m(T,v): return (T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
def inv(T):return (T[3],-T[1],-T[2],T[0])
def norm(x):return max(map(abs,x))
def center(v,N):return tuple((x+N//2)%N-N//2 for x in v)
def matnorm(T):return max(abs(T[0])+abs(T[1]),abs(T[2])+abs(T[3]))
def sgqrt(a,b): # sign(a+b sqrt(2)) exact
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    d=a*a-2*b*b
    return ((d>0)-(d<0))*(1 if a>0 else -1)
def annulus():
    T=(3,2,4,3); Ti=inv(T); rng=random.Random(93831255); count=missold=exactcone=0; best=0
    scales=[]; max_j=0
    for A in [10**9,10**18,10**31,10**60,10**117,10**204]:
        for off in (1,9,55):
            N=A+off; target=(N+255)//256
            ln=math.log(2*N)
            Nc=round((N**(1/3))) if N<10**32 else 10**(int(math.log10(N))//3)
            # K>N^1/2 is intentional; the old K²<=N screen cannot be used.
            K=math.isqrt(N*N//max(3,Nc)); K=max(31,K//max(1,int(ln)))
            if K>=N:continue
            R=N//(6000*(1+math.isqrt(K)))
            if R<1:continue
            local=0
            samples={(1,0),(0,1),(-1,0),(0,-1),(R,R),(R,-R),(R,0),(0,-R)}
            for j in range(120):
                t=max(1,R//(1+rng.randrange(1,600)) if j%3==0 else rng.randrange(1,R+1))
                if j%2==0:a=t; b=rng.randrange(-t,t+1)
                else:a=rng.randrange(-t,t+1);b=t
                samples.add((a if j%4 else -a,b))
            for v in samples:
                t=T if v[0]*v[1]>=0 else Ti;w=v;j=0
                while norm(w)<target:
                    w=m(t,w);j+=1
                assert N<=256*norm(w) and 256*norm(w)<=7*(N+255)
                assert norm(w)*2<N and center(w,N)==w
                # min(|x+y/sqrt2|,|x−y/sqrt2|)K<=m(w).
                x,y=map(abs,w); a=K*K*(2*x*x+y*y)-2*norm(w)**2;b=-2*K*K*x*y
                assert sgqrt(a,b)<=0,(N,v,w,j,K,R)
                assert j<=2*math.ceil(ln)
                count+=1; exactcone+=1; missold+=K*K>N;local+=1;max_j=max(max_j,j)
            best=max(best,len(str(N)));scales.append(dict(digits=len(str(N)),K_squared_exceeds_N=K*K>N,number=local,max_initial_radius=str(R)))
    return dict(exact_rays=count,exact_Qsqrt2_cone_tests=exactcone,rays_outside_earlier_K_squared_regime=missold,max_decimal_digits=best,max_transport_time=max_j,design='Literal native Pell T; K much larger than sqrt(N), exact sign of a+b√2; unwrapped target annulus N/256..7(N+255)/256.',scales=scales)
def box():
    mats=[(2,1,1,1),(-2,-1,-1,-1),(3,2,4,3),(3,1,5,2),(1,8,2,17),(-15,8,28,-15)]
    Ns=list(range(3,83,2))+[91,127,231,511,945,1023,1575,2205,4095]
    count=clocks=nt=0; maxj=0; out=[]; hist_all=Counter()
    for T in mats:
        assert T[0]*T[3]-T[1]*T[2]==1
        Ti=inv(T); L=max(matnorm(T),matnorm(Ti)); H=4*L+1; hist=Counter(); hitaxes=0;tcount=0
        for N in Ns:
            J=4*(2*N).bit_length();bound=N//H;one=0;nt+=1
            for v in it.product(range(-bound,bound+1),repeat=2):
                if v==(0,0):continue
                a=b=v
                for j in range(1,J+1):
                    a=m(T,a);b=m(Ti,b)
                    assert 2*norm(a)<N and 2*norm(b)<N # both previous states survived, so neither transport wraps
                    if norm(a)>bound or norm(b)>bound:break
                else: assert False
                hist[j]+=1;maxj=max(maxj,j);one+=1;clocks+=2*j;hitaxes+=v[0]*v[1]==0
            assert one==(2*bound+1)**2-1;tcount+=one
        count+=tcount;hist_all+=hist;out.append(dict(T=T,safe_box_denominator=H,sample_count=tcount,coordinate_axis_cases=hitaxes,first_escape_histogram=dict(hist)))
    return dict(matrix_dimensions=nt,nonzero_centered_points=count,unwrapped_integer_transitions=clocks,radius_class_histogram=dict(hist_all),max_first_signed_exit=maxj,per_matrix=out)
def budget():
    out=[]
    for n in (10,30,60,120,240):
        N=10.**n;L=math.log(2*N);C0=80;small=.013
        A=small*(N**(-2/3))/(L*L)
        K=math.ceil(C0*L*L*(1+N*math.sqrt(A)))
        assert K<N
        # These four displays contain every nonconstant optimization term in inequality (7).
        v0=(L*L)*(1+N*math.sqrt(A))/K
        v1=L*K*A
        v2=L*(K/N)/N
        endpoint=L**3*N*(A*math.sqrt(A))
        assert abs(endpoint-small**1.5)<2e-15
        assert v0<=1/C0+1e-13
        out.append(dict(N_power10=n,A_scaled=small,first_cost=v0,mixed_cost=v1,rounding_gradient_cost=v2,nonvanishing_endpoint_monomial=endpoint,endpoint_over_N_power_minus_1=(A*N)))
    return out
def main():
    report={'scope':'Finite algebra and trajectory controls; no finite small N is claimed to empirically resolve the asymptotic compatible moment.','annulus':annulus(),'survival':box(),'scale_budget_float':budget()}
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=='__main__':main()
