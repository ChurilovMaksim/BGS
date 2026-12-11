#!/usr/bin/env python3
"""Independent exact sandwiches, weighted singular gaps, true N=3 cubic and literal native resolvents."""
from fractions import Fraction as F
import json
from itertools import product
from replay_native_no_unit_charge import literal_U
def ck(v,s):
    if not v:raise ArithmeticError(s)
def exact_sand():
    import sympy as sp
    from sympy import Matrix,eye,Rational as q,I,diag,conjugate as co,trace,simplify
    H=Matrix([[1,-1,-1,-1],[1,1,-1,1],[1,1,1,-1],[1,-1,1,1]])/2;n=4
    M=diag(1,I,-1,-I)*H;ck(M.H*M==eye(n),'Gaussian rational unitary')
    aa=[q(1,3)+I*q(1,5),I*q(1,2),-q(2,7)];bb=[-I*q(1,4),q(4,5),q(1,5)-I*q(3,7)];checks=0
    for a,b in zip(aa,bb):
        Y=(M*(eye(n)-a*M).inv()).applyfunc(simplify);Y2=(M*(eye(n)-b*M).inv()).applyfunc(simplify)
        H0=((1-a*co(b))*Y*Y2.H-(eye(n)-a*M).inv()-(eye(n)-co(b)*M.H).inv()+eye(n)).applyfunc(simplify);ck(H0==sp.zeros(n),'formal two-parameter density entry identity')
        for V in [M,M.T]:
            W=(V*(eye(n)-b*V).inv()).applyfunc(simplify)
            D=diag(1+I,2-3*I,-1+4*I,3);E=diag(2*I,-3,1+I,7*I);C=a*E-b*D;G=D*M-V*E
            X=((eye(n)-b*V)*(D*Y-W*E)*(eye(n)-a*M)-G-V*C*M).applyfunc(simplify);ck(X==sp.zeros(n),'two-sided exact noncommuting sandwich')
            u=simplify(trace(G.H*V*C*M));v=simplify(sum(co(D[j,j]-E[j,j])*C[j,j]*M[j,j] for j in range(n)));ck(simplify(u-v)==0,'exact cross term with independent complex directions');checks+=1
    return checks
def spectral():
    import numpy as np
    H=np.array([[1,-1,-1,-1],[1,1,-1,1],[1,1,1,-1],[1,-1,1,1]])/2;U=np.kron(H,H);n=len(U);I=np.eye(n);P=abs(U)**2;B=U*U.T.conj();g=3/4
    ck(np.linalg.norm(P-np.ones((n,n))/n,2)<1e-13 and abs(np.linalg.norm(B,2)-.25)<1e-13,'analytic model forward/reverse gap exact values')
    ct=0;least=1e20;rho_max=0;dens=0;err=0
    for ra,rb,ja,jb in product([.05,.72,.95,.995],[.11,.63,.94,.995],[1,3],[1,5,11]):
        a=ra*np.exp(2j*np.pi*ja/19);b=rb*np.exp(2j*np.pi*jb/19);Y=U@np.linalg.inv(I-a*U)
        for rv,V in enumerate([U,U.T]):
            W=V@np.linalg.inv(I-b*V);s=np.sum(abs(Y)**2,axis=1);t=np.sum(abs(W)**2,axis=0);M=max(max(s),max(t));K=Y*W.conj()/np.sqrt(s[:,None]*t[None,:]);Q=lambda v:I-np.outer(np.sqrt(v),np.sqrt(v))/np.sum(v)
            f=np.linalg.norm(K if rv else Q(s)@K@Q(t),2);gmin=g/(2*(1+ra)**2*(1+rb)**2*M)
            ck(1-f+2e-12>=gmin,'quantitative weighted complement/reverse margin')
            least=min(least,(1-f)/gmin);gg=np.linalg.norm(K,2);rho_max=max(rho_max,gg);ck(gg<=1+1e-12,'universal Cauchy contraction')
            if not rv:
                h=min(g,abs(a-b)**2/4)/(2*(1+ra)**2*(1+rb)**2*M);ck(1-gg+2e-12>=h,'noncentered unequal-frequency estimate')
                row=np.sum(Y*W.conj(),axis=1);want=(np.diag(np.linalg.inv(I-a*U))+np.diag(np.linalg.inv(I-b.conjugate()*U.T.conj()))-1)/(1-a*b.conjugate());err=max(err,max(abs(row-want)));dens+=1
            ct+=1
    return dict(test_dimension=n,gap_g='3/4',max_diagonal='1/4',frequency_branch_tests=ct,density_formula_tests=dens,worst_numeric_identity_residual=float(err),min_observed_to_proved_gap_ratio=float(least),max_unprojected_norm=float(rho_max))
