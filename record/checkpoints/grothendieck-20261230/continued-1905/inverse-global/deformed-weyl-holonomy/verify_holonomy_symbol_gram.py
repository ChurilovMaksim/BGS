#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from pathlib import Path
import sys,argparse,json,numpy as np
from scipy.linalg import expm
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'coherent-cross-echo'))
from verify_native_fixed_difference_echo import gg,basef
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_native_deformed_weyl_holonomy import bare,symbol,weyl,L,Li,Ps,Pu,rho,norm,require
TAU=.0002
CO=symbol();ZS=[np.array(z) for z in [(1,0),(0,1),(-1,1)]]
def derivatives(q,p):
    z=2*np.pi*q;zp=2*np.pi*p
    r=(1-np.cos(7*z))*(1+np.cos(z))
    rq=14*np.pi*np.sin(7*z)*(1+np.cos(z))-2*np.pi*(1-np.cos(7*z))*np.sin(z)
    zs=z+np.pi
    rs=(1-np.cos(7*zs))*(1+np.cos(zs))
    rsq=14*np.pi*np.sin(7*zs)*(1+np.cos(zs))-2*np.pi*(1-np.cos(7*zs))*np.sin(zs)
    gq=-14*np.pi*np.sin(7*z)+rq/10+(rq*np.sin(z)+2*np.pi*r*np.cos(z))/100+rsq*(-.6*np.cos(zp)-.8*np.sin(zp))/100
    gp=rs*2*np.pi*(.6*np.sin(zp)-.8*np.cos(zp))/100
    return gq,gp

def flow(q,p,t,v=None,steps=4):
    q=q.copy();p=p.copy();w=np.zeros_like(q);h=t/steps
    def rhs(q,p):
        gq,gp=derivatives(q,p)
        z=0. if v is None else v[0]*gq-v[1]*gp
        return -gp/(2*np.pi),gq/(2*np.pi),z
    for _ in range(steps):
        a,b,c=rhs(q,p);d,e,f=rhs(q+h*a/2,p+h*b/2);g,i,j=rhs(q+h*d/2,p+h*e/2);k,l,m=rhs(q+h*g,p+h*i)
        q+=h*(a+2*d+2*g+k)/6;p+=h*(b+2*e+2*i+l)/6;w+=h*(c+2*f+2*j+m)/6
    return q%1,p%1,w

def calc(Q,m,bad=False):
    q,p=np.meshgrid(np.arange(Q)/Q,np.arange(Q)/Q,indexing='ij');f=[]
    def h(q,p,sg):
        if sg>0:
            q,p,_=flow(q,p,TAU);return (3*q-4*p)%1,(-2*q+3*p)%1
        q,p=(3*q+4*p)%1,(2*q+3*p)%1;q,p,_=flow(q,p,-TAU);return q,p
    for z in ZS:
        s=Ps@z;u=-Pu@z
        phase=np.zeros_like(q);x,y=q.copy(),p.copy()
        for j in range(1,m+1):
            x,y=h(x,y,-1);_,_,w=flow(x,y,TAU,(rho**j)*s);phase+=w
        x,y=q.copy(),p.copy()
        for j in range(m):
            _,_,w=flow(x,y,TAU,(rho**j)*u);phase+=w;x,y=h(x,y,1)
        f.append(np.exp(((-1 if bad else 1)*1j)*phase-2j*np.pi*(z[1]*q+z[0]*p)))
    return np.array([[np.mean(np.conj(x)*y) for y in f] for x in f])
def finite(n,m):
    W={k:weyl(n,*k).toarray() for k in CO};M=bare(n);M=np.exp(2j*np.pi*(3*n-1)/8)*M
    def A(v):return sum(c*np.exp(2j*np.pi*np.dot(k,v)/n)*W[k] for k,c in CO.items())
    def U(x):return expm(1j*n*TAU*A(L@x))@M
    U0=U(np.zeros(2));hs=[]
    for z in ZS:
        s=Ps@z;u=-Pu@z
        S=np.eye(n,dtype=complex);T=S.copy();v=s.copy()
        for _ in range(m):S=U(v)@S;v*=rho
        v=rho*u
        for _ in range(m):T=U(v).conj().T@T;v*=rho
        S=np.linalg.matrix_power(U0.conj().T,m)@S;T=np.linalg.matrix_power(U0,m)@T
        hs.append(S@weyl(n,-int(z[1]),int(z[0])).toarray()@T.conj().T)
    return np.array([[np.trace(x.conj().T@y)/n for y in hs] for x in hs])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--wrong-phase',action='store_true');a=p.parse_args();out=[]
    q=np.array([.03,.21,.53]);r=np.array([.18,.71,.39]);_,gq,gp=gg(q,r,CO);a1,a2=derivatives(q,r)
    require(max(np.max(abs(a1-gq)),np.max(abs(a2-gp)))<1e-10,'independent reflected derivative convention')
    for m in [1,2]:
        fine=calc(512,m,a.wrong_phase);coarse=calc(256,m,a.wrong_phase);qe=norm(fine-coarse)
        require(qe<1e-6,'continuum quadrature not refined')
        es=[]
        for n in [21,41,81]:
            H=finite(n,m);e=norm(H-fine);es.append(e)
            out.append(dict(m=m,n=n,tau=TAU,gram_error=e,quadrature_error=qe))
        # Positive route uses a fixed nonliteral stress where large-n comparison must improve;
        # wrong sign is calibrated to fail the actual error-decay/nonzero phase check.
        require(es[-1]<.5*es[0] and es[-1]<5e-5,'wrong principal holonomy phase or no fixed-clock convergence')
    if a.wrong_phase:raise RuntimeError('wrong phase did not fail as intended')
    print(json.dumps(out,indent=2))
