#!/usr/bin/env python3
"""Finite actual Gabor/Weyl and spectator-channel identities; no entropy-limit claim."""
if not __debug__: raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import itertools, json, math
import numpy as np
from collections import Counter
cnt=Counter(); err=Counter();neg=Counter()
def ck(key,d,tol=4e-11):
    cnt[key]+=1;err[key]=max(err[key],float(abs(d)))
    if not abs(d)<=tol: raise AssertionError((key,d,tol))
def U(n,rng):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a); return q@(np.diag(np.diag(r)/abs(np.diag(r))))
def wh(n,u,v):
    return np.roll(np.diag(np.exp(2j*np.pi*v*np.arange(n)/n)),u,axis=0)
def p(x):return np.exp(2j*np.pi*x)
def sig(h):
    a,b,c,d=h;return tuple(sorted(((z, [a,b].count(z)-[c,d].count(z)) for z in set(h) if [a,b].count(z)!=[c,d].count(z))))
def key(h):
    s=sig(h);p0=sum(max(0,x[1]) for x in s)
    if p0!=1:return None
    i=next(z for z,d in s if d==1);j=next(z for z,d in s if d==-1)
    return min((p0,q,h[1-p0]) for p0,q in itertools.product(range(2),repeat=2) if h[p0]==i and h[2+q]==j and h[1-p0]==h[3-q])
