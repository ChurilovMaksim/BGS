import itertools, json, math, random
from fractions import Fraction as Q
if not __debug__: raise RuntimeError('optimization disabled')
def req(c,m):
    if not c: raise RuntimeError(m)
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def mv(A,x):return [sum(A[i][k]*x[k] for k in range(2)) for i in range(2)]
def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return [[Q(A[1][1],d),Q(-A[0][1],d)],[Q(-A[1][0],d),Q(A[0][0],d)]]
def window(s,L,m):return {(s+j)%m for j in range(L)}
R=random.Random(247882)
L=[[3,-4],[-2,3]];Li=[[3,4],[2,3]];I=[[1,0],[0,1]]
res={'signed_closings':0,'max_inverse_row_sum':0.,'window_sets':0,'constrained_windows':0,'free_partition':0,'max_window_cover_ratio':0.}
for sign in (-1,1):
    P=I
    for r in range(1,81):
        P=mm(P,L if sign==1 else Li)
        A=[[P[i][j]-I[i][j] for j in range(2)] for i in range(2)];Ainv=inv(A)
        norm=max(sum(abs(c) for c in row) for row in Ainv);res['max_inverse_row_sum']=max(res['max_inverse_row_sum'],float(norm));req(norm<3,'uniform inverse bound')
        for _ in range(8):
            n=[R.randrange(-1000,1001),R.randrange(-1000,1001)];b=[Q(R.randrange(-100,101),10**8),Q(R.randrange(-100,101),10**8)]
            z=mv(Ainv,[n[i]+b[i] for i in range(2)]);corr=mv(Ainv,b);p=[z[i]-corr[i] for i in range(2)]
            req(mv(A,p)==n,'exact closing');req(max(abs(t) for t in corr)<=norm*max(abs(t) for t in b),'correction bound');res['signed_closings']+=1
for m in range(3,14):
    for L0 in range(1,m//2+1):
        ws=[window(i,L0,m) for i in range(m)]
        for bits in range(1,1<<m):
            starts={i for i in range(m) if bits>>i&1};todo=set(starts);chosen=[];used=set()
            while todo:
                i=min(todo);chosen.append(i);req(not (used&ws[i]),'disjoint windows');used |=ws[i]
                hit={j for j in todo if ws[j]&ws[i]};req(len(hit)<=2*L0-1,'conflict upper');todo-=hit
            req(len(chosen)*(2*L0-1)>=len(starts),'greedy lower')
            res['max_window_cover_ratio']=max(res['max_window_cover_ratio'],len(starts)/(len(chosen)*(2*L0-1)))
            res['window_sets']+=1;res['constrained_windows']+=len(chosen)
            # Cyclic free gaps from actual selected starts, not independently counted.
            order=sorted(chosen);free=set()
            for i,j in zip(order,order[1:]+order[:1]):
                gap=(j-i)%m if len(order)>1 else m
                req(gap>=L0,'cyclic disjoint')
                free |={(i+t)%m for t in range(L0,gap)}
            req(not (free&used) and free|used==set(range(m)),'all times partition')
            res['free_partition']+=1
print(json.dumps(res,sort_keys=True))
