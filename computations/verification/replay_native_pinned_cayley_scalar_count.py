"""S1-S3 physical pair-count algebra tests; not an asymptotic verification.

Uses the definitions from the companion T1-T5 replay. All operator signs,
normalizations and cyclic corrections are checked on the actual unitary and
a separate finite-strength stress family. Exact root-grid Fourier coefficient
folding is checked at 115 decimal working digits for both parity classes.
"""
import mpmath as p
from replay_native_pinned_cayley_pair_probe import check, native, ad, hs, tr

def norm_inf(vals):
    return max(abs(z) for z in vals)

def grid_case(t,n,s):
    phi=p.pi/t if t%2==0 else p.mpf(0)
    beta=-p.exp(p.j*phi)
    r=p.exp(-s/n)
    d=(1+r)/(1-r)
    vals=[p.tan((2*p.pi*j/t-phi)/2) for j in range(t)]
    F=[y/(y-p.j*d) for y in vals]
    c0=(1-r)*(1-r**(t-1))/(2*(1+r**t))
    coeff=[c0]+[(1-r*r)/2*r**(h-1)*beta**h/(1+r**t) for h in range(1,t)]
    coeff2=[p.fsum(coeff[j]*coeff[(h-j)%t] for j in range(t)) for h in range(t)]
    err=[]
    for j in range(t):
        point=p.exp(-2*p.pi*p.j*j/t)
        err.extend((p.fsum(b*point**h for h,b in enumerate(coeff))-F[j],
                    p.fsum(b*point**h for h,b in enumerate(coeff2))-F[j]**2,
                    -p.j*p.fsum((beta*point)**h for h in range(1,t))-vals[j]))
    check(norm_inf(err)<p.mpf('1e-95'),'folding',t)
    return coeff,norm_inf(err)

def check_one(n,t,tau,s):
    K,M=native(n,tau); U=K*M; V=ad(M); W=ad(U)
    I=p.eye(n*n); phi=p.pi/t if t%2==0 else p.mpf(0)
    X0=p.exp(p.j*phi)*ad(K); Y0=p.exp(-p.j*phi)*V
    C=-p.j*(X0-I)*(X0+I)**-1; D=-p.j*(Y0-I)*(Y0+I)**-1
    r=p.exp(-s/n); d=(1+r)/(1-r)
    B=D*(D-p.j*d*I)**-1; L=I-B
    A=(1-r)/2*(I+W)*(I-r*W)**-1
    Z=B+L*(I-A*B)**-1*A*L
    # Similarity rather than unitary conjugation suffices for the trace
    # because S_0^2=(I+D^2)^-1.
    ztr=tr((I-p.j*d*(C+D)*(I+D**2)**-1)**-1)
    err=[ztr-tr(Z)]
    rem=tr(Z-A-B)+2*tr(A*B)-tr(A*B*B)-tr(A*A*B)
    rho=p.cot(p.pi/(2*t))/d
    rho=rho/p.sqrt(1+rho**2)
    check(abs(rem)<=(3+1/(1-rho))*hs(A*B)**2+p.mpf('1e-92'),'trace tail')
    c,ge=grid_case(t,n,s)
    for j in (1,2):
        terms=[]
        for h in range(t):
            q=tr(A**j*V.H**h)
            check(abs(p.im(q))<p.mpf('1e-94') and p.re(q)>-p.mpf('1e-94'),'positive',n,tau,h,j)
            terms.append(q)
        err.append(p.fsum(x*y for x,y in zip(c,terms))-tr(A**j*B))
    Wmult=p.matrix(n)
    for h in range(t): Wmult+=p.conj(tr(M**h))*M**h/t
    for m in (1,2):
        bmax=3
        Y=p.matrix(n); want=p.mpc(0)
        for b in range(bmax):
            Y+=(M.H**b)*U**m*M**b/bmax
            for k in range(bmax):
                ell=b-k; X=(M**(-ell))*U**m*(M**ell)*U.H**m
                for h in range(t):
                    want+=p.conj(tr(M**h))*tr(M**h*X)/(t*bmax*bmax)
        err.append(tr(Wmult*Y*Y.H)-want)
    check(norm_inf(err)<p.mpf('1e-90'),'physical',n,tau,s)
    return max(norm_inf(err),ge)

if __name__=='__main__':
    p.mp.dps=115
    orders={3:4, 5:6}  # Exact orders verified by the companion integer replay.
    err=[]
    for t in (2,3,4,5,6,7,10,15,28,47):
        for s in (p.mpf(1)/3,p.mpf(4)/3,p.mpf(20)):
            err.append(grid_case(t,t+2,s)[1])
    print('grid cases',len(err),'max',p.nstr(max(err),6),flush=True)
    for n in (3,5):
        for tau in (p.mpf('1e-80'),p.mpf('0.009')):
            e=check_one(n,orders[n],tau,p.mpf(4)/3)
            print('n',n,'tau',p.nstr(tau,3),'max scalar residual',p.nstr(e,6),flush=True)
