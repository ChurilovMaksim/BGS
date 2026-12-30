#!/usr/bin/env python3
"""Independent exact-arithmetic controls for unmeasured adaptive register escape."""
import sys
if sys.flags.optimize: raise SystemExit("refusing optimized Python")
from fractions import Fraction as Q
import itertools as it, json, math

def ck(p,m):
    if not p:raise RuntimeError(m)
def V(p,j):
    if not j:return 999999
    v=0
    while j%p==0:v+=1;j//=p
    return v
def cycles():
    out=[];rankchecks=0
    for n in [1,2,3]:
        N=41**n; T=5*41**(n-1)
        root=17
        for e in range(2,n+1):root=(root-(root*root-2)*pow(2*root,-1,41**e))%(41**e)
        g=(3+2*root)%N
        ck(root*root%N==2 and pow(g,T,N)==1,"Hensel lift")
        lens={};seen=set()
        for x in range(N):
            if x in seen:continue
            u=x;l=0
            while u not in seen:
                seen.add(u);u=g*u%N;l+=1
            ck(u==x,"closed cycle");lens[l]=lens.get(l,0)+1
        ck(lens=={1:1,**{5*41**i:8 for i in range(n)}},"cycle shells")
        d=[sum(c for l,c in lens.items() if s%(T//l)==0) for s in range(T)]
        ds=[8*(1+min(V(41,s),n-1))+(s==0) for s in range(T)]
        ck(d==ds and sum(d)==N,"tooth multiplicity")
        ck(sum(z*z for z in d)==(42*N-37)//5,"sum of rank squares")
        for k in range(2,8):
            exact=sum(x**k for x in d)
            grouped=sum((T//(41**j)-T//(41**(j+1)))*(8*(j+1))**k for j in range(n-1))+4*(8*n)**k+(8*n+1)**k
            ck(exact==grouped,"rank power");rankchecks+=1
        out.append((N,len(lens),len(d),sum(x*x for x in d)))
    wsum=sum(16*max(Q(0),1-4*abs(Q(5*q,41)-Q(3,2)))**2 for q in range(11,15))
    ck(wsum==Q(35648,1681) and Q(8,3)*Q(42,5)==Q(112,5),"bare distinction")
    return out,rankchecks

def trans(A):return list(map(list,zip(*A)))
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def hh(v):
    s=sum(x*x for x in v)
    return [[Q(i==j)-Q(2*v[i]*v[j],s) for j in range(len(v))] for i in range(len(v))]
def actual_overlap_checks():
    refinement=tensor=adaptive=0
    for n in [3,4,5]:
        O=mul(hh(list(range(1,n+1))),hh([(-1)**i*(i+3) for i in range(n)]))
        chk=mul(O,trans(O));ck(all(chk[i][j]==(i==j) for i in range(n) for j in range(n)),"orthogonal")
        # Physical U=O diag(e(phase_i/4)) O^T; exact pairs of real/imag fractions.
        phases=[(j*j+2*j)%4 for j in range(n)]
        phases[n-1]=1
        labels=[list(range(n-1)),[n-1]]
        for k in [2,3]:
            # Compute positive spectral weight of S_k directly in tensor eigenbasis.
            regs=[[[sum(O[i][a]*O[i][b] for i in lab) for b in range(n)] for a in range(n)] for lab in labels]
            phasesk={r:sum(phases[j] for j in r)%4 for r in it.product(range(n),repeat=k)}
            nu=[Q(0) for _ in range(4)]
            for r,ar in phasesk.items():
                for c,ac in phasesk.items():
                    v=sum(math.prod(R[a][b] for a,b in zip(r,c)) for R in regs)
                    nu[(ar-ac)%4]+=v*v/n
            ck(sum(nu)==sum(Q(len(a)**k,n) for a in labels),"collision kernel total")
            for m in range(8):
                A=[[sum(O[i][a]*O[j][a]*[1,0,-1,0][m*phases[a]%4] for a in range(n)) for j in range(n)] for i in range(n)]
                B=[[sum(O[i][a]*O[j][a]*[0,1,0,-1][m*phases[a]%4] for a in range(n)) for j in range(n)] for i in range(n)]
                a=[[sum(A[i][j]**2+B[i][j]**2 for i in t for j in s) for s in labels] for t in labels]
                K=sum(x**k for row in a for x in row)/n
                ck(sum(nu[i]*[1,0,-1,0][m*i%4] for i in range(4))==K and sum(nu[i]*[0,1,0,-1][m*i%4] for i in range(4))==0,"exact tensor/date")
                tensor+=1
                if k==2:
                    for mask in range(1,16):
                        cells=[a[i][j] for i,j in it.product(range(2),repeat=2) if mask>>(2*i+j)&1]
                        ck(sum(cells)**2<=len(cells)*n*K,"time-adaptive CS");adaptive+=1
        for seed in range(5):
            H=mul(O,hh([seed+1+i for i in range(n)]));R=trans(H)
            # F: sum ||P R P||_HS², for each partition of both registers
            groupings=[[list(range(n))],labels,[[j] for j in range(n)]]
            def energy(g,h):
                return sum(sum(H[i][j]*H[k][j] for j in r)**2 for p in g for r in h for i in p for k in p)
            for i,j in it.product(range(3),repeat=2):
                e=energy(groupings[i],groupings[j])
                if i<2:ck(e>=energy(groupings[i+1],groupings[j]),"row refinement");refinement+=1
                if j<2:ck(e>=energy(groupings[i],groupings[j+1]),"column refinement");refinement+=1
    return {"refinements":refinement,"exact_tensor_date_identities":tensor,"adaptive_masks":adaptive}

def polychecks():
    checks=0
    def fd(f,h):return lambda n:f(n+h)-f(n)
    for r in range(1,5):
        for b in [-3,-1,1,2]:
            for offset in [-7,0,9]:
                base=lambda j:b*j**r+sum((3*k+offset)*j**k for k in range(r))
                for shifts in it.product(range(1,4),repeat=r-1):
                    f=base
                    for h in shifts:f=fd(f,h)
                    for n in [0,5,11]:
                        ck(f(n+1)-f(n)==math.factorial(r)*b*math.prod(shifts),"vdC slope")
                        checks+=1
    return checks
if __name__=="__main__":
    data,rc=cycles()
    print(json.dumps({"cycle_shells":data,"rank_moments":rc,"matrix":actual_overlap_checks(),"weyl_derivatives":polychecks()},sort_keys=True))
