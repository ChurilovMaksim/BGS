#!/usr/bin/env python3
"""Independent exact-model high-precision finite Choi controls, with a large stress pin."""
from fractions import Fraction as F
from functools import lru_cache
import mpmath as mp,json
from replay_quarter_register_geometry import ck,seq

def real(z):return mp.mpf(z.numerator)/z.denominator
def e(t):return mp.expjpi(2*real(F(t)))
def run(n,l,t):
    mp.mp.dps=165;tau=mp.mpf(t);M=mp.matrix([[e(F((-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n,n))/mp.sqrt(n) for y in range(n)] for x in range(n)]);u=seq(l);beta=[F(0)]+[F(u[l-j],u[l]) for j in range(1,l)]+[F(0)]
    @lru_cache(None)
    def V(_q,_p):
        if not tau:return M
        p=real(_p);q=real(_q);A=mp.zeros(n);r=lambda z:(1-mp.cospi(14*z))*(1+mp.cospi(2*z))
        for x in range(n):
            v=(x+q)/n;A[x,x]=mp.cospi(14*v)+r(v)/10+r(v)*mp.sinpi(2*v)/100-mp.mpf('.1');w=mp.mpc(-3,-4)/1000*r(v+mp.mpf('.5')+mp.mpf(1)/(2*n))*mp.expjpi(2*p/n);A[x,(x+1)%n]+=w;A[(x+1)%n,x]+=mp.conj(w)
        return mp.expm(1j*n*tau*A)*M
    @lru_cache(None)
    def D(z):return mp.diag([e(F(z)*x/n) for x in range(n)])
    J=[];worst=0
    for s in range(4):
        H=mp.zeros(n*n);w=F(n*s,4)
        for c in range(u[l]):
            a=c+w;T=D(-c*beta[1]+w*(3-beta[1]));
            for i in range(1,l+1):
                b=(-4*beta[i]*a,(3*beta[i]-beta[i-1])*a-(w if i==1 else 0));T=V(*b)*T
                if i==1:T=D(c)*T
            T=D(-a/u[l])*T;z=mp.matrix([T[x,y] for x in range(n) for y in range(n)]);H+=z*z.H/u[l];worst=max(worst,max(abs(v) for v in T*T.H-mp.eye(n)))
        J.append(H)
    Th=sum(J,mp.zeros(n*n))/4;Id=mp.eye(n*n)/n
    eig=lambda A:list(mp.eighe(A,eigvals_only=True));deferr=max(abs(v) for v in Th-Id);fe=max(abs(v) for v in J[0]-Id)
    ev=eig(4*Th-J[0]);ck(min(ev)>-mp.mpf('1e-146') and worst<mp.mpf('1e-143'),'Choi CP domination and unitary input')
    x,y,X,Y=1,2,1,2;entry=lambda A:A[x*n+X,y*n+Y]
    def z(v):return mp.nstr(v,14) if abs(v)>mp.mpf('1e-140') else '<1e-140'
    if n==3 and l==3 and t=='1e-80':
        ck(abs(entry(J[0])+mp.mpf(903)*mp.sqrt(3)*tau/1000)<mp.mpf('1e-147'),'literal unmodified first derivative benchmark')
        ck(abs(entry(Th))<mp.mpf('1e-147'),'exact missing integer first derivative in separate direct unitary gauge')
    return dict(N=n,ell=l,tau=t,precision=mp.mp.dps,projective_unitarity_residual=z(worst),
        smallest_eigenvalue_of_four_Theta_minus_Phi=z(min(ev)),physical_full_Principal_Choi_max_entry_error_from_depol=z(fe),
        physical_integer_register_Choi_max_entry_error_from_depol=z(deferr),Phi_test_entry_magnitude=z(abs(entry(J[0]))),Theta_test_entry_magnitude=z(abs(entry(Th))),
        normalized_Phi_Choi_largest=z(max(eig(J[0]))/n))
if __name__=='__main__':
    rows=[run(3,l,t) for l,t in [(2,'0'),(3,'0'),(2,'1e-80'),(3,'1e-80'),(3,'0.037')]]
    print(json.dumps(dict(scope='direct physical Hermitian literal and independent stress Choi matrices; these tiny clocks do not probe the asymptotic upper bound',rows=rows),indent=2))
