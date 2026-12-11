#!/usr/bin/env python3
"""Direct native matrices, independent actual endpoint path labels, and mixed sewing."""
from replay_dirichlet_bare_seams import seq,arc_label,ck
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
import mpmath as mp,json

def real(z):return mp.mpf(z.numerator)/z.denominator if isinstance(z,F) else mp.mpf(z)
def e(t):return mp.expjpi(2*real(t))
def norm(A):return max(abs(A[i,j]) for i in range(A.rows) for j in range(A.cols))
def fmt(v):return mp.nstr(v,12) if v>mp.mpf('1e-130') else '<1e-130'
def tr(A):return mp.fsum(A[i,i] for i in range(A.rows))
class Native:
    def __init__(self,N,t):
        self.N=N;self.t=mp.mpf(t);self.M=mp.matrix([[e(F((-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N,N))/mp.sqrt(N) for y in range(N)] for x in range(N)])
    @lru_cache(None)
    def V(self,x,p):
        n=self.N;x=real(x);p=real(p);t=self.t;M=self.M
        if not t:return M
        r=lambda a:(1-mp.cospi(14*a))*(1+mp.cospi(2*a));A=mp.zeros(n)
        for i in range(n):
            a=(i+x)/n;A[i,i]=mp.cospi(14*a)+r(a)/10+r(a)*mp.sinpi(2*a)/100-mp.mpf('.1')
            z=mp.mpc(-3,-4)/1000*r(a+mp.mpf('.5')+mp.mpf(1)/(2*n))*mp.expjpi(2*p/n);A[i,(i+1)%n]+=z;A[(i+1)%n,i]+=mp.conj(z)
        return mp.expm(1j*n*t*A)*M
    @lru_cache(None)
    def D(self,v):return mp.diag([e(F(v)*j/self.N) for j in range(self.N)])
    @lru_cache(None)
    def E(self,l,c):
        if l==1:ck(c==0,'trivial arc');return self.V(0,0)
        u=seq(l);th=[F(0)]+[F(c*u[l-j],u[l]) for j in range(1,l)]+[F(0)];A=self.D(-th[1]);
        for j in range(1,l+1):
            A=self.V(-4*th[j],3*th[j]-th[j-1])*A
            if j==1:A=self.D(c)*A
        return self.D(-th[-2])*A
    @lru_cache(None)
    def arc_paths(self,l):
        n=self.N;U=self.V(0,0);u=seq(l);paths=list(product(range(n),repeat=l+1));amp=[mp.fprod(U[x[j+1],x[j]] for j in range(l)) for x in paths];out={}
        for i,x in enumerate(paths):
            for j,y in enumerate(paths):
                k=(x[-1],y[-1],x[0],y[0]);t=arc_label(n,x,y,u)
                if k not in out:out[k]={}
                v=out[k];v[t]=v.get(t,0)+amp[i]*mp.conj(amp[j])
        return out
    @lru_cache(None)
    def char(self,l,c):
        h=seq(l)[l];roots=[e(F(c*j,h)) for j in range(h)];return {k:mp.fsum(s*roots[t] for t,s in v.items()) for k,v in self.arc_paths(l).items()}

def check(t):
    n=3;Flt=Native(n,t);U=Flt.V(0,0);us=[U**k for k in range(5)];basis=list(product(range(n),repeat=3));worst=pererr=fullerr=gap=omit=0;badraw=[]
    for l,c in [(2,1),(3,-3),(3,2)]:
        A=Flt.E(l,c);H=Flt.char(l,c);diff=max(abs(v-A[x,X]*mp.conj(A[y,Y])) for (x,y,X,Y),v in H.items());worst=max(worst,diff)
        h=seq(l)[l];B=Flt.E(l,c+h);pair=max((abs(A[i,j]),i,j) for i in range(n) for j in range(n));i,j=pair[1:];eta=B[i,j]/A[i,j]
        pererr=max(pererr,norm(B-eta*A),abs(abs(eta)-1));ck(pererr<mp.mpf('1e-120'),'projective descent c->c+u_l at actual physical kick')
        uu=seq(l);B=Flt.D(F(c,uu[l]))*A*Flt.D(F(c*uu[l-1],uu[l]));omit=max(omit,max(abs(A[x,X]*mp.conj(A[y,Y])-B[x,X]*mp.conj(B[y,Y])) for (x,y,X,Y) in H))
        badraw.append(fmt(diff))
    for c1,c2,c3 in [(0,0,0),(1,0,1),(-3,0,2)]:
        # arcs ordered X,Y,Z. plus successors (X Y)(Z); minus (X)(Y Z).
        A,B,C=Flt.E(3,c1),Flt.E(1,c2),Flt.E(2,c3);dual=tr(B*A)*tr(C)*mp.conj(tr(A)*tr(C*B));H=[Flt.char(l,c) for l,c in [(3,c1),(1,c2),(2,c3)]]
        raw=mp.fsum(H[0][x[0],y[0],x[1],y[0]]*H[1][x[1],y[1],x[0],y[2]]*H[2][x[2],y[2],x[2],y[1]] for x in basis for y in basis)
        gap=max(gap,abs(raw-dual))
        if not any((c1,c2,c3)):
            expected=tr(us[4])*tr(us[2])*mp.conj(tr(us[3])**2);fullerr=abs(raw-expected);ck(fullerr<mp.mpf('1e-120'),'mixed trace product trace direct at zero characters')
    if not Flt.t:ck(worst<mp.mpf('1e-120') and gap<mp.mpf('1e-120'),'bare gauge and three seams exact')
    ck(omit>mp.mpf('.1'),'endpoint omission is genuinely wrong')
    c=2;echo=[];b=32;Ub=(U**b).H*Flt.E(b,c)
    for l in (2,4,8,12,16):
        d=norm((U**l).H*Flt.E(l,c)-Ub);echo.append([l,fmt(d)])
        ck(d<100*c*(mp.mpf(3)+2*mp.sqrt(2))**(-l),'clock-independent seam convergence finite control')
    return dict(N=n,tau=t,precision=mp.mp.dps,projective_modulus_error=fmt(pererr),actual_minus_unwrapped_arc_entry_max=fmt(worst),
        independent_mixed_seam_raw_minus_unwrapped=fmt(gap),unmasked_mixed_return_matrix_check=fmt(fullerr),omitting_only_real_endpoint_phases=fmt(omit),
        endpoint_clock_32_comparison_c2=echo,individual_arc_gaps=badraw)
if __name__=='__main__':
    mp.mp.dps=165
    rows=[check(t) for t in ['0','1e-80','0.037']]
    print(json.dumps(dict(scope='true coordinate-label transforms with independent endpoint path sums versus real-translated kicks, exact sewing/permutation control; large 0.037 a sign check only',rows=rows),indent=2))
