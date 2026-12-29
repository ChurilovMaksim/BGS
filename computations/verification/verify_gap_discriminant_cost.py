"""Independent finite whole-discriminant and ordinal-distance controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from math import pi, log, ceil
import json
import numpy as np


def audit(xs):
    n=len(xs);xs=np.asarray(xs);d=np.diff(np.r_[xs,xs[0]+n]);assert np.min(d)>0
    h=np.maximum(1-d,0).sum()/n;dall=shorter=logdisc=0.;pairs=0;least=1.
    for r in range(1,n):
        x=np.roll(xs,-r)-xs; x[x<=0]+=n
        B=np.log(np.sin(pi*r/n)/np.sin(pi*x/n))+(pi/n)/np.tan(pi*r/n)*(x-r)
        reverse=np.log(np.sin(pi*(n-r)/n)/np.sin(pi*(n-x)/n))+(pi/n)/np.tan(pi*(n-r)/n)*(r-x)
        assert np.allclose(B,reverse,atol=2e-8,rtol=2e-8)
        z=np.where(x<=n/2,x/r,(n-x)/(n-r)); lower=z-1-np.log(z)
        assert np.min(B-lower)>-2e-9 and np.min(B)>-2e-9
        least=min(least,float(np.min(B)));shorter+=np.sum(lower);dall+=np.sum(B);logdisc+=np.sum(np.log(2*np.sin(pi*x/n)));pairs+=n
    physical=n*log(n)-logdisc
    assert abs(dall-physical)<4e-7*max(1,n) and shorter<=physical+4e-7*n
    m=np.arange(ceil(1.25*n),ceil(1.75*n));w=16*np.maximum(0,1-4*np.abs(m/n-1.5))**2
    tr=np.exp(2j*pi*m[:,None]*xs/n).sum(axis=1)/n;v=float((w*abs(tr)**2).sum());return h,v,physical,pairs


def main():
    rng=np.random.default_rng(2285);pairs=0;arrays=0
    for n in (3,5,8,11,16,23,41):
        for shift in range(5):
            X=np.sort(rng.uniform(0,n,n));h,v,d,k=audit(X);pairs+=k;arrays+=1
            h2,v2,d2,k=audit(np.sort((X+shift+.25)%n));pairs+=k;arrays+=1
            assert abs(h-h2)<1e-10 and abs(v-v2)<1e-10 and abs(d-d2)<1e-7
        h,v,d,k=audit(np.arange(n,dtype=float));pairs+=k;arrays+=1
        assert h==0 and v<1e-23 and abs(d)<1e-9
    # Disjoint compressed blocks, not a purported finite proof of the limit.
    samples=[]
    for n,k in [(401,5),(1001,8),(1601,10)]:
        b=n//(k*k);ell=1/log(k);x=np.arange(n,dtype=float)
        for j in range(b):
            left=j*n//b; x[left:left+k]=left+(k-1)/2+np.linspace(-ell/2,ell/2,k)
        h,v,d,c=audit(x);pairs+=c;arrays+=1
        assert abs(n*h-b*(k-1-ell))<2e-9 and d>0 and v>0
        internal=b*k*(k-1)*(log((k-1)/ell)+ell/(k-1)-1)
        assert d>=internal-1e-6 # by the *ordered* short-arc Bregman lower bound
        samples.append([n,k,b,round(v,5),round(d/(n*log(1/h)),5)])
    print(json.dumps(dict(arrays=arrays,ordered_bregman_terms=pairs,compressed_block_witnesses=samples,scope='finite spectra; no native discriminant estimate')))


if __name__=='__main__':main()
