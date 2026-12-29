"""Finite conditional prefix Gram/diamond and exact variable-gap code controls."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter
from decimal import Decimal as D,getcontext,ROUND_CEILING
from math import log
import json
import numpy as np
from scipy.linalg import expm
C=Counter();rg=np.random.default_rng(625);getcontext().prec=86
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(n):return rg.normal(size=(n,n))+1j*rg.normal(size=(n,n))
def unit(n):return np.linalg.qr(cg(n))[0]
def ws(n):
    x=np.arange(n);out=[]
    for a,b in product(range(n),repeat=2):
        X=np.zeros((n,n),complex);X[x,(x+b)%n]=np.exp(2j*np.pi*a*x/n);out.append(X)
    return out
def op(x):return np.linalg.norm(x,2)
for n in (2,3):
    W=ws(n);H=[(A+A.conj().T)/2 for A in [cg(n) for _ in W]];H=[A/op(A) for A in H]
    P=np.outer(np.eye(n).ravel(),np.eye(n).ravel())/n;E=np.eye(n*n)-P
    for k in (1,2,3):
      for su in ((0,1,2),(1,0,3),(3,3,2)):
        # Later factors are arbitrary exact noncommuting matrices, never
        # replaced by independently chosen pulses. Their product is fixed
        # throughout the conditional enumeration of the free prefix.
        late=[unit(n) for _ in su];Y=np.eye(n,dtype=complex)
        for A in late:Y=Y@A
        drift=op(Y-np.eye(n));ck(drift>.05,'actual_suffix_may_differ_order_one_from_naive_replacement')
        t=[unit(n) for _ in range(k)]
        e=.0003
        C0=np.zeros((n*n,n*n),complex);C1=C0.copy();maxerr=0
        for seq in product(range(len(W)),repeat=k):
            p=Y.copy();q=Y.copy();hist=sum(su)
            for i in reversed(range(k)):
                B=t[i]@W[seq[i]]@t[i].conj().T
                p=B@p;B1=expm(1j*e*H[(seq[i]+hist)%len(H)])@B;q=B1@q;hist=(2*hist+seq[i]+1)%17
            maxerr=max(maxerr,op(q-p))
            a=p.ravel();b=q.ravel();C0+=np.outer(a,a.conj());C1+=np.outer(b,b.conj())
        C0/=len(W)**k;C1/=len(W)**k
        ck(maxerr<=k*e+3e-13,'prefix_only_operator_error_no_suffix_length')
        ck(op(C0-np.eye(n*n)/n)<2e-13,'exact_conditional_ideal_first_design_for_each_suffix')
        S=C1.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n);err=op(E@S@E)
        ck(err<=2*k*e+1e-12,'actual_history_dependent_conditional_HS_channel')
        ck(op(C1-np.eye(n*n)/n)*n<=n*n*err+2e-12,'full_unnormalized_Gram_amplification')
        A=cg(n);B=cg(n)
        d=abs(np.vdot(A.ravel(),(C1-C0)@B.ravel()))
        ck(d<=op(C1-C0)*np.linalg.norm(A)*np.linalg.norm(B)+1e-12,'conditional_all_matrix_bilinear_covariance')
B=((3,2),(4,3));I=((1,0),(0,1));Bi=((3,-2),(-4,3))
def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def mv(A,v):return tuple(sum(x*y for x,y in zip(row,v)) for row in A)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def BP(t):
    A=I;T=B if t>=0 else Bi
    for _ in range(abs(t)):A=mul(A,T)
    return A
for m,dates,k in ((25,[0,6,12,15],2),(31,[0,7,14,18,22],2),(28,[0,5,8,11],1)):
    E=tuple(sub(a,b) for a,b in zip(BP(m),I));(a,b),(c,d)=E;dm=a*d-b*c
    j=(dates[-1]+dates[0])//2;T=[BP(t-j) for t in dates];lab=list(product(range(-1,2),repeat=2))
    q=set();count=Counter()
    for seq in product(lab,repeat=len(dates)):
        l=(0,0)
        for t,x in zip(T,seq):l=add(l,mv(t,x))
        y=mv(((d,-b),(-c,a)),l);tw=tuple((-w)%abs(dm) for w in y);q.add(tw);count[seq[k:]]+=1
    ck(len(q)==len(lab)**len(dates),'actual_variable_gap_complete_compatible_injection')
    ck(len(count)==len(lab)**(len(dates)-k) and all(v==len(lab)**k for v in count.values()),'conditional_suffix_cylinders_equal_exact_size')
# Exact-scale entropy budget in large integer clocks; no physical asymptotic
# numerics are implied. Compute true K close to 1 without floating truncation.
lam=D(3)+2*D(2).sqrt();H=lam.ln();K=1+D('1e-62')
def ce(x):return int(x.to_integral_value(rounding=ROUND_CEILING))
for n in (8,13,28,51,100):
  N=41**n;Ln=D(N).ln();R=(K*Ln).exp();lr=R.ln()
  for d in (1,4,9):
    d0=d+4;k=ce((d0+2)*Ln/D(8).ln());g=ce((2*lr+10*(Ln+D(2).ln()).ln())/H+8)
    gs=ce((2*lr+(2*d0+10)*(Ln+D(2).ln()))/H+8)
    G=gs;m=2*N;extra=k*(gs-g);s=1+(m-G-extra)//g
    ck(s>k and (s-1)*g+extra<=m-G,'total_widened_gap_exact_overhead')
    ck(extra<D(10000)*(1+Ln)**2,'only_log_squared_extra_span')
    gap=H*m-2*s*(2*R+1).ln()
    ck(gap>=0 and gap<=D(20000)*(m*(1+Ln.ln())/Ln+(1+Ln)**2),'full_code_entropy_with_prefix_precision')
print(json.dumps({'scope':'Finite exact suffix conditioning and variable-gap codes; no high-order design or spectral pin.','checks':C},sort_keys=True,indent=2))
