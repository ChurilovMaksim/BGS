"""Finite exact test of maximality and the paired-arc scalar tensor contractions."""
from itertools import product
from random import Random

P=211
N=2
K=pow(5,-1,P)
U=((3*K%P,4*K%P),(-4*K%P,3*K%P))
Ui=tuple(zip(*U))
I=((1,0),(0,1))
def matmul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))%P for c in zip(*b)) for r in a)
def pw(t):
    M=U if t>=0 else Ui
    a=I
    for _ in range(abs(t)):
        a=matmul(a,M)
    return a
def cycle(order):
    q=len(order); a=[None]*q
    for i,j in zip(order,order[1:]+order[:1]):
        a[i]=j
    return a
def spectrum(sx,sy,a,b):
    q=len(sx); pi=[None]*q; d=[None]*q
    for i in range(q):
        pi[sy[i]]=sx[i]
        d[sy[i]]=a[i]-b[i]
    seen=set();cycles=[]
    for i in range(q):
        if i in seen:continue
        j=i; acc=0
        while j not in seen:
            seen.add(j);acc+=d[j];j=pi[j]
        cycles.append(acc)
    return cycles
def direct(sx,sy,a,b):
    q=len(sx); X=list(map(pw,a)); Y=list(map(pw,b)); total=0
    for s in product(range(N), repeat=q):
        for r in product(range(N),repeat=q):
            ans=1
            for i in range(q):
                ans=ans*X[i][s[sx[i]]][r[i]]*Y[i][s[sy[i]]][r[i]]%P
            total+=ans
    return total*pow(pow(N,q,P),-1,P)%P
def main():
    rng=Random(961);checks=starts=ends=0
    for q in range(1,6):
        for _ in range(16):
            p=list(range(q));v=p.copy();rng.shuffle(p);rng.shuffle(v)
            sx,sy=cycle(p),cycle(v)
            a=[rng.randrange(2,7) for _ in range(q)];b=a.copy();rng.shuffle(b)
            if q>1 and b[0]>2:b[0]-=1;b[1]+=1
            vals=spectrum(sx,sy,a,b); expected=pow(pow(N,q,P),-1,P)
            for d in vals:
                M=pw(d);expected=expected*(M[0][0]+M[1][1])%P
            if direct(sx,sy,a,b)!=expected:
                raise ArithmeticError(('contraction',q,a,b))
            checks+=1
            for j in range(q):
                x=a.copy();y=b.copy(); x[sx.index(j)]-=1;y[sy.index(j)]-=1
                if spectrum(sx,sy,x,y)!=vals:raise ArithmeticError('start extension')
                starts+=1
                x=a.copy();y=b.copy();x[j]-=1;y[j]-=1
                if spectrum(sx,sy,x,y)!=vals:raise ArithmeticError('end extension')
                ends+=1
    print(f'exact paired-arc contractions: {checks} finite cases')
    print(f'exact start and end extensions: {starts}+{ends} clock checks')
if __name__=='__main__':
    main()
