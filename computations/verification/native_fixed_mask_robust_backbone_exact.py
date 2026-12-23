"""Finite exact strict-suffix and fixed-mask displacement checks."""
from itertools import permutations

def ck(p,tag):
    if not p:raise ArithmeticError(tag)
def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def sub(A,B):return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]
def R(order):
    k=len(order);out=[[0]*k for _ in range(k)]
    for i,j in zip(order,order[1:]+order[:1]):out[j][i]=1
    return out
def G(order):
    k=len(order);p={x:i for i,x in enumerate(order)}
    return [[int(p[j]>p[i]) for j in range(k)] for i in range(k)]
cnt=0
for k in range(2,8):
    a=tuple(range(k));A=R(a);I=[[int(i==j) for j in range(k)] for i in range(k)]
    for tail in permutations(range(1,k)):
        b=(0,)+tail;B=R(b)
        ck(mm(mm(sub(A,I),sub(G(a),G(b))),sub(B,I))==sub(B,A),'strict suffix predecessor identity')
        cnt+=1
print('PASS: strict suffix rank identities',cnt)

# Concrete periodic robust mask, exact integer placement at one representative
# rounded-free model. The uniform asymptotic rounding proof is analytic.
r=90000;period=90;free=36;order=[];isfree=[False]*r;disp={};matched=[]
for z in range(0,r,period):
    for i in range(z,z+free):isfree[i]=True
    order.extend(range(z,z+free))
    for j in range(z+free,z+period,9):
        matched.extend(range(j,j+9))
        pat=(8,7,6,5,4,3,2,1,0) if ((j-z)//9)%2==0 else (7,6,5,4,3,2,1,0,8)
        out=[j+x for x in pat]
        for k2,x in enumerate(out):disp[x]=j+k2-x
        ck(len({disp[x] for x in out})==9,'distinct within-group displacements')
        order.extend(out)
lowmatched=[x for x in order if not isfree[x]]
succ={x:y for x,y in zip(matched,matched[1:]+matched[:1])}
ck(all(succ[x]!=y for x,y in zip(lowmatched,lowmatched[1:]+lowmatched[:1])),'compressed derangement')
def maxwindow(a,L):
    aa=a+a; t=sum(aa[:L]);ans=t
    for i in range(1,len(a)):
        t+=aa[i+L-1]-aa[i-1];ans=max(ans,t)
    return ans
L=7*r//100;fmax=maxwindow([int(x) for x in isfree],L)
md=max(maxwindow([int(not isfree[x] and disp[x]==d) for x in range(r)],L) for d in set(disp.values()))
ck(L-2*fmax-md>=7*r//1000,'long-window both-matched nonloops')
fwhole=sum(isfree);mwhole=max(sum(x==d for x in disp.values()) for d in set(disp.values()))
ck(r-2*fwhole-mwhole>r//10,'whole-rotation both-matched nonloops')
print('PASS: periodic free-mask displacement bounds',L-2*fmax-md,r-2*fwhole-mwhole)
