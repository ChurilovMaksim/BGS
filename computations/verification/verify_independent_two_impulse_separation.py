#!/usr/bin/env python3
"""Independent insertion-of-largest cycle inventory, exact integer colors, stable critical weights."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit("REFUSED: assertions disabled")
from math import prod,cosh,sinh,exp,sqrt
from collections import Counter
from fractions import Fraction as F
import json

def longs(k):
    if k==1:yield (0,);return
    for p in longs(k-1):
        for i in range(k-1):
            t=list(p)+[p[i]];t[i]=k-1;yield tuple(t)
def inventory(p):
    rem=set(range(len(p)));c={}
    while rem:
        root=min(rem);x=root
        while x in rem:
            c[x]=root;rem.remove(x);x=p[x]
    return c
def main():
    report=Counter()
    for k in range(2,10):
        for rot in range(2):
            order=list(range(k)) if rot==0 else list(range(0,k,2))+list(range(1,k,2))
            s=[0]*k
            for i,j in zip(order,order[1:]+order[:1]):s[i]=j
            si=[s.index(i) for i in range(k)]
            total=Counter();recs=[Counter() for _ in range(k)]
            for tau in longs(k):
                relative=inventory(tuple(si[j] for j in tau));c=len(set(relative.values()))
                total[c]+=1
                for u in range(1,k):recs[u][(c,relative[order[u]]==relative[order[0]])]+=1
                report["actual_cycle_successors"]+=1
            for n in (2,3,5,7,10,19):
                den=sum(v*n**c for c,v in total.items())
                w=[prod(n-j+l for l in range(k)) for j in range(k)]
                bb=[prod(n-j+l for l in range(k+1)) for j in range(k+1)]
                for u in range(1,k):
                    wtilde=sum(v*(1-(j>=u)-(j>=k-u)) for j,v in enumerate(w))
                    R=F(wtilde,sum(w));P=(n*R-1)/(n*n-1)
                    assert 0<=P<1 and F(sum(v*n**c for (c,b),v in recs[u].items() if b),den)==P
                    assert R==F(bb[0]+bb[k]-bb[u]-bb[k-u],bb[0]-bb[k])
                    for j in range(4): # all p_j exact with fourth-root phases
                        val=sum(1j**((i*j)%4) for i in range(n));v2=int(round(val.real**2+val.imag**2))
                        direct=sum(v*(n**c if same else v2*n**(c-2)) for (c,same),v in recs[u].items())
                        assert F(direct,den)==P+(1-P)*F(v2,n*n)
                        report["phase_resolved_two_impulse_traces"]+=1
                    report["background_N_biased_separation_and_telescoping"]+=1
    max_uniform=max_end=0
    for s in (.5,1.0,1.7,2.1):
        es=[];et=[]
        for n in (16384,262144,4194304,67108864):
            k=round(s*sqrt(n));x=k*k/(2*n);w=[1.]
            for j in range(k-1):w.append(w[-1]*(n-j-1)/(n+k-j-1))
            idx=[0.0]
            for a in w:idx.append(idx[-1]+a)
            def val(h):
                R=(idx[h]-(idx[-1]-idx[k-h]))/idx[-1]
                return (n*n*R-n)/(n*n-1)
            err=0.;enderr=0.
            for u in range(1,k):
                ans=val(min(u,k-u));v=u/k
                fun=(cosh(x)-cosh(x*(1-2*v)))/sinh(x)
                err=max(err,abs(ans-fun));report["critical_uniform_separations"]+=1
            for h in (1,2,3):
                enderr=max(enderr,abs(val(h)/(2*x*h/k)-1))
                report["critical_relative_endpoint_controls"]+=1
            es.append(err);et.append(enderr)
        assert es[-1]<es[0]/10 and et[-1]<et[0]/10 and es[-1]<.002 and et[-1]<.003
        max_uniform=max(max_uniform,es[-1]);max_end=max(max_end,et[-1])
    return dict(result="PASS",**report,max_final_uniform_error=round(max_uniform,8),max_final_endpoint_relative_error=round(max_end,8))
if __name__=="__main__":print(json.dumps(main(),indent=2))
