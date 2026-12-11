#!/usr/bin/env python3
"""Modular Taylor jets for the literal classical Hamilton flow and stationary period-two actions.
1 and - conjugate sqrt(2) embeddings, same i. Only algebra over Q(zeta_8), not floating rank."""
from math import factorial
from collections import defaultdict
import json,time
orbits=[(1,0),(1,4),(1,2),(1,6),(1,1),(1,3),(3,1),(3,3)]
def modp(P,R,root):
    iv=lambda x:pow(x%P,-1,P);I=pow(root,2,P);ivf=[iv(factorial(i)) for i in range(R+1)]
    def fa(A,B):
        C=dict(A)
        for k,v in B.items():C[k]=(C.get(k,0)+v)%P
        return {k:x for k,x in C.items() if x}
    def fs(A,s):return {k:x*s%P for k,x in A.items() if x*s%P}
    def fm(A,B):
        C=defaultdict(int)
        for (i,j),x in A.items():
            for (k,l),y in B.items():C[i+k,j+l]+=x*y
        return {k:x%P for k,x in C.items() if x%P}
    def cl(k,j):return {(k,j):iv(2),(-k,-j):iv(2)}
    def sn(k,j):return {(k,j):iv(2*I),(-k,-j):-iv(2*I)%P}
    one={(0,0):1};C7=cl(7,0);C1=cl(1,0);S1=sn(1,0)
    RR=fm(fa(one,fs(C7,-1)),fa(one,C1));RH=fm(fa(one,C7),fa(one,fs(C1,-1)))
    A=fa(fa(fa(fa(C7,fs(RR,iv(10))),fs(fm(RR,S1),iv(100))),fs(one,-iv(10))),fs(fm(RH,fa(fs(cl(0,1),-3),fs(sn(0,1),4))),iv(500)))
    def Lie(B):
        C=defaultdict(int)
        for (h,k),x in A.items():
            for (j,l),y in B.items():C[h+j,k+l]+=(k*j-h*l)*x*y
        return {k:x%P for k,x in C.items() if x%P}
    fx={(i,j):(-I*j*c)%P for (i,j),c in A.items() if j};fy={(i,j):(I*i*c)%P for (i,j),c in A.items() if i}
    F=[[fx,fy]]
    for j in range(1,R):F.append([Lie(Q) for Q in F[-1]])
    def jet(B,a,b,D,kroot):
        G=[[0]*(D+1) for i in range(D+1)]
        for (k,l),c in B.items():
            v=c*pow(kroot,(2*a*k+b*l)%8,P)%P;u=[pow(I*k%P,i,P)*ivf[i]%P for i in range(D+1)];w=[pow(I*l%P,i,P)*ivf[i]%P for i in range(D+1)]
            for h in range(D+1):
                vc=v*u[h]
                for n in range(D+1-h):G[h][n]+=vc*w[n]
        return [[v%P for v in x] for x in G]
    def pa(x,y):return [(a+b)%P for a,b in zip(x,y)]
    def ps(x,a):return [a*v%P for v in x]
    def pm(x,y):
        z=[0]*(R+1)
        for h,a in enumerate(x):
            if a:
                for t in range(R+1-h):z[h+t]+=a*y[t]
        return [v%P for v in z]
    def calc(e):
        zero=[0]*(R+1);E=[1]+[0]*R;J={}
        def data(a,b):
            if (a,b) not in J:J[a,b]=[jet(A,a,b,R,e),[[jet(c,a,b,R-1-j,e) for c in H] for j,H in enumerate(F)]]
            return J[a,b]
        def comps(G,u,v):
            K=len(G)-1;X=[[0]*(R+1) for j in range(K+1)]
            for h in range(K+1):
                for n in range(K-h,-1,-1):X[h]=pm(X[h],v);X[h][0]=(X[h][0]+G[h][n])%P
            z=zero[:]
            for h in range(K,-1,-1):z=pa(pm(z,u),X[h])
            return z
        def LL(x,y):return pa(ps(x,3),ps(y,-4)),pa(ps(x,-2),ps(y,3))
        def orb0(a,b):return ((3*a-2*b)%4,(-4*a+3*b)%8)
        def step(z,bb):
            u,v=LL(*z);w=[u[:],v[:]];K=data(*bb)[1]
            for j,H in enumerate(K,1):
                for i in (0,1):
                    h=comps(H[i],u,v);w[i]=pa(w[i],[0]*j+ps(h[:R+1-j],ivf[j]))
            return w
        rows=[]
        for a,b in orbits:
            S=(a,b);T=orb0(a,b);z=[zero[:],zero[:]]
            for j in range(R+1):
                w=step(step(z,T),S);g=LL(*LL(*z));d=[pa(i,ps(h,-1)) for i,h in zip(w,g)]
                z=[pa(ps(d[0],iv(2)),ps(d[1],3*iv(4))),pa(ps(d[0],3*iv(8)),ps(d[1],iv(2)))]
            y=step(z,T);t=comps(data(*S)[0],*z);h=comps(data(*T)[0],*y);row=pa(t,h);rows.append(row)
        cols=[[iv(5) if j==0 else 0]+[v[j] for v in rows] for j in range(R+1)]
        return cols
    a=calc(root);b=calc(pow(root,5,P));ck=lambda cond,msg:(_ for _ in ()).throw(ArithmeticError(msg)) if not cond else None
    ck(a[1][1]==2404546*iv(4*15625)%P and a[1][2]==2402626*iv(4*15625)%P,'unit scaling independently stationary Hessian derivative')
    c=[];pivs=[];rankdata=[]
    # Track pivots using direct elimination (rows are evaluations under two embeddings, a scalar per order harmless).
    def rank(mat):
        H=[v[:] for v in mat];n=0;cols=[];det=1
        for j in range(9):
            h=next((k for k in range(n,len(H)) if H[k][j]),None)
            if h is None:continue
            if h!=n:H[h],H[n]=H[n],H[h];det=-det
            p=H[n][j];det=det*p%P;d=iv(p);H[n]=[z*d%P for z in H[n]]
            for k in range(n+1,len(H)):
                w=H[k][j];H[k]=[(x-w*y)%P for x,y in zip(H[k],H[n])]
            cols.append(j);n+=1
        return n,cols,det%P
    for j in range(R+1):
        for v,l in [(a[j],1),(b[j],5)]:
            if rank(c+[v])[0]>len(c):c.append(v);pivs.append((j+1,l))
        rankdata.append(len(c))
    return dict(p=P,root8=root,computed_action_jet_orders=R+1,rank_after_each_order=rankdata,pivot_order_embeddings=pivs,pivot_matrix=c,det_mod_p=rank(c)[2],highest_order_operator_sizes=[len(x) for x in F[-1]])
if __name__=='__main__':
    out=[]
    for p in (65537,998244353):
        g=next(x for x in range(2,100) if pow(pow(x,(p-1)//8,p),4,p)==p-1);r=pow(g,(p-1)//8,p);out.append(modp(p,6,r))
    print(json.dumps(out,indent=2))
