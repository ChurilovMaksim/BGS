if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product
from fractions import Fraction as Q
from math import prod
import numpy as np
rng=np.random.default_rng(20261230)


def fibers():
    cases=chars=0
    for n,d,k in [(3,3,1),(3,3,2),(5,3,2),(9,2,1),(9,3,2)]:
        space=list(product(range(n),repeat=d));targets=list(product(range(n),repeat=k));root=np.exp(2j*np.pi*np.arange(n)/n)
        for trial in range(10):
            mat=rng.integers(0,n,(k,d));eps=[Q((i+trial)%4,4) for i in range(d)];bg=[int(x) for x in rng.integers(0,n,d)]
            mu=[[eps[j]/n+(1-eps[j])*int(m==bg[j]) for m in range(n)] for j in range(d)]
            hat=[[sum(float(mu[j][m])*root[(-c*m)%n] for m in range(n)) for c in range(n)] for j in range(d)]
            direct={t:Q(0) for t in targets}
            for m in space:direct[tuple((mat@np.array(m))%n)]+=prod(mu[j][x] for j,x in enumerate(m))
            annih=sum(not np.any((mat.T@np.array(xi))%n) for xi in targets)
            image=len({tuple((mat@np.array(m))%n) for m in space});assert annih*image==n**k
            assert direct[tuple((mat@np.array(bg))%n)]>=Q(1,n**k)
            nonzero=[x for x in targets if any(x)];h=min(sum(eps[j] for j,c in enumerate((mat.T@np.array(xi))%n) if c) for xi in nonzero)
            for t,xx in direct.items():
                f=sum(root[int(np.dot(xi,t))%n]*prod(hat[j][c] for j,c in enumerate((mat.T@np.array(xi))%n)) for xi in targets)/n**k
                assert abs(f-float(xx))<1e-12;cases+=1
                if annih==1:assert abs(n**k*float(xx)-1)<=(n**k-1)*np.exp(-float(h))+1e-12
            chars+=len(targets)
    return cases,chars


def soft():
    count=0;worst=0.
    for n in (3,5,9):
        for _ in range(80):
            dim=8;W,_=np.linalg.qr(rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)));labels=rng.integers(0,n,dim);root=np.exp(2j*np.pi*np.arange(n)/n);cs=rng.integers(0,n,3);eps=rng.random(3)
            z=rng.normal(size=dim)+1j*rng.normal(size=dim);z/=np.linalg.norm(z);y=z.copy();dl=[];hl=[]
            for t,c in enumerate(cs):
                nu=rng.random(n);nu/=nu.sum();mu=(1-eps[t])*nu+eps[t]/n
                cm=np.array([sum(mu[m]*root[((l-c)*m)%n] for m in range(n)) for l in labels]);P=(labels==c)
                zz=W@z;yy=W@y;dl.append(np.linalg.norm(zz[~P])**2);hl.append(np.linalg.norm(yy[~P])**2);z=cm*zz;y=P*yy
            h=1-np.linalg.norm(y)**2;s=1-np.linalg.norm(z)**2;ee=min(eps);assert abs(sum(hl)-h)<1e-12;assert sum(hl)<=6*sum(dl)+1e-12
            assert s>=ee*(2-ee)*h/6-1e-12
            if s:worst=max(worst,ee*(2-ee)*h/(6*s))
            count+=1
    return count,worst

print('independent exact rational fiber enumeration/complex Fourier normalization on prime+composite:',fibers())
print('independent arbitrary-character soft-vs-hard triple loss tests:',soft())
