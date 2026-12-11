#!/usr/bin/env python3
"""Direct actual signed coordinate sums at small N; no estimate is inferred from them."""
from replay_shadow_code_pressure import center, digits, recover, register, ck
from itertools import product
from functools import lru_cache
from collections import defaultdict
import mpmath as mp,json

def run(n,m,t):
    mp.mp.dps=225;tau=mp.mpf(t);M=mp.zeros(n);A=mp.zeros(n);iv=pow(8,-1,n)
    rr=lambda x:(1-mp.cospi(14*x))*(1+mp.cospi(2*x))
    for i in range(n):
        x=mp.mpf(i)/n
        for j in range(n):M[i,j]=mp.expjpi(mp.mpf(2)*((-iv*(3*i*i-2*i*j+3*j*j))%n)/n)/mp.sqrt(n)
        A[i,i]=mp.cospi(14*x)+rr(x)/10+rr(x)*mp.sinpi(2*x)/100-mp.mpf('.1')
        h=mp.mpc(-3,-4)/1000*rr(x+mp.mpf('.5')+mp.mpf(1)/(2*n));A[i,(i+1)%n]+=h;A[(i+1)%n,i]+=mp.conj(h)
    U=mp.expm(1j*tau*n*A)*M;us=U**m;T=abs(mp.fsum(us[j,j] for j in range(n)))**2
    words=list(product(range(n),repeat=m));amps=[mp.fprod(U[x[(j+1)%m],x[j]] for j in range(m)) for x in words]
    @lru_cache(None)
    def symbol(d):
        h=[6*x-d[j-1]-d[(j+1)%m] for j,x in enumerate(d)];r=[center(x,n) for x in h];b=[(x-y)//n for x,y in zip(h,r)]
        G,Q=recover(b);w=digits([center(x,G) for x in Q],G);return w,all(v==0 for v in r)
    sums=defaultdict(lambda:mp.mpc(0));clean=defaultdict(lambda:mp.mpc(0));full=defaultdict(list)
    for i,x in enumerate(words):
        for j,y in enumerate(words):
            w,c=symbol(tuple((u-v)%n for u,v in zip(x,y)));a=amps[i]*mp.conj(amps[j]);sums[w]+=a
            if c:clean[w]+=a
    ck(abs(sum(sums.values())-T)<mp.mpf('1e-215'),'actual path-summed energy')
    lifted=lambda w:any(register(w,k) for k in range(4))
    top=tuple([1,1]*(m//2)+([0] if m%2 else []));nondense=mp.fsum(abs(v) for w,v in sums.items() if not lifted(w));dense=mp.fsum(abs(v) for w,v in sums.items() if sum(t!=0 for t in w)*2>=m)
    def typ(x):return mp.nstr(x,13) if abs(x)>mp.mpf('1e-200') else '<1e-200'
    if n==9 and m==2:ck(top in sums,'geometric paired word present for N>8')
    return dict(N=n,clock=m,tau=t,root_path_pairs=len(words)**2,geometric_centers=len(sums),liftable_centers=sum(lifted(w) for w in sums),
                raw_nonliftable_l1=typ(nondense),half_or_more_digits_nonzero_l1=typ(dense),all_ones_paired_reference_absolute=typ(abs(sums.get(top,0))),
                all_ones_paired_clean_absolute=typ(abs(clean.get(top,0))),energy_check_abs=typ(abs(sum(sums.values())-T)))
if __name__=='__main__':
    rows=[run(n,m,t) for n,m,t in [(9,2,'0'),(9,2,'1e-80'),(5,2,'1e-80'),(3,3,'1e-80'),(3,4,'1e-80'),(9,2,'0.037')]]
    print(json.dumps(dict(scope='true original propagator and canonical center words; 225-digit direct path sum, tiny dimensions, no asymptotic inference; 0.037 deliberately outside fixed pin',rows=rows),indent=2))
