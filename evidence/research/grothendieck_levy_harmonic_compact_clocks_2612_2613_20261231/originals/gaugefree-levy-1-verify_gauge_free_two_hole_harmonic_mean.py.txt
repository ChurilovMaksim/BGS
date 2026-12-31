import itertools, math, functools, json
from fractions import Fraction as F
@functools.cache
def dim(lam):
    n=len(lam)
    return math.prod(F(lam[i]-lam[j]+j-i,j-i) for i in range(n) for j in range(i+1,n))
def branch(lam):
    if len(lam)==1:return {lam[0]:F(1)}
    ans={}
    for mu in itertools.product(*(range(lam[j+1],lam[j]+1) for j in range(len(lam)-1))):
        w=sum(lam)-sum(mu)
        ans[w]=ans.get(w,0)+dim(mu)/dim(lam)
    return ans
gt=coeff=0; wrong=0
for N in range(2,9):
    for n in range(1,8):
        for d in range(1,N):
            M=n+d
            for i in range(N-d):
                if i+M<N or i>=n: continue
                A=sorted((set(range(N))-{i,i+d})|{i+M,i-n})
                lam=tuple(a-j for j,a in reversed(list(enumerate(A))))
                assert sum(lam)==0
                w=branch(lam)
                assert sum(w.values())==1 and sum(k*v for k,v in w.items())==0
                expect=F(2*M*n,N*(M+n))
                assert sum(abs(k)*v for k,v in w.items())==expect; gt+=1
                D=n-i; v=i-n
                signed=math.prod(v-b for b in A if b!=v)
                c=F(math.factorial(N-1)*(-1)**(N+1)*math.comb(N+D-1,D-1),signed)
                assert 2*c==expect; coeff+=1
                assert expect<=F(2*n,N)
                wrong+=expect!=F(2*M*n,N*(M+n+1))
print(json.dumps(dict(gt=gt,alternant=coeff,wrong_denominator_rejected=wrong,pass_all=True),indent=2))
