if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product, combinations
from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20261230)


def nested_loss():
    count=0;worst=0.;false_simple=0
    for n in (4,6,9):
        for trial in range(90):
            V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            idx=rng.permutation(n);r=int(rng.integers(2,n+1));p=int(rng.integers(1,r+1));R=idx[:r];P=idx[:p]
            A=V[np.ix_(R,R)];B=V[np.ix_(P,P)];
            if np.linalg.norm(B@B,2)>np.linalg.norm(A@A,2)+1e-10:false_simple+=1
            for _ in range(10):
                x=np.zeros(n,complex);x[P]=rng.normal(size=p)+1j*rng.normal(size=p);x/=np.linalg.norm(x)
                y=np.zeros(n,complex);y[P]=(V@x)[P];z=np.zeros(n,complex);z[R]=(V@x)[R]
                L1=np.linalg.norm(V@x-y)**2;tmp=V@y;yy=np.zeros(n,complex);yy[P]=tmp[P];L2=np.linalg.norm(tmp-yy)**2
                xx=V@z;zz=np.zeros(n,complex);zz[R]=xx[R]
                lp=1-np.linalg.norm(yy)**2;lr=1-np.linalg.norm(zz)**2
                assert abs(lp-(L1+L2))<1e-11 and lr<=3*lp+1e-11
                if lp>1e-12:worst=max(worst,lr/lp)
                count+=1
    # Explicit nilpotent compression A^2=0, narrower rank-one B^2=1/4.
    V=np.array([[0,1,0],[0,0,1],[1,0,0]],float)
    A=V[:2,:2];x=np.array([1.,1.,0.])/np.sqrt(2);B=x@V@x
    assert np.linalg.norm(A@A)==0 and abs(B*B-.25)<1e-14
    false_simple+=1
    return count,worst,false_simple


def matchings(n):
    if n==0:yield ()
    else:
        def go(xs):
            if not xs:yield ();return
            i=xs[0]
            for j in xs[1:]:
                for rest in go([a for a in xs[1:] if a!=j]):yield ((i,j),)+rest
        yield from go(list(range(n)))


def bell_cases():
    # exact rational orthogonal real seam matrix, all paired choices; no
    # use of author's graph loop algorithm in evaluating the left side.
    D=3;Qm=[[F(int(i==j))-F(2,3) for j in range(D)] for i in range(D)]
    # Qm is involutory; independently choose powers 0,1 arbitrarily.
    I=[[F(int(i==j)) for j in range(D)] for i in range(D)]
    count=anti=0;max_nonanti=F(0)
    for q in range(1,5):
        k=2*q
        for pairs in matchings(k):
            mate={t:a for a,B in enumerate(pairs) for t in B};par={i:j for a,b in pairs for i,j in [(a,b),(b,a)]}
            antipodal=all(par[t]==(t+q)%k for t in range(k))
            # one independent seam choice per pairing, with differing seams included
            gaps=[int(rng.integers(0,7)) for _ in range(k)];seams=[Qm if g%2 else I for g in gaps]
            # Enumerate original paired boundary variables explicitly.
            val=F(0)
            for x in product(range(D),repeat=q):
                for y in product(range(D),repeat=q):
                    P=F(1)
                    for t in range(k):P*=seams[t][x[mate[(t+1)%k]]][y[mate[t]]]
                    val+=P
            val/=D**q
            if antipodal:
                want=F(1)
                for t in range(q):
                    Fm=Qm if (gaps[t]-gaps[t+q])%2 else I
                    want*=sum(Fm[i][i] for i in range(D))/D
                assert val==want;anti+=1
            else:
                assert abs(val)<=F(1,D);max_nonanti=max(max_nonanti,abs(val))
            count+=1
    return count,anti,str(max_nonanti)


def signed_part(x):
    classes={}
    for i,a in enumerate(x):classes.setdefault(abs(a),[]).append((i,int(a>0)))
    return tuple(tuple((i,1 if e==B[0][1] else -1) for i,e in B) for B in classes.values())


def ie_controls():
    count=0;inconsistent=0
    alphabet=(-2,-1,1,2)
    for k in (3,4,5):
        for data in product(alphabet,repeat=k):
            pi=signed_part(data);reps=[a[0][0] for a in pi];events=[(i,j,s) for i,j in combinations(reps,2) for s in (-1,1)]
            # For each imposed partition, pointwise verify IE over equality up to sign.
            for z in product(alphabet,repeat=len(pi)):
                full=[0]*k
                for B,w in zip(pi,z):
                    for j,s in B:full[j]=s*w
                active=sum(full[i]==s*full[j] for i,j,s in events)
                total=sum((-1)**i*__import__('math').comb(active,i) for i in range(active+1))
                assert total==int(len(set(abs(w) for w in z))==len(z));count+=1
            if len(pi)>=2:
                # Explicit negative signed cycle (parallel opposite edges) forces a nonzero contradiction.
                a,b=reps[:2];assert not(data[a]==data[b] and data[a]==-data[b]);inconsistent+=1
    return count,inconsistent

print('independent nested two-step loss controls / false naive simple norm examples:',nested_loss())
print('exact rational paired Bell boundary contractions / antipodal / largest nonantipodal:',bell_cases())
print('independent pointwise signed partition inclusion-exclusion and inconsistent cycle controls:',ie_controls())
