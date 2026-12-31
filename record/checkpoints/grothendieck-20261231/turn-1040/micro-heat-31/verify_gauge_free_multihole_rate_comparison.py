import itertools, math, functools, json
from fractions import Fraction as F
@functools.cache
def dim(lam):
    n=len(lam)
    return math.prod(F(lam[i]-lam[j]+j-i,j-i) for i in range(n) for j in range(i+1,n))
def branch(lam):
    ans={}
    for mu in itertools.product(*(range(lam[j+1],lam[j]+1) for j in range(len(lam)-1))):
        w=sum(lam)-sum(mu)
        ans[w]=ans.get(w,0)+dim(mu)/dim(lam)
    return ans
gt=multi=negative_terms=wrong=0
for N in range(2,8):
    S=set(range(N));c=F(N-1,2)
    for A in itertools.combinations(range(-3,N+3),N):
        if sum(A)!=sum(S): continue
        H=S-set(A); L=[v for v in A if v<0]; U=[u for u in A if u>=N]
        lam=tuple(a-j for j,a in reversed(list(enumerate(A))))
        w=branch(lam)
        absw=sum(abs(k)*v for k,v in w.items())
        ew2=sum(k*k*v for k,v in w.items())
        ew4=sum(k**4*v for k,v in w.items())
        assert sum(w.values())==1 and sum(k*v for k,v in w.items())==0
        terms=[F(math.prod(i-v for i in H),math.prod(u-v for u in U)*math.prod(t-v for t in L if t!=v)) for v in L]
        assert absw==F(2,N)*sum(terms)
        negative_terms+=sum(t<0 for t in terms)
        q20=sum((v-c)**2 for v in S)
        D2=sum((v-c)**2 for v in A)-q20
        D4=sum((v-c)**4 for v in A)-sum((v-c)**4 for v in S)
        d2=N*(N+1); d4=d2*(N+2)*(N+3)
        assert ew2==D2/d2
        upper=(3*D2**2+6*D4)/d4
        cross=6*q20*D2*(F(d4,d2*d2)-1)/d4
        assert ew4==upper-cross and ew4<=upper
        if cross: wrong+=ew4!=upper+cross
        R=max(F(1),max(abs(v-c)/N for v in A))
        assert ew4<=(3*len(H)+12)*R**2*ew2
        assert absw**2*(3*len(H)+12)*R**2>=ew2**2
        assert absw<=ew2
        gt+=1; multi+=len(H)>2
print(json.dumps(dict(gt=gt,multihole=multi,negative_terms=negative_terms,wrong_cross_rejected=wrong,pass_all=True),indent=2))
