from fractions import Fraction as Q
import random,json
def need(test):
    if not test: raise RuntimeError('failed')
rng=random.Random(741)
checks=0
for N in range(2,30):
    for _ in range(100):
        r=rng.randint(1,N)
        # Generate feasible noninteger solution with d oscillation small enough.
        n=[1]*N
        d=[Q(rng.randrange(100),100)+rng.randrange(r) for i in range(N)]
        if any(abs(d[i]-d[i-1])>1 for i in range(N)): continue
        y=[n[i]+d[i-1]-d[i] for i in range(N)]
        cuts=sorted({Q(0),Q(1)}|{1-(x%1) for x in d})
        Ey=[Q(0)]*N; Evar=[Q(0)]*N
        for a,b in zip(cuts[:-1],cuts[1:]):
            t=(a+b)/2
            D=[(x+t)//1 for x in d]
            Y=[n[i]+D[i-1]-D[i] for i in range(N)]
            need(all(0<=v<=r for v in D) and min(Y)>=0 and sum(Y)==N)
            for i,z in enumerate(Y):
                need(z in (y[i]//1,-((-y[i])//1)))
                Ey[i]+=(b-a)*z; Evar[i]+=(b-a)*(z-y[i])**2
                checks+=1
        need(Ey==y and all(Evar[i]<=abs(y[i]-1) for i in range(N)))
print(json.dumps({'exact_common_shift_rounded_marginals':checks}))
