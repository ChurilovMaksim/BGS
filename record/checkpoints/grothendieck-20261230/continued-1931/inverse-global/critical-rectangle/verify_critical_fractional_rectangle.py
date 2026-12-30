#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys,argparse,json,numpy as np,math
from scipy.linalg import expm
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'signed-coproduct-recovered'))
from verify_native_signed_difference_level_coproduct import bare,symbol,weyl
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'coherent-cross-echo'))
from verify_native_fixed_difference_echo import gg
CO=symbol();L=np.array([[3,-4],[-2,3]],dtype=int);TAU=.001

def require(c,m):
    if not c:raise RuntimeError(m)
def opnorm(a):return float(np.linalg.norm(a,2))
def derivatives(q,p):
    z=2*np.pi*q;zp=2*np.pi*p
    def rder(z):
        c,s=np.cos(z),np.sin(z);C,S=np.cos(7*z),np.sin(7*z)
        r=(1-C)*(1+c);rq=14*np.pi*S*(1+c)-2*np.pi*(1-C)*s
        rqq=(14*np.pi)**2*C*(1+c)-56*np.pi**2*S*s-(2*np.pi)**2*(1-C)*c
        return r,rq,rqq
    r,rq,rqq=rder(z);rs,rsq,rsqq=rder(z+np.pi)
    f=-.6*np.cos(zp)-.8*np.sin(zp);fp=2*np.pi*(.6*np.sin(zp)-.8*np.cos(zp));fpp=-(2*np.pi)**2*f
    gq=-14*np.pi*np.sin(7*z)+rq/10+(rq*np.sin(z)+2*np.pi*r*np.cos(z))/100+rsq*f/100
    gp=rs*fp/100
    gqq=-(14*np.pi)**2*np.cos(7*z)+rqq/10+(rqq*np.sin(z)+4*np.pi*rq*np.cos(z)-(2*np.pi)**2*r*np.sin(z))/100+rsqq*f/100
    gqp=rsq*fp/100;gpp=rs*fpp/100
    return gq,gp,gqq,gqp,gpp

def flow(Q,vs,steps,bad=False):
    q,p=np.meshgrid(np.arange(Q)/Q,np.arange(Q)/Q,indexing='ij');a=np.ones_like(q);d=a.copy();b=np.zeros_like(q);c=b.copy();s=np.zeros((len(vs),Q,Q));P=s.copy();R=s.copy();t=s.copy()
    v=np.array(vs);v1=v[:,0,None,None];v2=v[:,1,None,None];dt=TAU/steps
    def rhs(state):
        q,p,a,b,c,d,s,P,R,t=state
        gq,gp,gqq,gqp,gpp=derivatives(q,p)
        x11=-gqp/(2*np.pi);x12=-gpp/(2*np.pi);x21=gqq/(2*np.pi);x22=gqp/(2*np.pi)
        A=v1*gq-v2*gp;g1=v1*gqq-v2*gqp;g2=v1*gqp-v2*gpp
        Gq=g1*a+g2*c;Gp=g1*b+g2*d
        B=.5*(v1*v1*gqq-2*v1*v2*gqp+v2*v2*gpp)
        T=B+( -1 if bad=='bracket' else 1)*(P*Gp-R*Gq)/(4*np.pi)
        return (-gp/(2*np.pi),gq/(2*np.pi),x11*a+x12*c,x11*b+x12*d,x21*a+x22*c,x21*b+x22*d,A,Gq,Gp,T)
    state=(q,p,a,b,c,d,s,P,R,t)
    for _ in range(steps):
        k1=rhs(state);k2=rhs(tuple(x+dt*y/2 for x,y in zip(state,k1)));k3=rhs(tuple(x+dt*y/2 for x,y in zip(state,k2)));k4=rhs(tuple(x+dt*y for x,y in zip(state,k3)))
        state=tuple(x+dt*(z1+2*z2+2*z3+z4)/6 for x,z1,z2,z3,z4 in zip(state,k1,k2,k3,k4))
    return state

def geom(J,v,w):
    a,b,c,d=J
    det=v[0]*w[1]-v[1]*w[0]
    return 2*np.pi*(det-w[1]*(v[1]*b+v[0]*d)+w[0]*(v[1]*a+v[0]*c))
