#!/usr/bin/env python3
import argparse, itertools, json, random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import G, I, z, cot, require


def bil(C,u,v):return sum(u[i]*C[i][j]*v[j] for i in range(len(u)) for j in range(len(v)))

def exact(rng):
    ncases=0
    for _ in range(600):
        n=rng.randrange(2,10); xs=[z(Q(rng.randrange(-7,8),9)) for j in range(n)]
        perm=[]
        for k in range(4):
            v=list(range(n));rng.shuffle(v);perm.append(v)
        P=[[Q(sum(v[j]==i for v in perm),4) for j in range(n)] for i in range(n)]
        C=[[sum(P[k][i]*P[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        Cstar=[[Q(1+int(i==j),n+1) for j in range(n)] for i in range(n)]
        w=G(Q(1,4),Q(1,8)); zz=G(Q(-2,7),Q(1,5)); y=G(Q(3,8),Q(1,7))
        a=[cot(w,x).r for x in xs];u=[-cot(w,x).i for x in xs]; up=[2*x*b for x,b in zip(a,u)]
        b=[cot(zz,x).r for x in xs];v=[-cot(zz,x).i for x in xs];vp=[2*x*b for x,b in zip(b,v)]
        cc=[cot(y,x).r for x in xs];k=[-cot(y,x).i for x in xs];kp=[2*x*b for x,b in zip(cc,k)]
        Su=sum(u);Sv=sum(v); g=sum(k)**2;dg=2*sum(k); f=[g*(Sv*x-Su*y) for x,y in zip(u,v)]
        for mat in (C,Cstar):
            Au=sum(mat[i][i]*up[i] for i in range(n));Av=sum(mat[i][i]*vp[i] for i in range(n))
            for i,j in itertools.combinations(range(n),2):
                if xs[i]==xs[j]:du=up[i];dv=vp[i]
                else:
                    clk=cot(xs[i],xs[j]).r;du=clk*(u[i]-u[j]);dv=clk*(v[i]-v[j])
                Au+=2*mat[i][j]*du;Av+=2*mat[i][j]*dv
            require(Au==2*bil(mat,a,u) and Av==2*bil(mat,b,v),'closed weighted Poisson loop')
            direct=Q(0)
            for i,j in itertools.product(range(n),repeat=2):
                di=dg*kp[j]*(Sv*u[i]-Su*v[i])+g*(vp[j]*u[i]-up[j]*v[i]+(Sv*up[i]-Su*vp[i] if i==j else 0))
                direct+=mat[i][j]*di
            for i,j in itertools.combinations(range(n),2):
                if xs[i]==xs[j]:term=g*(Sv*up[i]-Su*vp[i])
                else:term=cot(xs[i],xs[j]).r*(f[i]-f[j])
                direct+=2*mat[i][j]*term
            reduced=g*(Sv*Au-Su*Av+bil(mat,u,vp)-bil(mat,v,up))+dg*(Sv*bil(mat,u,kp)-Su*bil(mat,v,kp))
            require(direct==reduced,'weighted marked residual')
            target=g*(Sv*2*sum(a)*Su-Su*2*sum(b)*Sv+sum(x*y for x,y in zip(u,vp))-sum(x*y for x,y in zip(v,up)))+dg*(Sv*sum(x*y for x,y in zip(u,kp))-Su*sum(x*y for x,y in zip(v,kp)))
            if mat is Cstar: require((n+1)*reduced==target,'Haar comparison with exact screening')
            ref=[cot(G(Q(1,11),Q(1,9)),x).r for x in xs]
            delta=lambda x,y:(n+1)*bil(mat,x,y)-sum(x)*sum(y)-sum(xx*yy for xx,yy in zip(x,y))
            f0=[Sv*uu-Su*vv for uu,vv in zip(u,v)]
            require(Sv*delta(a,u)-Su*delta(b,v)==Sv*delta([x-y for x,y in zip(a,ref)],u)-Su*delta([x-y for x,y in zip(b,ref)],v)+delta(ref,f0),'single centered real drift bilinear')
        score=[Q(rng.randrange(-10,11),9) for i in range(n)]
        h=[sum(P[i][a]*score[i] for i in range(n)) for a in range(n)]
        left=sum(sum(P[i][a]*f[a] for a in range(n))*score[i] for i in range(n))
        right=g*sum((u[i]*v[j]-u[j]*v[i])*(h[i]-h[j]) for i,j in itertools.combinations(range(n),2))
        require(left==right,'screened relative score')
        ncases+=1
    return ncases

def actual():
    import mpmath as mp
    mp.mp.dps=110; tau=mp.mpf('1e-80'); tol=mp.mpf('1e-80'); out=[]
    def tr(M):return sum(M[i,i] for i in range(M.rows))
    for N in (3,5,7,9,11):
        M=mp.matrix(N); A=mp.matrix(N); i8=pow(8,-1,N);root=[mp.exp(2j*mp.pi*j/N) for j in range(N)]
        R=lambda x:(1-mp.cos(14*mp.pi*x/N))*(1+mp.cos(2*mp.pi*x/N))
        for x in range(N):
            for y in range(N):M[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A[x,x]=mp.cos(14*mp.pi*x/N)+R(x)/10+R(x)*mp.sin(2*mp.pi*x/N)/100-mp.mpf(1)/10
            A[x,(x+1)%N]=mp.mpc(-3,-4)/5*R((x+(N+1)//2)%N)/200
            A[(x+1)%N,x]=mp.conj(A[x,(x+1)%N])
        U=mp.expm(1j*N*tau*A)*M; E=mp.eye(N)
        require(mp.norm(U-M)>tau/100,'actual literal tiny kick not bare')
        _,W=mp.eighe(A)
        phases=[mp.mpf(i+1)**2/101 for i in range(N)]
        V=W*mp.diag([mp.exp(1j*d) for d in phases])*W.H*U
        eig,QV=mp.eig(V)
        for j in range(N):
            norm=mp.norm(QV[:,j]); QV[:,j]=QV[:,j]/norm
        require(mp.norm(QV.H*QV-E)<tol,'actual phase-family Floquet eigenbasis orthonormal')
        require(min(abs(eig[i]-eig[j]) for i,j in itertools.combinations(range(N),2))>mp.mpf('1e-25'),'actual distinct phase-family test eigenvalues')
        T=W.H*QV; P=[[abs(T[i,a])**2 for a in range(N)] for i in range(N)]
        C=[[sum(P[k][i]*P[k][j] for k in range(N)) for j in range(N)] for i in range(N)]
        c=mp.pi/N;w=mp.mpc('.35','.7'); zw=mp.exp(2j*c*w)
        Rop=1j*c*(zw*E+V)*(zw*E-V)**-1
        aop=(Rop+Rop.H)/2; bop=(Rop.H-Rop)/(2j)
        a=[mp.re(1j*c*(zw+lam)/(zw-lam)) for lam in eig];b=[-mp.im(1j*c*(zw+lam)/(zw-lam)) for lam in eig]
        weighted=sum(C[i][i]*2*a[i]*b[i] for i in range(N))
        for i,j in itertools.combinations(range(N),2):
            clk=mp.re(1j*c*(eig[i]+eig[j])/(eig[i]-eig[j]));weighted+=2*C[i][j]*clk*(b[i]-b[j])
        closed=2*bil(C,a,b)
        Ad=W.H*aop*W;Bd=W.H*bop*W;physical=2*sum(Ad[i,i]*Bd[i,i] for i in range(N))
        err=max(abs(weighted-closed),abs(closed-physical));require(err<tol,'actual weighted generator-diagonal loop from matrix resolvents')
        out.append({'N':N,'error':str(err)})
    return out

def transport():
    import numpy as np
    rng=np.random.default_rng(126);r=[]
    for N in (11,41,101):
        c=np.pi/N; pts=rng.uniform(-N/2,N/2,N);shift=rng.uniform(-.03,.03,N);d=np.mean(np.abs(shift)); pts2=pts+shift
        s=np.linspace(-N/2,N/2,12000,endpoint=False)
        def b(x):return c*np.sinh(2*c*.7)/(2*(np.sinh(c*.7)**2+np.sin(c*(x-.35))**2))
        def bp(x):return -2*c*c*np.sinh(2*c*.7)*np.sin(2*c*(x-.35))/(2*(np.sinh(c*.7)**2+np.sin(c*(x-.35))**2))**2
        diff=float(np.mean(np.abs(np.sum(b(s[:,None]-pts),axis=1)-np.sum(b(s[:,None]-pts2),axis=1))))
        norm=float(np.mean(np.abs(bp(s)))*N)
        require(diff<=d*norm+1e-6,'same-origin linear statistic transport bound')
        r.append({'N':N,'mean_displacement':float(d),'mean_statistic_difference':diff,'transport_bound':float(d*norm)})
    return r

def adverse(mode):
    if mode=='bad-score': require(Q(1)*Q(2)-Q(1)*Q(3)==Q(1)*Q(2)+Q(1)*Q(3),'relative score sign')
    elif mode=='missing-diagonal':
        C=[[Q(1),Q(0)],[Q(0),Q(1)]]; a=[Q(1),Q(2)]; b=[Q(3),Q(4)]; wrong=sum(2*C[i][j]*(a[i]*b[j]+a[j]*b[i]) for i,j in itertools.combinations(range(2),2));require(wrong==2*bil(C,a,b),'weighted loop must include identical-label derivative')
    elif mode=='bad-haar':
        # For a screened vector f=(1,-1), replacing C* by all-one/2 loses the derivative diagonal term.
        require(Q(1,2)+Q(1,2)==Q(2,3)+Q(2,3),'Haar diagonal covariance cannot be all-one')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-score','missing-diagonal','bad-haar']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(2774);r={'exact_bilinears':exact(rng),'actual_native_phase_family':actual(),'transport':transport()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()
