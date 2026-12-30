#!/usr/bin/env python3
"""Independent raw/factorial, full cubic tensor, all-order mixed placement and signed bispectral controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys
if sys.flags.optimize:raise SystemExit('refuses disabled assertions')
import math,itertools,collections,json
from fractions import Fraction as Q
import numpy as np
rng=np.random.default_rng(413676);ct=collections.Counter()
def overlap():
    for P,pts in ((5,[0,1,1,3,4]),(7,[0,0,2,2,3,5,6])):
        for k,T in itertools.product((3,4,5),(Q(4,5),Q(5,4))):
            L=2*T
            bs=sorted({Q(0),Q(P),*[(Q(x)+t)%P for x in pts for t in (T,-T)]})
            red=collections.Counter()
            for a in pts:
                others=[p+v*P for p in pts for v in (-1,0,1) if abs(p+v*P-a)<L]
                for tup in itertools.product(others,repeat=k-1):
                    ds=tuple(t-a for t in tup);diam=max((0,)+ds)-min((0,)+ds)
                    if diam<L:red[ds]+=Q(1,P)
            expect={ds:val* (1-Q(max((0,)+ds)-min((0,)+ds))/L) for ds,val in red.items()}
            for K in (1,2,10):
                lo=collections.Counter();hi=collections.Counter()
                for l,r in zip(bs,bs[1:]):
                    o=(l+r)/2;x=[p+v*P for p in pts for v in (-1,0,1) if -T<=p+v*P-o<T]
                    d=lo if len(x)<=K else hi
                    for a in x:
                        for vals in itertools.product(x,repeat=k-1):d[tuple(t-a for t in vals)]+=(r-l)/(P*L)
                assert set(expect)==set(lo)|set(hi)
                for ds,t in expect.items():assert lo[ds]+hi[ds]==t;ct['exact_tapered_higher_local_tails']+=1
def part():
    def patterns(k):
        old=[(0,)]
        for t in range(1,k):
            old=[w+(j,) for w in old for j in range(max(w)+2)]
        return old
    for occ in ([0,0,1,3,5],[0,2,2,2,4,7]):
        for k in (3,4,5):
            direct=collections.Counter()
            for ii in itertools.product(range(len(occ)),repeat=k):
                direct[tuple(occ[t]-occ[ii[0]] for t in ii[1:])]+=1
            by=collections.Counter();fac=collections.Counter()
            for pat in patterns(k):
                j=max(pat)+1
                for labs in itertools.permutations(range(len(occ)),j):
                    ii=[labs[m] for m in pat];r=tuple(occ[t]-occ[ii[0]] for t in ii[1:])
                    by[r]+=1
                    if j==k:fac[r]+=1
                    ct['occurrence_partition_pushforward_tuples']+=1
            assert by==direct and any(0 in r and v>0 for r,v in fac.items())
def mixes():
    # FULL uniform common shift of all planted locations (not one shift per slot).
    for P,k in itertools.product((11,13,17,19),(3,4,5,6)):
        bulk=np.array([1+(i%5==1) for i in range(P)],np.int64)
        plant=np.zeros(P,dtype=np.int64);plant[[0,1,3]]=rng.integers(1,5,3)
        for t in range(4):
            d=rng.integers(-2,3,k);base=np.ones(P,dtype=np.int64)
            for mask in range(1,2**k-1):
                vb=base.copy();vp=base.copy();l=0
                for z,off in enumerate(d):
                    if (mask>>z)&1:vp*=np.roll(plant,-off);l+=1
                    else:vb*=np.roll(bulk,-off)
                exact=sum(int(vb@np.roll(vp,a)) for a in range(P))
                assert exact==int(sum(vb))*int(sum(vp))
                assert l<k and k-l>0;ct['all_translated_mixed_slot_factorizations']+=1
    # Positive integer multiplicity clouds isolated from other sources: pure order k survives,
    # lower orders vanish and every strictly higher power diverges.
    for k,j in itertools.product(range(3,10),range(1,12)):
        for exponent in (1,2,3,6,12):
            b=41**exponent;P=b**k;u=3*b
            moment=Q(u**j,P);val=Q(3**j)*Q(b)**(j-k)
            assert moment==val and (moment<Q(3**j) if j<k else moment>Q(3**j) if j>k else moment==Q(3**j))
            ct['exact_tower_first_missing_order_moments']+=1
def schur():
    for a in itertools.product(range(13),repeat=3):
        x,y,z=a;sortedx=sorted(a,reverse=True);u,v,w=sortedx
        sym=sum(x*x*y for x,y,_ in itertools.permutations(a))
        s=sum(x*(x-y)*(x-z) for x,y,z in [(x,y,z),(y,z,x),(z,x,y)])
        assert s==x**3+y**3+z**3-sym+3*x*y*z==(u-v)**2*(u+v-w)+w*(u-w)*(v-w)>=0
        assert sym-6*x*y*z==sum(u*(v-w)**2 for u,v,w in [(x,y,z),(y,z,x),(z,x,y)])>=0
        A=Q(x**3+y**3+z**3,3);B=Q(sym,6);C=Q(x*y*z)
        rays=[A-2*B+C,B-C,C]
        assert min(rays)>=0 and rays[0]+2*rays[1]+rays[2]==A and rays[1]+rays[2]==B
        ct['exact_general_Schur_and_three_ray_cubics']+=1
    T=np.empty((3,3,3),dtype=object)
    for i,j,k in itertools.product(range(3),repeat=3):
        T[i,j,k]={1:Q(7,5),2:Q(1),3:Q(1,2)}[len({i,j,k})]
    assert Q(T[0,0,0])-2*T[0,0,1]+T[0,1,2]==-Q(1,10)
    factors=[(Q(1),[Q(1),Q(1),Q(1,2)]),(Q(1,3),[Q(1),Q(0),Q(3,2)]),(Q(1,15),[Q(1),Q(0),Q(0)])]
    for coeff in itertools.product(range(4),repeat=3):
        expect=sum(t*T[j] for j,t in enumerate(coeff))
        rr=np.zeros((3,3),dtype=object)
        for axis,weight in enumerate(coeff):
            order=[axis]+[i for i in range(3) if i!=axis]
            for a,vec in factors:
                p=np.zeros(3,dtype=object);p[order]=vec;rr+=weight*a*np.outer(p,p)
                ct['exact_positive_matrix_slice_Gram_factors']+=1
        assert np.all(rr==expect)
    # Check all projective labels of a q-site local k-factor read by an empirical motif repeated over periods.
    for q,k in itertools.product((2,3,4,5),(3,4)):
        v=rng.integers(0,4,q)
        for K in (3,6):
            V=np.tile(v,2*K+1);n=len(V)
            for labels in itertools.product(range(q),repeat=k-1):
                ds=(0,)+labels;last=max(ds)
                got=sum(np.prod([V[a+c] for c in ds],dtype=np.int64) for a in range(n-last))
                ideal=sum(np.prod([v[(a+c)%q] for c in ds],dtype=np.int64) for a in range(q))
                assert (2*K+1)*int(ideal)-last*int(max(v))**k<=got<=(2*K+1)*int(ideal)
                ct['periodic_tensor_complete_lag_motifs']+=1
def bispec():
    maxr=0.;false=0
    for N in (5,9,13,41):
        for trial in range(5):
            R=4;z=rng.normal(size=R+1)+1j*rng.normal(size=R+1);z/=np.linalg.norm(z)
            x=rng.uniform(0,N,N)
            if trial==1:x[:N//3]=x[0]
            if trial==2:x=np.arange(N,dtype=float)
            if N==41 and trial==4:x=N*np.repeat(np.arange(5)/5,[9,8,8,8,8])
            offs=np.array([0,1,2]);theta=(np.arange(127)+.21)/127*N
            w=x[:,None,None]-offs[None,:,None]-theta[None,None,:]
            # Nonnegative positive trigonometric polynomial, complex asymmetric Fourier coefficients.
            f=abs(sum(z[j]*np.exp(2j*np.pi*j*w/N) for j in range(R+1)))**2/N
            Y=f.sum(axis=0);p={h:np.mean(np.exp(2j*np.pi*h*x/N)) for h in range(-R,R+1)}
            fhat={h:sum(z[a]*z[b].conjugate() for a,b in itertools.product(range(R+1),repeat=2) if a-b==h) for h in p}
            tri=np.empty((3,3,3));wrong=np.empty_like(tri)
            for i,j,l in itertools.product(range(3),repeat=3):
                direct=np.mean(Y[i]*Y[j]*Y[l]);vv=ww=0j
                for h,n in itertools.product(p,repeat=2):
                    s=-h-n
                    if s not in p:continue
                    a=p[h]*p[n]*p[s]*fhat[h]*fhat[n]*fhat[s]
                    e=np.exp(-2j*np.pi*(h*(i-l)+n*(j-l))/N)
                    vv+=a*e;ww+=a*e.conjugate()
                    ct['zero_sum_bispectral_terms_including_origin']+=1
                assert abs(vv-direct)<2e-12 and abs(vv.imag)<1e-12
                false+=abs(ww-direct)>1e-5;maxr=max(maxr,abs(vv-direct));tri[i,j,l]=vv.real;wrong[i,j,l]=ww.real
                ct['complete_common_origin_bispectral_readings']+=1
            A=sum(tri[i,i,i] for i in range(3));B=sum(tri[i,i,j] for i,j in itertools.permutations(range(3),2));C=tri[0,1,2]
            Ys=sum(Y[i]*(Y[i]-Y[j])*(Y[i]-Y[l]) for i,j,l in ((0,1,2),(1,2,0),(2,0,1)))
            assert min(Ys)>-1e-12 and abs(np.mean(Ys)-(A-B+3*C))<2e-12
    assert false>80
    return maxr,false
def main():
    overlap();part();mixes();schur();e,f=bispec()
    print(json.dumps({'status':'PASS','finite_counts':dict(sorted(ct.items())),'three_site_obstruction':'-1/10','all_positive_slices_CP':True,'wrong_bispectrum_orientation_countercontrols':int(f),'max_finite_bispectral_identity_error':float(f'{e:.3g}'),'scope':'Finite algebra and countermodels; no literal limiting kth correlation law is inferred.'},indent=2,sort_keys=True))
if __name__=='__main__':main()
