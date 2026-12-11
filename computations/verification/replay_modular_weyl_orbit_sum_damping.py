#!/usr/bin/env python3
"""Finite frequency-packet audit of orbit-sum damping and its null case, including signed lags."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math,cmath,itertools as it,json
import numpy as np
E=lambda x:cmath.exp(2j*math.pi*x)
def m(T,v): return (T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
def inv(T): return (T[3],-T[1],-T[2],T[0])
def orbit(T,v,j):
    if j<0: T=inv(T)
    for _ in range(abs(j)): v=m(T,v)
    return v
def d(a,b):return a[0]*b[1]-a[1]*b[0]
def neg(a):return (-a[0],-a[1])
def one(T,N,k):
    for p in range(1,1000):
        pos=[(1,0),(p,1),(p+k,1),(p+k+1,1)]
        if len(set(d(s,m(T,s)) for s in pos))==4: break
    S=pos+[neg(s) for s in pos]; P=list(it.product(range(N),repeat=2)); idx={v:i for i,v in enumerate(P)}
    def D(z,j):
        out=np.zeros_like(z)
        for i,v in enumerate(P):
            x,y=orbit(T,v,j); out[idx[(x%N,y%N)]]=z[i]
        return out
    def bracket(v,g):
        ans=[]
        for i,x in enumerate(P):
            a=d(v,x)%N;b=(-pow(2,-1,N)*a)%N
            ans.append((E(b/N)-E(-b/N))*(g[idx[((x[0]-v[0])%N,(x[1]-v[1])%N)]]-g[i]))
        return np.array(ans)
    def scores(seedzero,coboundary=False):
        a={}
        for i,s in enumerate(pos):
            c=complex(1+(i+1)/7,(i+2)/11)
            weights={0:c,1:-c} if coboundary else {-2:complex(2.4,-1.7),0:(0 if seedzero else complex(-.8,.33)),1:complex(-1.9,1.1),3:complex(.7,1.8)}
            for j,w in weights.items():
                b=w if coboundary else w*c
                for n,t in ((s,b),(neg(s),b.conjugate())):
                    a[(n,j)]=t
        return a
    def collapsed(a,z,g):
        ret=[]; sr=[]
        for s in S:
            ar=sum(c*bracket(s,(z**j)*D(g,-j)) for (t,j),c in a.items() if t==s)
            co=sum(c for (t,j),c in a.items() if t==s)
            ret.append(ar);sr.append(co*bracket(s,g))
        return ret,sr
    norm2=lambda A:sum(float(np.vdot(x,x).real) for x in A)
    def direct(a,z,g,h):
        blocks={}
        for (s,j),c in a.items():
            n=orbit(T,s,j); vec=c*bracket(n,g)
            for _ in range(h):
                if n in blocks: blocks[n]+=vec
                else:blocks[n]=vec.copy()
                n=m(T,n);vec=D(vec,1)/z
        return norm2(blocks.values())/(2*h)
    def test(a,z,g):
        arr,sr=collapsed(a,z,g); target=norm2(arr)/2; csum=norm2(sr)/2
        # Exact in h after extrapolation for finite lag diameter <=5.
        f11=direct(a,z,g,11);f22=direct(a,z,g,22);err=abs(2*f22-f11-target)
        assert err<2e-10
        delta=np.linalg.norm(D(g,1)-z*g)
        const=(sum((4*sum(abs(j*c) for (t,j),c in a.items() if t==s))**2 for s in S))**.5
        observed=norm2([x-y for x,y in zip(arr,sr)])**.5
        assert observed<=delta*const+1e-10
        return dict(phase=[float(z.real),float(z.imag)],defect=float(delta),actual_Fejér_h11=f11,actual_Fejér_h22=f22,collapse=target,orbit_sum_prediction_for_exact_eigenvectors=csum,extrapolation_defect=float(err),actual_cluster_vector_error=observed,allowed_cluster_vector_error=float(const*delta))
    # Start with a nontrivial exact bare phase; choose longest nonzero orbit.
    todo=set(P[1:]);cycles=[]
    while todo:
        v=min(todo);l=[]
        while v in todo:todo.remove(v);l.append(v);x,y=m(T,v);v=(x%N,y%N)
        cycles.append(l)
    cyc=max(cycles,key=len); assert len(cyc)>1
    z=E(1/len(cyc));ge=np.zeros(N*N,complex)
    for j,v in enumerate(cyc):ge[idx[v]]=z**(-j)/len(cyc)**.5
    assert np.linalg.norm(D(ge,1)-z*ge)<5e-14 and abs(sum(ge))<5e-14
    r=np.array([complex(math.cos(i*.435),math.sin(i*1.173)) for i in range(N*N)])
    r[0]=0;r[1:]-=np.mean(r[1:]);r/=np.linalg.norm(r)
    near=ge+1e-4*r;near/=np.linalg.norm(near)
    out={}
    for seedzero in (False,True):
        a=scores(seedzero);key='zero_bare_seed' if seedzero else 'long_tail'
        out[key+'_exact_eigen']=test(a,z,ge);out[key+'_near_eigen']=test(a,z,near)
        assert abs(out[key+'_exact_eigen']['collapse']-out[key+'_exact_eigen']['orbit_sum_prediction_for_exact_eigenvectors'])<2e-11
        assert out[key+'_exact_eigen']['collapse']>1e-4
        out[key+'_arbitrary_probe']=test(a,E(3/17),r)
    cob=test(scores(False,True),z,ge);assert cob['collapse']<1e-22 and cob['actual_Fejér_h11']>1e-6
    out['coboundary']=cob
    return dict(T=T,N=N,k=k,shear=p,eigenphase_order=len(cyc),trials=out)
def main():
    rs=[one(*case) for case in [((2,1,1,1),5,1),((-2,-1,-1,-1),9,2),((3,1,5,2),15,4)]]
    err=max(x['extrapolation_defect'] for r in rs for x in r['trials'].values())
    j={'method':'Direct finite Fejer packet norms versus all signed lags collapsed in one fiber; no transfer eigenvalue fitting. Complex128 checks only.','cases':rs,'max_extrapolation_defect':err}
    print(json.dumps(j,indent=2,sort_keys=True))
if __name__=='__main__':main()
