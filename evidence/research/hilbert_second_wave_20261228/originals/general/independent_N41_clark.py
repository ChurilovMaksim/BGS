#!/usr/bin/env python3
"""Independent exact native N=41 replay: full cyclotomic path counts + 5x5 port orbit.
This does not use a Gaussian composition recursion, the degree-five determinant,
Newton identities, a floating eigensolver or sampled phases.
"""
from fractions import Fraction as F
import numpy as np
P=41
def check_matrix():
    # M_unscaled[x,y] = zeta**f(x,y), store unreduced group-ring coefficients.
    # Up through power 5, max sum per entry=41^4, safely in signed int64.
    q=np.arange(P)
    phase=(-pow(8,-1,P)*(3*q[:,None]**2-2*q[:,None]*q[None,:]+3*q[None,:]**2))%P
    G=np.bincount((q*q)%P,minlength=P);unit=np.zeros(P,dtype=np.int64);unit[0]=1
    C=np.zeros((P,P,P),dtype=np.int64)
    for i in range(P):C[i,i,0]=1
    def same(a,b):
        d=a-b
        return np.all(d==d[...,[-1]])
    for m in range(1,6):
        D=np.zeros_like(C)
        for x in range(P):
            for z in range(P):
                D[x]+=np.roll(C[z],phase[x,z],axis=1)
        C=D
        assert np.all(C.sum(axis=2)==P**(m-1))
        if m<=4:
            target=(G if m%2 else unit)*P**(m//2)
            assert same(C.trace(axis1=0,axis2=1),target)
            n=m-1;sign=(1,-1,-1,1)[m-1]
            target=sign*(G if n%2 else unit)*P**(n//2)
            assert same(C[0,0],target)
        else:
            idem=np.eye(P,dtype=np.int64)[:,:,None]*(P**2*G)
            assert same(C,idem)
    print("Native M_41: all 1681 entries of M^5=I and traces/zero-site returns at clocks 1..4 verified by exact cyclic-group-ring multiplication.")

def check_clark():
    # A+B sqrt(p), encoded as unbounded Python integers with a common p^m denominator.
    # In the cyclic basis (M^j e)_0^4, U_a has one extra row from the projector.
    one=(1,0);zero=(0,0)
    X=[[[one if i==j else zero] for j in range(5)] for i in range(5)]
    avg=[F(0),F(0)];pin=F(0)
    for m in range(1,72):
        new=[[[zero]*(m+1) for _ in range(5)] for __ in range(5)]
        for col in range(5):
            for t in range(m):
                for i in range(1,5):
                    a,b=X[i-1][col][t];new[i][col][t]=(P*a,P*b)
                a,b=X[4][col][t]
                # times p*r_{j+1}: +/-sqrt(p) for j=0..3, p for j=4.
                u,v=P*a,P*b
                for j,sgn in enumerate((1,-1,-1,1)):
                    x,y=X[j][col][t]
                    u+=sgn*P*y;v+=sgn*x
                z,y=new[0][col][t];new[0][col][t]=(z+P*a-u,y+P*b-v)
                z,y=new[0][col][t+1];new[0][col][t+1]=(z+u,y+v)
        X=new;den=P**m
        trace=[(sum(X[j][j][t][0] for j in range(5)),
                sum(X[j][j][t][1] for j in range(5))) for t in range(m+1)]
        x,y=trace[0];trace[0]=(x+den*(1+35*(m%5==0)),y)
        assert sum(x for x,y in trace)==den*(1+40*(m%5==0))
        assert not sum(y for x,y in trace)
        wt=16*max(F(0),1-4*abs(F(m,P)-F(3,2)))**2/P**2
        if wt:
            avg[0]+=wt*sum(x*x+P*y*y for x,y in trace)/den**2
            avg[1]+=wt*sum(2*x*y for x,y in trace)/den**2
            pin+=wt*(1+40*(m%5==0))**2
    def pos(x,y):
        if x>=0 and y>=0: return x>0 or y>0
        if x<=0 and y<=0: return False
        return (x*x>P*y*y) if x>0 else (x*x<P*y*y)
    x,y=avg
    lo,hi=F("16.7250803169733"),F("16.7250803169734")
    assert pos(x-lo,y) and pos(hi-x,-y)
    assert pin==F(60072000,2825761)
    # Independent V error directly from |t_m|<=N and per-clock trace bound.
    # | |Tr U_a^m|^2 - |Tr M_a^m|^2 | <=2*N^2*m*(N*tau*79/50).
    eps=F(P*79,50*10**80)
    dv=sum(32*F(m)*eps for m in range(52,72))
    assert dv<F(1,10**72)
    assert F("16.7250803169732")<lo-dv<hi+dv<F("16.7250803169735")
    assert F("21.2586980993791")<pin-dv<pin+dv<F("21.2586980993794")
    print("Independent 5x5 cyclic-port phase power recurrence over Q(sqrt(41)) verified bare mean in (16.7250803169733,16.7250803169734), bare pin exactly 60072000/2825761.")
    print("Direct squared-trace Lipschitz bound verifies the reported literal tau=10^-80 mean and pin intervals, at this dimension only.")
if __name__=="__main__":check_matrix();check_clark()

