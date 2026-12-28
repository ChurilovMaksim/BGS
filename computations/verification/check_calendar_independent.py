if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Independent checks of relative-offset CHARACTER on actual tensor conjugation
geometry, all-power projected loss, and exact nonbinary shifted/seamed histories.
Not a simulation of the asymptotic native gap.
"""
from itertools import product
from math import factorial, prod
import numpy as np


def observations(n):
    # A fully coupled unitary on each shore, with rational real Householder form.
    v=np.arange(1,n+1,dtype=float);U=np.eye(n)-2*np.outer(v,v)/(v@v);W=np.kron(U,U)
    coords=list(product(range(n),repeat=2));labels=np.array([(z[0]-z[1])%n for z in coords]);D=np.diag(np.exp(2j*np.pi*labels/n))
    diff=(labels[:,None]-labels[None,:])%n;masks=[diff==a for a in range(n)]
    rng=np.random.default_rng(20261230+n);count=0
    def ad(A,X):return A@X@A.conj().T
    def norm(X):return np.linalg.norm(X,'fro')
    for a,b,c in product(range(n),repeat=3):
        X=(rng.normal(size=(n*n,n*n))+1j*rng.normal(size=(n*n,n*n)))*masks[a];X/=norm(X)
        Vx=ad(W,X);Y1=Vx*masks[b];V1=ad(W,Y1);Y2=V1*masks[c]
        loss=norm(Vx-Y1)**2+norm(V1-Y2)**2
        assert abs(1-norm(Y2)**2-loss)<2e-13
        for j,t in enumerate((a,b,c)):
            Wj=np.linalg.matrix_power(W,j)
            for k in range(-n,n+1):
                Dj=Wj.conj().T@np.linalg.matrix_power(D,k)@Wj
                err=norm(ad(Dj,X)-np.exp(2j*np.pi*k*t/n)*X)**2
                assert err<=8*loss+2e-12
                if j==0:assert err<2e-26
                count+=1
    return count


def parts(n):
    def go(t,blocks):
        if t==n:yield tuple(tuple(x) for x in blocks);return
        for x in blocks:
            x.append(t);yield from go(t+1,blocks);x.pop()
        blocks.append([t]);yield from go(t+1,blocks);blocks.pop()
    return list(go(0,[]))


def histories():
    # 3 labels; as the common rational denominator cancels we compute exact
    # integer numerators under one fixed chronological seam convention.
    q=3*np.eye(3,dtype=np.int64)-2*np.ones((3,3),dtype=np.int64)
    ps=[np.diag([int(i==j) for i in range(3)]) for j in range(3)]
    d=2;words=list(product(range(3),repeat=d));ops=[]
    for w in words:
        A=np.eye(3,dtype=np.int64)
        for z in w:A=ps[z]@q@A
        ops.append(A)
    count=0;direct_mask=0;kk=np.kron(q,q)
    for a in words:
        shift=[words.index(tuple((x+y)%3 for x,y in zip(w,a))) for w in words]
        K=sum((np.kron(ops[i],ops[shift[i]]) for i in range(len(words))),np.zeros((9,9),dtype=np.int64));P=np.eye(9,dtype=np.int64)
        for s in a:
            M=sum((np.kron(ps[j],ps[(j+s)%3]) for j in range(3)),np.zeros((9,9),dtype=np.int64));P=M@kk@P
        assert np.array_equal(K,P);count+=1
        for k in (3,4):
            partition=parts(k);mu=[prod((-1)**(len(B)-1)*factorial(len(B)-1) for B in pi) for pi in partition]
            # Arbitrary deterministic free seam gates with same denominator per slot.
            seam=[np.linalg.matrix_power(q,1+(i%2)) for i in range(k)]
            for u,v in ((0,k-1),(1,0),(k-1,1)):
                rows=[]
                for data in product(range(len(words)),repeat=k):
                    if data[v]!=shift[data[u]]:continue
                    A=np.eye(3,dtype=np.int64)
                    for i,w in enumerate(data):A=seam[i]@ops[w]@A
                    rows.append((data,int(np.trace(A))))
                desired=sum(x for data,x in rows if len(set(data))==k)
                mob=sum(m*sum(x for data,x in rows if all(len({data[j] for j in B})==1 for B in pi)) for pi,m in zip(partition,mu))
                assert desired==mob;direct_mask+=1
    return count,direct_mask

print('independent actual tensor offset-character/all-powers controls:',sum(observations(n) for n in (3,5)))
print('exact nonbinary tensor-calendar and seamed arbitrary-pair Möbius controls:',histories())