def rank3():
    f=lambda r:1-r**3/((1-r)*(1+r*r))
    ck(f(F(4,5))==F(-23,41),'exact DFT sign')
    lo,hi=F(7,10),F(3,4)
    for i in range(155):
        x=(lo+hi)/2
        if f(x)>0:lo=x
        else:hi=x
    tol=F(1920,10**80)
    ck(f(lo)>tol and -f(hi)>tol and (hi-lo)<F(1,10**47),'exact cubic sign bracket transfers to physical determinant')
    return lo,hi
def native():
    import mpmath as mp
    mp.mp.dps=145;rows=[];rlo,rhi=rank3();br=None
    for n in (3,5,7,9):
        U=literal_U(n,mp);I=mp.eye(n);er=mp.mpf(0);cd=0
        norm=lambda M:mp.sqrt(mp.fsum(abs(M[i,j])**2 for i in range(M.rows) for j in range(M.cols)))
        ds=mp.diag([mp.mpc(j+1,(2*j*j+1)%5) for j in range(n)]);es=mp.diag([mp.mpc((3-j)%4,j-1) for j in range(n)])
        for ra,rb,th,ph in [('0.55','0.7','0.123','0.618'),('0.875','0.875','0.1','0.1'),(str(F(n-1,n)),str(F(n*n-1,n*n)),'0.73','0.21')]:
            def parse(x):
                z=F(x);return mp.mpf(z.numerator)/z.denominator
            a=parse(ra)*mp.expj(parse(th));b=parse(rb)*mp.expj(parse(ph));Y=U*(I-a*U)**-1
            for V in (U,U.T):
                W=V*(I-b*V)**-1;C=a*es-b*ds;G=ds*U-V*es;R=(I-b*V)*(ds*Y-W*es)*(I-a*U)
                er=max(er,norm(R-G-V*C*U),abs(mp.fsum((G.H*V*C*U)[i,i] for i in range(n))-mp.fsum(mp.conj(ds[i,i]-es[i,i])*C[i,i]*U[i,i] for i in range(n))))
                if V is U:
                    R0=(I-a*U)**-1+(I-mp.conj(b)*U.H)**-1-I;er=max(er,norm((1-a*mp.conj(b))*Y*W.H-R0))
                    er=max(er,max(abs(mp.fsum(Y[i,j]*mp.conj(W[i,j]) for j in range(n))-R0[i,i]/(1-a*mp.conj(b))) for i in range(n)))
                cd+=1
        ck(er<mp.mpf('1e-110'),'literal matrix sandwich and density comparison')
        if n==3:
            def sign(r):
                a=-1j*r;X=(a*U)*(I-a*U)**-1;A=mp.matrix([[abs(X[i,j])**2+(i==j) for j in range(n)] for i in range(n)]);f=mp.matrix([0,1,-1])/mp.sqrt(2);return mp.det(A),(f.T*A*f)[0]
            vals=[sign(mp.mpf(v.numerator)/v.denominator) for v in [rlo,rhi,F(4,5)]]
            ck(vals[0][0]>0>vals[1][0] and vals[2][1]<-mp.mpf('.5'),'actual determinant signs and Rayleigh')
            br=dict(lower=str(rlo),upper=str(rhi),decimal_midpoint=mp.nstr((mp.mpf(rlo.numerator)/rlo.denominator+mp.mpf(rhi.numerator)/rhi.denominator)/2,45),width=mp.nstr(mp.mpf((rhi-rlo).numerator)/(rhi-rlo).denominator,6),det_signs_at_bracket=[mp.nstr(v[0],8) for v in vals[:2]],rayleigh_at_four_fifths=mp.nstr(vals[2][1],17),det_four_fifths=mp.nstr(vals[2][0],17))
        rows.append(dict(N=n,dps=145,genuine_complex_parameter_pairs_and_branches=cd,max_identity_error=mp.nstr(er,6)))
    return dict(literal=rows,unchanged_N3_bracket=br)
if __name__=='__main__':print(json.dumps(dict(exact_gaussian_rational_sandwiches=exact_sand(),finite_gap_control=spectral(),native=native()),indent=2))
