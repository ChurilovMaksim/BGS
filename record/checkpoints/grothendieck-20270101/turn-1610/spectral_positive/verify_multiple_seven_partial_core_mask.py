#!/usr/bin/env python3
import json,math
from fractions import Fraction as Q
from collections import defaultdict
from pathlib import Path

def w(m,N):
    z=1-4*abs(Q(m,N)-Q(3,2))
    return 16*max(Q(0),z)**2

def project(P,p,N):
    ans=Q(0)
    for (q,a,b),c in P.items():
        if a+b<=N:ans+=c*a*b*w(p+q,N)
        if a+b<N:ans+=c*(N-a)*(N-b)*w(p+q+N-a-b,N)
    return ans

def mult(A,B,maxk):
    C=defaultdict(Q)
    for (p,a,b),u in A.items():
        for (q,c,d),v in B.items():
            if p+q<=maxk:C[p+q,a+c,b+d]+=u*v
    return {k:v for k,v in C.items() if v}

def rat(g):
    R=defaultdict(Q);R[0,0,0]=Q(1)
    for s in range(1,g+1):
        for j in range(s):
            for a in range(2):
                for b in range(2):R[s,j+a,j+b]+=(-1)**(a+b)
    return R

seam=0
for N in (101,401,1001):
    p=math.ceil(1.70*N);g=Q(7*N,4)-p
    for tau in range(2,int(g)+1):
        for A in (N//4,N//2):
            B=N-tau-A
            if B<0:continue
            J=tau//2
            for q in range(1,min(10,int(g))+1):
                if tau%2:
                    j=J;A0=A+j;B0=B+j;m=p+q+j
                    actual=sum((-1)**(a+b)*(A0+a)*(B0+b)*w(m,N) for a,b in ((0,0),(1,0),(0,1)))+(N-A0)*(N-B0)*w(m+1,N)
                    expected=w(m,N)+(A0*B0+N)*(w(m+1,N)-w(m,N))
                else:
                    AL=A+J;BL=B+J;m=p+q+J
                    actual=AL*BL*w(m,N)-(N-AL)*(N-BL)*w(m-1,N)
                    expected=AL*BL*(w(m,N)-w(m-1,N))
                assert actual==expected;seam+=1

cases=[]
for N,d0,r in ((401,98,7),(1001,247,7),(1001,124,14),(2001,495,7)):
    p=r*d0;g=Q(7*N,4)-p;assert g>0 and d0>4*g
    M=int(g);s=int(Q(9,10)*g);h=g-s;assert s>Q(4,7)*g and 2*h<Q(4,7)*g
    P={(0,a*d0,b*d0):Q((-1)**(a+b)*math.comb(r,a)*math.comb(r,b)) for a in range(r+1) for b in range(r+1)}
    # Exact light model with marker zeros, finite numerator support, nontrivial shift.
    Light={(0,0,0):Q(1),(1,0,0):Q(2,7),(1,1,0):Q(-2,7),(1,0,1):Q(-2,7),(1,1,1):Q(2,7)}
    R=rat(M);RL=mult(R,Light,M)
    X={(s,0,0):Q(1),(s,s,0):Q(-1),(s,0,s):Q(-1),(s,s,s):Q(1)}
    exact=project(mult(mult(P,X,M),RL,M),p,N)
    k0=4*r//7
    Veq=(-1)**k0*math.comb(2*r,k0)
    Beq=(-1)**k0*d0*d0*r*r*math.comb(2*r-2,k0-2)
    Vlow=sum((-1)**(a+b)*math.comb(r,a)*math.comb(r,b) for a in range(r+1) for b in range(r+1) if a+b<k0)
    expect=Beq*w(p+s,N)+Veq*sum(a*b*c*w(p+s+q,N) for (q,a,b),c in RL.items() if q<=h)+Vlow*s*s*w(p+s,N)
    assert exact==expect,(N,d0,r,exact,expect)
    A=project(mult(P,RL,M),p,N)
    cases.append({'N':N,'r':r,'g':float(g),'exact_tag_response':float(exact),'original_scalar_over_g_squared':float(A/g**2),'tag_response_over_g_squared':float(exact/g**2)})
out={'status':'PASS','exact_odd_even_seam_controls':seam,'exact_finite_tag_projection_cases':cases,'scope':'finite original degree reflection and marker algebra, nontrivial toy analytic light; native primitive/core signed estimates analytic'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