def inner(a,b):return np.vdot(a,b)
def act(v,x):return v@x@v.conj().T
def run():
  r=np.random.default_rng(85551)
  for n in (3,5,7,9,13):
    allh=itertools.product(range(n),repeat=4);sets={};ss=0
    for h in allh:
       s=sig(h);sets[s]=sets.get(s,0)+1
       if s:
          mag=sum(v for _,v in s if v>0)
          if mag==1:
             a,b,z=key(h);i=next(w for w,v in s if v>0);j=next(w for w,v in s if v<0)
             back=(i,z) if not a else (z,i);back+= (j,z) if not b else (z,j)
             ck('unique spectator reconstruction',int(h!=back));ss+=1
             if z in (i,j):cnt['repeated spectator tested']+=1
          else:
             ck('no spectator multisets disjoint',int(bool(set(h[:2])&set(h[2:]))))
       else: ck('complete zero signature iff ordered match',int(sorted(h[:2])!=sorted(h[2:])))
    for s,k in sets.items():
       if not s:ck('exact stationary dimension',k-(2*n*n-n));continue
       if sum(v for _,v in s if v>0)==1:ck('one cancellation exact multiplicity',k-(4*n-4))
       else:ck('no spectator block multiplicity',max(0,k-4))
    # True two-sided contractions under distinct placements, using full matrix products vs inequalities.
    T=np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
    for it in range(7):
       order=list(itertools.permutations(range(n),2));r.shuffle(order);K=min(4,len(order))
       groups=[np.zeros((n*n,n*n),complex) for _ in range(4)]
       cp=U(n,r)@np.diag(r.random(n))@U(n,r); v=np.kron(cp,cp)
       thin=.07+r.random()*.11
       for i,j in order[:K]:
          e=np.zeros((n,n));e[i,j]=1
          for p0,q in itertools.product(range(2),repeat=2):
             d=thin*np.exp(2j*np.pi*r.random(n))*r.random(n)
             for z,w in enumerate(d):
                h=((i,z) if not p0 else (z,i))+((j,z) if not q else (z,j))
                if key(h)!=(p0,q,z):d[z]=0
             A=np.kron(e,np.diag(d))
             if p0:A=T@A
             if q:A=A@T
             groups[2*p0+q]+=A
       z=r.normal(size=(n*n,3))@r.normal(size=(3,n*n));z/=np.linalg.norm(z)
       for i,g in enumerate(groups):
          ck('nonspectral common contraction rank heavy/diffuse',max(0,abs(inner(z,act(v,g)))-np.sqrt(3)*K*thin))
          for j,h in enumerate(groups):
             if i!=j:
                ck('true identity cross-channel orthogonality',abs(inner(g,h)))
                ck('signed two-sided off-shape bound',max(0,abs(inner(g,act(v,h)))-(K*thin)**2))
       # exact common conjugation vs replacing fully coherent superposition by sum of intensities
       F=sum(groups);true=inner(F,act(v,F)); diag=sum(inner(g,act(v,g)) for g in groups)
       allterms=sum(inner(g,act(v,h)) for g in groups for h in groups)
       ck('full shared-contraction complex sign',true-allterms);neg['nonvanishing signed interference']+=int(abs(true-diag)>1e-10)
    if n<=5:
       # Exact joint Gabor outcome for arbitrary nonlinear h, compare direct 4-fold positive law to C_l.
       inds=np.array(list(itertools.product(range(n),repeat=2)))
       j=np.arange(n);g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-4,5));g/=np.linalg.norm(g)
       fs=np.stack([wh(n,u,v)@g for u,v in inds],axis=1); double=np.kron(fs,fs);V=U(n*n,r)
       for sample in range(5):
          x=r.normal(size=(n*n,n*n))+1j*r.normal(size=(n*n,n*n)); x/=np.linalg.norm(x)
          if sample==0:x=np.eye(n*n)/n
          joint=abs(double.conj().T@x@double)**2/n**4
          ck('full four physical endpoints unit probability',joint.sum()-1)
          xy=inds/n
          hxy=(xy+np.c_[.13*np.sin(2*np.pi*xy[:,1]),.09*np.cos(2*np.pi*xy[:,0])])%1
          for l in ((1,0),(0,1),(3,-2)):
             w=p(hxy@l); ww=np.kron(w,w)
             exact=ww@joint@ww.conj()
             op=(fs*w)@fs.conj().T/n
             value=inner(x,act(np.kron(op,op),x))
             ck('nonlinear Fourier identity actual 4-Gabor sign',exact-value)
             ck('physical character contraction',max(0,np.linalg.norm(op,2)-1))
             alt=ww@joint@ww
             neg['wrong incoming conjugation']+=int(abs(exact-alt)>1e-8)
          # Full native ordinary chord vs two independent Gaussian noise convolution.
          wF=[wh(n,a,b) for a,b in inds]
          raw=np.zeros((n,n)); nu=np.zeros_like(raw);kappa=np.array([abs(np.vdot(g,W@g))**2/n for W in wF]).reshape(n,n)
          sums=(inds[:,None,:]+inds[None,:,:]).reshape(-1,2)%n
          for d,(a,b) in enumerate(inds):
             for e,(c,f) in enumerate(inds):raw[(a+c)%n,(b+f)%n]+=abs(inner(np.kron(wF[d],wF[e]),x))**2/n**2
          diff=(sums[:,None,:]-sums[None,:,:])%n
          np.add.at(nu,(diff[:,:,0].ravel(),diff[:,:,1].ravel()),joint.ravel())
          fft=np.fft.fft2
          ck('full two-noise ordinary chord positive convolution',np.max(abs(nu-np.fft.ifft2(fft(raw)*fft(kappa)**2))))
          neg['unsmoothed law wrong']+=int(np.max(abs(nu-raw))>1e-7)
  # Exact ordered gap-mass ceiling, arbitrary raw labels, no spectator-data assumptions.
  for count in (12,29,79,143,500,1300):
     for J in (2,3,7):
        a=r.pareto(.6,count)+.01;a=np.sort(a)[::-1];a/=np.linalg.norm(a); K=np.unique(np.geomspace(1,count+1,J+1).astype(int))
        mass=np.array([sum(a[x:y]**2) for x,y in zip(K[:-1],K[1:])]); j=int(np.argmin(mass))
        ck('dyadic normalized discard guarantee',max(0,mass[j]-1/len(mass)));L=K[j+1]
        ck('diffuse coefficient amplitude cap',max(0,np.max(a[L:],initial=0)-1/np.sqrt(L)))
  if any(neg[k]<5 for k in ['nonvanishing signed interference','wrong incoming conjugation','unsmoothed law wrong']):raise AssertionError(neg)
  print(json.dumps({'scope':'finite calibrated identities and negative controls; no finite validation of asymptotic entropy','counts':dict(cnt),'max_error_or_violation':dict(err),'adverse':dict(neg)},indent=2,sort_keys=True))
if __name__=='__main__':run()