def quantize(n,a):
    Q=a.shape[0];co=np.fft.fft(np.fft.ifft(a,axis=1),axis=0)/Q
    us=np.arange(-Q//2,Q-Q//2);j=np.arange(n)
    base=np.exp(2j*np.pi*j[:,None]*us[None,:]/n);out=np.zeros((n,n),complex)
    for l in us:
        val=base@(co[us%Q,l%Q]*np.exp(2j*np.pi*us*l/(2*n)))
        out[j,(j+l)%n]+=val
    return out

def gauss():
    out=[]
    for n in [81,121,201]:
        j=np.arange(n);v=sum(np.exp(-np.pi*(j+a*n)**2/n) for a in range(-4,5));v=v/np.linalg.norm(v)
        er=0.;cnt=0
        for u,l in [(0,0),(2,-3),(int(np.sqrt(n)),int(-np.sqrt(n))),(int(-2*np.sqrt(n)),int(np.sqrt(n)))]:
            c=np.vdot(v,weyl(n,u,l)@v);q=np.exp(-np.pi*(u*u+l*l)/(2*n));er=max(er,abs(c-q));cnt+=1
        require(er<1e-11,'Gaussian critical overlap filter')
        out.append(dict(n=n,count=cnt,max_absolute_error=er))
    return out

def finite(n,state,v,w,bad,onset=False):
    q,p,*_=state;J=state[2:6];S,P,R,T=state[6:10]
    W={k:weyl(n,*k).toarray() for k in CO};M=bare(n);G0=sum(c*W[k] for k,c in CO.items());K0=expm(1j*n*TAU*G0);U0=K0@M
    def A(v):return sum(c*np.exp(2j*np.pi*np.dot(k,v)/n)*W[k] for k,c in CO.items())
    def E(v):return expm(1j*n*TAU*A(np.sqrt(n)*np.array(v)))@K0.conj().T
    ev,ew,es=E(v),E(w),E(v+w)
    err=opnorm(ev-quantize(n,np.exp(1j*np.sqrt(n)*S[0]+1j*T[0])))
    area=(P[0]*R[1]-R[0]*P[1])/(4*np.pi)
    theta=T[2]-T[1]-T[0]-( -1 if bad=='area' else 1)*area
    theta_g=geom(J,v,w)
    discrepancy=float(np.max(abs(theta-theta_g)))
    require(discrepancy<2e-7,'wrong critical mixed area sign or transport equation')
    pe=opnorm(es@ew.conj().T@ev.conj().T-quantize(n,np.exp(1j*theta)))
    # Exact actual integer deck plaquette and ordinary half-phase commutator.
    Li=np.array([[3,4],[2,3]],dtype=int)
    z=np.rint(np.sqrt(n)*v).astype(int);d=np.rint(np.sqrt(n)*w).astype(int)
    if not onset:z=Li@z;d=Li@d
    def G(x):return weyl(n,-int(x[1]),int(x[0])).toarray()
    def C(x):return expm(1j*n*TAU*A(L@x))@M
    P0=C(z+d)@C(d).conj().T@U0@C(z).conj().T
    QG=U0@G(z)@U0.conj().T;det=int(z[0]*d[1]-z[1]*d[0]);Z=G(L@z);D=G(L@d)
    P1=np.exp(((-1 if bad=='scalar' else 1)*2j*np.pi)*det/n)*Z@D@QG.conj().T@D.conj().T@QG@Z.conj().T
    ee=opnorm(P0-P1);require(ee<5e-9,'wrong ordinary deck area scalar')
    theta_int=geom(J,(L@z)/np.sqrt(n),(L@d)/np.sqrt(n))
    ie=opnorm(P0-quantize(n,np.exp(1j*theta_int)))
    return dict(n=n,relative_kick_error=err,rectangle_error=pe,integer_deck_error=ee,integer_rectangle_error=ie,phase_identity_error=discrepancy)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--bad',choices=['bracket','area','scalar'],default='');p.add_argument('--onset',action='store_true');a=p.parse_args()
    q=np.array([.03,.21,.53]);y=np.array([.18,.71,.39]);_,gq,gp=gg(q,y,CO);b1,b2,*_=derivatives(q,y)
    require(max(np.max(abs(gq-b1)),np.max(abs(gp-b2)))<1e-10,'reflected native analytic derivative check')
    if a.onset:
        TAU=.002;v=np.array([.91,.37]);w=np.array([-.62,.83])
    else:
        v=np.array([.22,.11]);w=np.array([-.16,.19])
    vs=[v,w,v+w]
    fine=flow(192,vs,32,a.bad);coarse=flow(96,vs,16,a.bad)
    tg=geom(fine[2:6],v,w);cg=geom(coarse[2:6],v,w)
    # refine on coincident grid positions
    eq=float(np.max(abs(tg[::2,::2]-cg)));require(eq<1e-6,'rectangle flow tangent RK refinement')
    out=[finite(n,fine,v,w,a.bad,a.onset) for n in ([21,41,81,161,321] if a.onset else [41,81,161,321])]
    if not a.onset: require(out[-1]['rectangle_error']<.7*out[0]['rectangle_error'] and out[-1]['relative_kick_error']<.7*out[0]['relative_kick_error'],'critical op-norm convergence stress')
    if a.bad:raise RuntimeError('negative control did not fail as intended')
    print(json.dumps(dict(status=("Pre-asymptotic large-shift stress; not an op-norm convergence pass" if a.onset else "Calibrated compact-shift convergence stress"),tau_nonliteral=TAU,refinement_error=eq,gaussian=gauss(),cases=out),indent=2))
