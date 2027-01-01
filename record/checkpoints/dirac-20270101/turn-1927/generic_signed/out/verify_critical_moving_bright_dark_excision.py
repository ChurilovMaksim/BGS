"""Exact cyclic colored paths and independent sharp hard-clock rank tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import json,math,numpy as np

def main():
    n=3; I=np.array([[F(i==j) for j in range(n)] for i in range(n)],dtype=object);O=I*0
    def reflection(xs):
        x=np.array([F(z) for z in xs]);return I-F(2,1)*np.outer(x,x)/(x@x)
    W=reflection([1,2,3])@reflection([2,3,-1]);assert np.array_equal(W.T@W,I)
    powers=rootcounts=records=staticbins=0
    for moving in (False,True):
      for m in range(1,7):
        p=[];b=[];e=[];q=[]
        for t in range(m):
            v=t%n if moving else 0;xs=[i for i in range(n) if i!=v];P=np.diag([F(i in xs) for i in range(n)])
            u=np.array([F(1 if i in xs else 0) for i in range(n)]);R=np.outer(u,u)/(u@u);E=P-R;Q=I-P
            assert np.array_equal(R@R,R) and np.array_equal(E@R,O) and np.array_equal(E+R+Q,I)
            p.append(P);b.append(R);e.append(E);q.append(Q)
        blocks={}
        for s in range(m):
          C=p[s]
          for gap in range(1,m+1):
            t=(s+gap)%m;C=W@C;blocks[s,gap]=p[t]@C;C=q[t]@C;powers+=1
        direct=F(0);colored={}
        for ty in product(range(3),repeat=m):
          tr=I
          for t,c in enumerate(ty):tr=(q[t],e[t],b[t])[c]@W@tr
          a=np.trace(tr);direct+=a;records+=1
          kD=ty.count(1);kB=ty.count(2);k=kD+kB;colored[kD,kB]=colored.get((kD,kB),F(0))+a
          if not k:continue
          roots=[t for t in range(m) if ty[t]];rooted=F(0)
          for s in roots:
            h=[(t-s)%m for t in roots];h=sorted(h);h.append(m);C=p[s]
            for i,j in zip(h,h[1:]):
                t=(s+j)%m;Z=(e[t],b[t])[ty[t]-1];C=Z@blocks[(s+i)%m,j-i]@C
            r=np.trace(C);assert r==a;rooted+=r;rootcounts+=1
          assert rooted/k==a
        assert direct==np.trace(np.linalg.matrix_power(W,m))
        if not moving:
            # Static compressed polynomial: no-bright original equals explicit compression into Q+E.
            for u in (F(-1),F(1,2),F(1)):
                z=sum(v*u**kd for (kd,kb),v in colored.items() if not kb)
                rhs=np.trace(np.linalg.matrix_power((q[0]+u*e[0])@W,m))
                assert z==rhs;staticbins+=1
    # The critical moving selection bound, tested with truly complex nonstationary blocks.
    rng=np.random.default_rng(20270101);svchecks=0
    for n in (6,9,16):
      for tlen in (3,5,7):
       for _ in range(8):
        X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,_=np.linalg.qr(X);rank=min(n//2,4);ids=[sorted(rng.choice(n,rank,False)) for i in range(tlen+1)]
        ps=[np.diag([int(j in s) for j in range(n)]) for s in ids];qs=[np.eye(n)-p for p in ps];Bs=[];outs=[];delta=.25
        for s in range(tlen):
            V=ps[s]
            for a in range(s+1,tlen+1):
                V=U@V
                if a==tlen:B=ps[a]@V;Bs.append(B);x,y,z=np.linalg.svd(B);outs.extend(x[:,y>delta].T)
                V=qs[a]@V
        if outs:
            F0=np.array(outs).T;Q0,sig,_=np.linalg.svd(F0,full_matrices=False);G=Q0[:,sig>1e-10];R=G@G.conj().T
        else:G=np.empty((n,0));R=np.zeros((n,n))
        P=ps[-1];E=P-R
        assert G.shape[1]<=sum(np.linalg.norm(B,'fro')**2/delta**2 for B in Bs)+1e-10
        for B in Bs:assert np.linalg.norm(E@B,2)<=delta+1e-12;svchecks+=1
    # Full complementary trace-log/Parseval including nonnormal contractive compressions.
    ranktests=0;worstratio=0.;offdiag=0
    for n in (3,5,9,16):
      for b in range(1,n):
        for a in range(5):
            V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            if a%2:V=V@np.diag(rng.uniform(.25,.999,size=n))
            C=V[b:,b:];lm=np.linalg.eigvals(V);ln=np.linalg.eigvals(C);ts=np.arange(1,501)[:,None]
            d=(np.sum(lm[None,:]**ts,axis=1)-np.sum(ln[None,:]**ts,axis=1))/ts[:,0]
            val=np.sum(abs(d)**2);assert val<=math.pi**2*b*b/6+1e-10
            worst=val/(math.pi**2*b*b/6);worstratio=max(worst,worstratio)
            offdiag+=int(np.linalg.norm(C.conj().T@C-C@C.conj().T)>1e-4);ranktests+=1
    assert offdiag>ranktests//3
    # Exact rational complementary traces in the deletion of b repeated phases; approach the sharp constant.
    for b in (1,2,5,11):
       vals=sum((F(b,j)**2 for j in range(1,100)),F(0));assert F(8,5)*b*b<vals<F(5,3)*b*b
    print(json.dumps({'exact_original_moving_typed_records':records,'exact_rooted_descriptions':rootcounts,'first_arrival_blocks':powers,'exact_static_no_bright_polynomial_values':staticbins,'selected_singular_direction_checks':svchecks,'rank_deletion_clock_energy_tests':ranktests,'nonnormal_compressions':offdiag,'max_partial_sharp_ratio':worstratio},indent=2,sort_keys=True))
if __name__=='__main__':main()
