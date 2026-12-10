#!/usr/bin/env python3
"""Actual strict Pell boundary: explicit affine metaplectic Gauss completion,
signed per-period rational guards and actual low-dimensional finite weights.
All sign predicates use integers/Fractions; no huge spectrum is diagonalized.
"""
from fractions import Fraction as Q
from math import gcd,isqrt,ceil,factorial,lcm
from functools import lru_cache
import hashlib,json
from pathlib import Path
import replay_pell_signed_full_band_edge_response as response
import replay_pell_original_mask_gevrey as mask
raw, pell, need = response.raw, response.pell, response.need
atan, weights, ceilp = mask.atan, mask.weights, mask.ceilp
D=10**26; TR=10**21
def down(x,d=D):return Q((x.numerator*d)//x.denominator,d)
a,A=atan(5,35);b,B=atan(239,13)
P=down(16*a-4*B)
need(0<16*A-4*b-P<Q(2,D))
rt=Q(isqrt(2*D*D),D);need(rt*rt<=2<(rt+Q(1,D))**2)
beta=3-2*rt;need(beta<Q(1,5))
eps=Q(1,10**19)
@lru_cache(None)
def trig(turn,cos=False):
    # Return nearest-down rational center with absolute error < 1e-19;
    # -pi<=argument<=pi, and pi uncertainty <2/D.
    v=turn%1
    if 2*v>1:v-=1
    v=down(v)
    x=2*P*v;t=Q(1) if cos else x;s=t;power=0 if cos else 1
    while power<48:
        t=-t*x*x/((power+1)*(power+2));s+=t;power+=2
    return down(s,TR)
need(Q(4**49,factorial(49))+Q(10,D)+Q(1,TR)<eps)
c=raw();need(sum(abs(z[0]) for z in c.values())<2)
def characters(r,N):
    tab=[];a,b=1,0
    for j in range(r):
        d=gcd(r,j);u=pell(d);q=N//u
        row={}
        if j and d in (1,3):
            need(N%u==0 and (1-a)%u==b%u==0)
            aa,bb=(1-a)//u,-b//u
            det=aa*aa-2*bb*bb
            need(gcd(det,q)==1)
            kmod=(-bb*pow(2*det,-1,q))%q
            for (k,l),(cr,ci) in c.items():
                if cr and k%u==0 and l%u==0:
                    v,w=k//u,l//u
                    turn=Q((kmod*(w*w-2*v*v))%q,q)
                    row[k,l]=u*u*cr*trig(turn)
        tab.append(row)
        a,b=3*a+4*b,2*a+3*b
    return tab
def central_data(r,N):
    tab=characters(r,N);G=[]
    for row in tab:
        G.append(sum(z*2*P*P*rt*(6*k*k+3*l*l-8*k*l)/32 for (k,l),z in row.items()))
    S=N%r
    H=sum((Q(1,2)-Q((j-S-1)%r+1,r))*x for j,x in enumerate(G))
    # Against exact infinite finite-fibre h, per surviving residue:
    # quartic cosine error <=(2pi)^4/24*2*10^4 /N²;
    # arithmetic trig, pi and sqrt2 rounding <1e-15.
    err1=sum(pell(gcd(r,j))**2 for j in range(1,r) if gcd(r,j) in (1,3))*(Q(1320000,N*N)+Q(1,10**15))
    # Native exact h_m-h in W norm is bounded by 10000 lambda^-floor(m/2);
    # bound the residue-surviving kernel by 49. Use the exponential only
    # at m>=N, conservatively at exponent min(N//2,120) to keep integers small.
    edge=Q(490000*N,5**min(N//2,120))
    Werr=err1/2+10*Q(r,N)*(sum(map(abs,G))+err1)+edge
    return H-Werr,H+Werr,H
def unitpow(n):
    v=[Q(1)]
    for _ in range(n):v.append(down(v[-1]*beta))
    return v
def small_h(N,m=None):
    R=21;kmax=(m if m is not None else R+1);p=unitpow(kmax)
    E={}
    for k,l in c:
        a=Q(k,2)-l*rt/4;b=Q(k,2)+l*rt/4
        if m is None:
            pts=[a*p[j] for j in range(R)]+[-b*p[j+1] for j in range(R)]
        else:
            pts=[(a*p[j]-b*p[m-j])/(1-p[m]) for j in range(m)]
        E[k,l]=sum(N*N*(1-trig(v/N,True)) for v in pts)
    # |p_i-beta_true^i|<4/D by contraction, projection error <100/D.
    # Sup finite h-loading discrepancy, with optional geometric pure tail.
    er=kmax*2*N*N*(eps+Q(700,N*D))
    if m is None:er+=Q(2*22**2*100,5**(2*R))
    need(er<Q(1,10**10))
    return E
def bump_vals(L):
    scale=10**35;ds=10**20
    def val(j):
        if not j:return 0
        den=j*(2*L-j);num=L*L
        if num>=100*den:return 0
        den*=128;lo=hi=slo=shi=scale
        for k in range(1,43+1):
            lo=lo*num//(den*k);hi=ceilp(hi*num,den*k)
            if k%2:slo,shi=slo-hi,shi-lo
            else:slo,shi=slo+lo,shi+hi
            if k==42:up=shi
        low=slo;need(0<=low<=up<=scale)
        for k in range(7):low,up=low**2//scale,ceilp(up**2,scale)
        v=low*ds//scale
        need(up*ds<=(v+2)*scale)
        return v
    A=[val(j) for j in range(L+1)]
    b=24;need((L+1)*ds**2<1<<(8*b))
    packed=int.from_bytes(b''.join(v.to_bytes(b,'little') for v in A),'little')
    data=(packed*packed).to_bytes((2*L+1)*b,'little')
    conv=[int.from_bytes(data[b*j:b*(j+1)],'little') for j in range(L+1)]
    for j in (0,1,77,L//2,L-1,L):need(conv[j]==sum(A[i]*A[j-i] for i in range(j+1)))
    es=Q(12)*Q(3,L)**16*factorial(16)**2+Q(4,ds)
    return conv,L*ds**2,es
def endpoint():
    L=32768;n=16
    A,d,es=bump_vals(L);w=weights(16)
    den=lcm(*(q.denominator for q in w));wi=[int(q*den) for q in w]
    a=sum(sum(t*A[i+j]**2 for j,t in enumerate(wi)) for i in range(0,L,n))
    R0=Q(a*n,den*L*d*d)
    err=7*Q(18*n,L)**(n+1)*factorial(n+1)+4*es*sum(map(abs,w));p=Q(A[-1],d)
    lo=(p-es)**2/(R0+err);hi=(p+es)**2/(R0-err)
    need(Q(7796,1000)<lo<hi<Q(7797,1000))
    return lo,hi
def low_data(r,N):
    L=N*((4096+N-1)//N);A,d,es=bump_vals(L)
    p1=Q(A[-1],d);need(p1>Q(1,40))
    tab=characters(r,N);E0=small_h(N) if r>3 else {}
    lo=hi=Q(0)
    for m in range(N+1,2*N):
        j=m%r
        if not j:continue
        row=tab[j]; H=E0 if r>3 else small_h(N,m)
        g=sum(z*H[n] for n,z in row.items())
        er=pell(gcd(r,m))**2*Q(1,10**9)
        if r>3:er+=Q(10000*pell(gcd(r,m))**2,5**(N//2))
        pv=Q(A[(2*N-m)*(L//N)],d)
        flo=(max(0,pv-es)/(p1+es))**2
        fhi=min(1,((pv+es)/(p1-es))**2)
        xy=[f*z for f in (flo,fhi) for z in (g-er,g+er)]
        lo+=min(xy);hi+=max(xy)
    return lo,hi
def decbox(lo,hi,n):
    d=10**n
    vv=[lo.numerator*d//lo.denominator,ceilp(hi.numerator*d,hi.denominator)]
    def show(v):return ('-' if v<0 else '')+str(abs(v)//d)+'.'+str(abs(v)%d).zfill(n)
    return list(map(show,vv))
def main():
    F0,F1=endpoint();tau=Q(1,10**80)
    # Previous independent exact original mask moment and coefficient;
    # intentionally round to a wider interval than the published replay.
    Ga0=Q(231536227968640365225,10**18);Ga1=Q(231536227968640365229,10**18)
    neg={3,5,9,13,15,17,21,29,37,41};rows=[]
    for r in range(3,46,2):
        N=pell(r)
        if r<=7:lo,hi=low_data(r,N);central=None
        else:lo,hi,central=central_data(r,N)
        need((hi<0 if r in neg else lo>0))
        if r<23:
            # Original finite Taylor / Banach algebra bound on every clock,
            # even if all N bare levels collide. f(1)>=1.
            cost=3*10**6*N**5*tau
            qlo,qhi=-cost,cost
        else:
            # Centered resonant envelope and quadratic-only off-return loss.
            # Important: do not count the separately evaluated term tau L_N twice.
            mu=1-106*tau*tau
            P=Q(3*10**6,N*N)+Q(70000*r,N)+1112*r*r*N*tau+116*N*N*tau+Q(240*r,N*5**200)/tau
            t=2*N*N*tau*(Q(65,100*isqrt(r))+2*r*N*tau)
            ee=2/mu*(P+(105+P)*t)+210*(1/mu-1)+(2*N*tau**2/r)*(105+P)**2/mu**2
            Sr=sum(Q(pell(d)**2,d) for d in range(1,r) if r%d==0)
            err=2*(1+Q(40*r,N))*ee+Q(210*150*r,N)+Q(7000000*r*r,N**2)*Sr
            scale=Q(N**5,r*r)*tau/2
            need(Ga0>err and F0>0)
            qlo=scale*(Ga0-err)/F1;qhi=scale*(Ga1+err)/F0
        al,ah=lo+qlo,hi+qhi
        need((ah<0 if r in neg else al>0))
        rows.append(dict(r=r,N=str(N),s=N%r,sign='negative' if r in neg else 'positive',
                         bernoulli_primitive_center=None if central is None else decbox(central,central,9),
                         scaled_actual_linear_boundary=decbox(lo,hi,8),scaled_actual_contrast=decbox(al,ah,8)))
    counter=[]
    for r,sgn in ((19,1),(29,-1),(103,-1),(149,1)):
        lo,hi,z=central_data(r,pell(r))
        need(pell(r)%r==1 and (lo>0 if sgn>0 else hi<0))
        counter.append([r,decbox(lo,hi,7)])
    # The limiting signed one-step Gauss amplitude: only the two l=+-1 rows survive.
    # sin(pi*(l²-2k²)/2) = (-1)^k for these rows, and zero when l=0.
    score=sum(cr*(6*k*k+3*l*l-8*k*l)*((-1)**(k%2))
              for (k,l),(cr,ci) in c.items() if abs(l)==1)
    need(score/16==Q(9,2000))
    return dict(quartic_rule_counterexamples=counter,closed_endpoint_unit_coefficient=str(score/16),
                raw_symbol_modes=len(c),mask_f1=decbox(F0,F1,13),physical_negative=sorted(neg),
                rows=rows,self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':print(json.dumps(main(),sort_keys=True))
