#!/usr/bin/env python3
"""Independent exact cyclotomic finite check, not a proof of native asymptotics."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import defaultdict
from random import Random
from math import gcd
import json
def main():
    rng=Random(2064)
    def add(poly,k,c,N,p):
        k%=N; h=N//p
        if k<(p-1)*h:poly[k]+=c
        else:
            t=k%h
            for j in range(p-1):poly[t+j*h]-=c

    def clean(x):return {k:c for k,c in x.items() if c}

    def check(N,p,m,partial):
        xlist=list(product(range(N), repeat=m)); b=-4; a=d=3
        modes=[[(rng.randrange(-N,N+1),rng.randrange(-N,N+1)) for j in range(m)] for c in range(2)]
        # A local i=0 check has genuine arbitrary (monomial unitary) untouched edge.
        if partial:
            assert m==3
            perms=[rng.sample(list(range(N)),N) for c in range(2)]
            phases=[[rng.randrange(N) for i in range(N)] for c in range(2)]
        def path(xs,c):
            phase=0
            for j,(l,k) in enumerate(modes[c]):
                X,Y=xs[j],xs[(j+1)%m]
                if partial and j==1:
                    if Y!=perms[c][X]:return None
                    phase+=phases[c][X];continue
                # W(l,k) M with raw modular-half convention (a fixed history scalar
                # independent of position does not change bin selection).
                phase+=k*(X+pow(2,-1,N)*l)+(d*(X+l)**2-2*(X+l)*Y+a*Y**2)*pow(2*b,-1,N)
            return phase%N
        F=[{x:path(x,c) for x in xlist} for c in range(2)]
        H=[]
        for i in range(m):
            (l0,k0),(l1,k1)=modes[0][i],modes[1][i]
            e0=modes[0][(i-1)%m][0];e1=modes[1][(i-1)%m][0]
            H.append(b*(k0-k1)+d*(l0-l1)-(e0-e1))
        pred=tuple(h%N for h in H)
        B=defaultdict(lambda:defaultdict(int))
        for ds in xlist:
            r=tuple((6*ds[i]-ds[(i-1)%m]-ds[(i+1)%m])%N for i in range(m))
            for x in xlist:
                y=tuple((x[i]+ds[i])%N for i in range(m));u,v=F[0][x],F[1][y]
                if u is not None and v is not None:add(B[r],u-v,1,N,p)
        B={r:clean(poly) for r,poly in B.items()}
        for r,poly in B.items():
            if partial:
                if r[0]!=pred[0]:assert not poly,(N,m,'one-bin local failure',r,pred)
            elif r!=pred:assert not poly,(N,m,'all-bin failure',r,pred)
        # Independent arbitrary all-other-frequency test and exact full trace after bin selection.
        nonzero=0
        for vv in product(range(N),repeat=m-1):
            v=(0,)+vv; Hbin=defaultdict(lambda:defaultdict(int)); total=defaultdict(int)
            for r,poly in B.items():
                shift=sum(x*y for x,y in zip(r,v))
                for k,c in poly.items():
                    add(Hbin[r[0]],k+shift,c,N,p);add(total,k+shift,c,N,p)
            assert all(not clean(poly) for h,poly in Hbin.items() if h!=pred[0])
            assert clean(Hbin[pred[0]])==clean(total)
            nonzero+=bool(clean(total))
        if not partial:
            h=gcd(4,3**m-1); vv=[pow(3,m-1-j,h) for j in range(m)]
            assert sum(u*v for u,v in zip(vv,H))%h==0
            rr=[(s+N//2)%N-N//2 for s in H]; wraps=[(s-r)//N for s,r in zip(H,rr)]
            deck=(sum(u*v for u,v in zip(vv,rr))*pow(N,-1,h))%h
            assert deck==(-sum(u*v for u,v in zip(vv,wraps)))%h
            if deck:assert any(wraps)
            # Reversing row-first and dynamical chronology only sends the deck test to a sign.
            deck_rev=(sum(u*v for u,v in zip(vv,rr[::-1]))*pow(N,-1,h))%h
            assert (deck==0)==(deck_rev==0)
            return nonzero,int(bool(deck))
        return nonzero,0
    count=0; tests=0; nonzero=0; deck=0
    for N,p,m in [(3,3,3),(5,5,3),(9,3,2)]:
        for _ in range(6):
            nz,d=check(N,p,m,False); count+=1;tests+=N**(m-1);nonzero+=nz;deck+=d
        if m==3:
            for _ in range(6):
                nz,d=check(N,p,m,True);count+=1;tests+=N**(m-1);nonzero+=nz
    assert nonzero>0 and deck>0
    print(json.dumps({'status':'PASS','fixed_histories':count,'exact_other_force_frequency_tests':tests,'nonzero_tested_selected_bins':nonzero,'nonzero_deck_raw_wrap_controls':deck},sort_keys=True))

if __name__ == "__main__":
    main()
