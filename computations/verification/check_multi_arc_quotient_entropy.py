"""Exact all-divisor time-drop closure and seam-safe trim controls; not a simulation of native phases."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import deque,Counter
from itertools import product
import json
L=(3,-4,-2,3);I=(1,0,0,1)
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def mul(M,x):return(M[0]*x[0]+M[1]*x[1],M[2]*x[0]+M[3]*x[1])
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def cen(x,D):return tuple((a+D//2)%D-D//2 for a in x)
P=[I]
for j in range(24):P.append(mm(P[-1],L))
A=[(v[0]-1,v[1],v[2],v[3]-1) for v in P];adj=[(d,-b,-c,a) for a,b,c,d in A];Dg=[abs(a*d-b*c) for a,b,c,d in A]
def chart(x,D,m):
    p=cen(x,D);w=[];ds=[]
    for _ in range(m):
        w.append(p);raw=mul(L,p);p=cen(raw,D);t=sub(p,raw);assert t[0]%D==t[1]%D==0;ds.append((t[0]//D,t[1]//D))
    assert p==w[0];return w,ds
closures=seams=fiber=ambiguous=0
for m in range(2,7):
    D=Dg[m];s=lambda x:((x[0])%D,(x[1])%D);cols=[adj[m][::2],adj[m][1::2]];pts={(0,0)};qq=deque(pts)
    while qq:
        x=qq.popleft()
        for c in cols:
            y=s(add(x,c));
            if y not in pts:pts.add(y);qq.append(y)
    assert len(pts)==D
    for g in range(1,m):
        if m%g:continue
        k=m//g;closures_by_key={};obs_n=Counter();M=tuple(sum(P[t*g][i] for t in range(k)) for i in range(4));assert M[0]*M[3]-M[1]*M[2]>0 and mm(A[g],M)==A[m]
        for x in pts:
            p=cen(x,D);vD=mul(A[m],p);v=(vD[0]//D,vD[1]//D);v2=mul(adj[g],v);zero=all(z%Dg[g]==0 for z in v2);px=mul(M,p);assert zero==all(z%D==0 for z in px)
            if not zero:continue
            full,digits=chart(x,D,m);n=(sum(full[t*g][0] for t in range(k)),sum(full[t*g][1] for t in range(k)));assert n[0]%D==n[1]%D==0;n=(n[0]//D,n[1]//D);assert all(2*abs(z)<=k for z in n)
            obs=tuple(digits[:(k-1)*g]);w=(0,0);wsum=(0,0)
            for i,di in enumerate(obs,1):
                w=add(mul(L,w),di)
                if i%g==0:wsum=add(wsum,w)
            assert px==(D*(n[0]-wsum[0]),D*(n[1]-wsum[1]))
            key=obs,n;assert key not in closures_by_key;closures_by_key[key]=x;obs_n[obs]+=1;closures+=1
            if -D//2 in p:seams+=1
        assert max(obs_n.values())<=(k+1)**2;ambiguous+=sum(z>1 for z in obs_n.values());fiber+=len(closures_by_key)
# Worst-case active masks, no probabilistic independence, including tied maximum blocks and rotations.
time_masks=0
for m in range(2,15):
    for g in range(1,m):
        if m%g:continue
        k=m//g
        for bits in product((0,1),repeat=m):
            sizes=[sum(bits[j*g:(j+1)*g]) for j in range(k)];idx=sizes.index(max(sizes));qcyc=sum(bits[j]!=bits[j-1] for j in range(m))//2
            seq=(bits[(idx+1)*g:]+bits[:(idx+1)*g])[:(k-1)*g];assert k*sum(seq)<=(k-1)*sum(bits)
            parts=sum(seq[j] and (j==0 or not seq[j-1]) for j in range(len(seq)));assert parts<=qcyc+1;time_masks+=1
# Real, exactly centered binary torus words giving long common free intervals; compare true difference digits after two-edge trim.
checks=trims=0
for m in range(9,17):
    D=Dg[m];K=4;B=m-K;seeds=[]
    for tail in product((0,1),repeat=K):
        word=(0,)*B+tail;z=(0,0)
        for t in word:z=add(mul(L,z),(t,-t))
        # (L^m-I)p0=-z, det(L^m-I)=-D for m>0.
        seeds.append(cen(mul(adj[m],z),D));assert [x[0] for x in chart(seeds[-1],D,m)[1]]==list(word)
    for a in seeds:
        for b in seeds:
            pa,da=chart(a,D,m);pb,db=chart(b,D,m);pd,dd=chart(sub(a,b),D,m)
            for j in range(2,B-2):
                assert sub(pa[j],pb[j])==pd[j] and sub(pa[j+1],pb[j+1])==pd[j+1] and dd[j]==(0,0);trims+=1
            checks+=1
assert seams and closures and time_masks and trims
print(json.dumps(dict(status='pass',exact_quotient_kernel_closures=closures,exact_unique_word_integer_sum_reconstructions=fiber,half_open_seam_starts=seams,different_integer_sums_for_same_observed_words=ambiguous,cyclic_all_divisor_budget_masks=time_masks,exact_common_zero_word_pairs=checks,actual_safe_difference_edges=trims,quantum_asymptotic_simulated=False),sort_keys=True))
