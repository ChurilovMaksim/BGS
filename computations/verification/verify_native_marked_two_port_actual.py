#!/usr/bin/env python3
"""Finite algebra and quadrature for actual marked two-port formulas.
Does not certify the N→∞ native good-set theorem or any Ward limit.
"""
import argparse, itertools, json, math
import numpy as np
from fractions import Fraction as Q

def require(c,msg):
    if not bool(c): raise RuntimeError(msg)

def close(a,b,msg,tol=2e-8):
    require(np.max(np.abs(np.asarray(a)-np.asarray(b))) <= tol,msg)

def unitary(n,rng):
    m=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    q,r=np.linalg.qr(m);return q*(np.diag(r)/np.abs(np.diag(r)))[None,:]

def poisson_nodes(t,k):
    z=np.exp(2j*np.pi*np.arange(k)/k); return (t+z)/(1+t*z)

def greens(U,r,z,ws):
    n=len(U); return np.linalg.inv(np.eye(n)-r*z*np.asarray(ws)[..., :,None]*U)

def fields(G):
    H=2*np.real(np.diagonal(G,axis1=-2,axis2=-1))-1
    return H,H.mean(axis=-1)

def conditional_tests(rng):
    count=0;worst=0.0
    for n,r,t,which in itertools.product((3,5,7),(.35,.68),(.18,.48,.7),range(2)):
        U=unitary(n,rng); z=np.exp(1j*rng.uniform(-np.pi,np.pi)); other=np.exp(1j*rng.uniform(-np.pi,np.pi,n)); other[::2]*=.74
        i=which;w=poisson_nodes(t,512);rows=np.broadcast_to(other,(len(w),n)).copy();rows[:,i]=w
        G=greens(U,r,z,rows);H,X=fields(G);other[i]=t;G0=greens(U,r,z,other);H0,X0=fields(G0);d=X-X0
        close(X.mean(),X0,'exact conditional mean',tol=3e-10)
        close(H[:,i].mean(),H0[i],'diagonal conditional mean',tol=3e-10)
        require(np.max(np.abs(d))<=4*r/(n*(1-r*r))+1e-10,'bounded real martingale increment')
        bound=4*r*r*(1-t*t)/(n*n*(1-r*r)**2)*H0[i]
        v=np.mean(d*d);require(v<=bound+1e-10,'pointwise conditional variance bound')
        worst=max(worst,float(v/max(bound,1e-30)));count+=1
    return count,worst

def martingale_tests(rng):
    n=3;grid=64;count=0
    for r,t in ((.28,.25),(.39,.55),(.57,.36)):
        U=unitary(n,rng);z=np.exp(.673j);nodes=poisson_nodes(t,grid);ws=np.stack(np.meshgrid(nodes,nodes,nodes,indexing='ij'),axis=-1)
        G=greens(U,r,z,ws);H,X=fields(G);physical=np.full(n,t,dtype=complex);_,x0=fields(greens(U,r,z,physical));
        Y=[np.full((1,1,1),x0)]
        for k in range(1,n):
            Xk=X.mean(axis=tuple(range(k,n)),keepdims=True)
            reset=ws.copy();reset[...,k:]=t;_,direct=fields(greens(U,r,z,reset))
            close(Xk,direct,'martingale analytic conditional expectation',tol=3e-9);Y.append(Xk)
        Y.append(X)
        vs=[];term=0.0;K=4*r/(n*(1-r*r))
        for k in range(n):
            d=Y[k+1]-Y[k];v=np.mean(d*d,axis=k,keepdims=True);Di=H[...,k].mean(axis=tuple(range(k,n)),keepdims=True)
            require(np.max(np.abs(d))<=K+1e-8,'martingale bound on every increment');require(np.max(v-4*r*r*(1-t*t)/(n*n*(1-r*r)**2)*Di)<=1e-8,'predictable pointwise variance');vs.append(v.mean())
            term+=float(np.mean((6*Y[k]**2+4*K*Y[k]+K*K)*v))
        close(X.var(),sum(vs),'orthogonal martingale variance',tol=2e-9)
        require(X.mean()>=0 and X.min()>=-1e-10,'positive spectral density')
        require(np.mean(X**4)<=x0**4+term+1e-8,'fourth power martingale telescoping bound')
        Ym=np.maximum.reduce([np.broadcast_to(y,X.shape) for y in Y]);require(np.mean(Ym**4)**.25<=4/3*np.mean(X**4)**.25+1e-9,'Doob L4 finite check');count+=1
    return count

def cross_tests(rng):
    count=0;corrections=[];grid=128;origins=np.exp(2j*np.pi*np.arange(128)/128)
    for r,t in ((.4,.28),(.65,.48),(.75,.3)):
        n=3;U=unitary(n,rng);h=1-t*t;nodes=poisson_nodes(t,grid);rows0=np.full(n,t,dtype=complex)
        acc=0j;der=0.0;diag=0.0;trace=0.0;extra=0.0
        for z in origins:
            G=greens(U,r,z,rows0);H,x=fields(G);m=math.exp(-x)*(1+x*x);dR=-2/n**2*np.real(np.trace(G@G-G));sumdelta=0j
            for i,j in itertools.permutations(range(n),2):
                k=3-i-j;ws=np.broadcast_to(rows0,(grid,n)).copy();ws[:,k]=nodes;G0=greens(U,r,z,ws)
                delta=(h/t)**2*G0[:,i,j]*G0[:,j,i];sumdelta+=delta.mean()
                alpha=(h*G0[:,i,i]-1)/t;beta=(h*G0[:,j,j]-1)/t
                extra+=m*np.real(np.mean((alpha*beta-1)*delta.conj()))/len(origins)
                count+=1
            expect=(h/t)**2*(np.trace(G@G)-np.sum(np.diag(G)**2));close(sumdelta,expect,'actual Poisson marked analytic product contraction',tol=1e-10)
            acc+=m*sumdelta/len(origins);der+=m*dR/len(origins);trace+=m*np.real(np.trace(G))/len(origins);diag+=m*np.real(np.sum(np.diag(G)**2))/len(origins)
        exact=-(h*n/t)**2/2*der+(h/t)**2*(trace-diag)
        close(acc.real,exact,'marked transmission sign including finite diagonal and trace correction',tol=1e-10)
        require(abs(der)>1e-7,'nonconstant marker gives a nonzero derivative control');corrections.append(float(extra))
    return count,corrections

def exact_tail_tests():
    count=0
    for z,x,q,k in itertools.product(map(Q,range(5)),map(Q,range(5)),(Q(1,2),Q(1),Q(3)),(Q(1),Q(2))):
        if z>x:continue
        # bad product cutoff: on small X use Q Z; on large X use X^4/Q^2
        rhs=q*z if x<=q else x**4/q**2
        require(z*x<=rhs,'positive bad product high-moment split');count+=1
    return count

def ratio_tests(rng):
    count=0
    # exact derivative integral vs ratio, independent quadrature for arbitrary finite unitary
    from numpy.polynomial.legendre import leggauss
    q,w=leggauss(48)
    for n,a,b,R in itertools.product((3,5,7),(.12,.6),(1.2,2.4),(.7,3.1)):
        U=unitary(n,rng);angles=np.linalg.eigvals(U);z=np.exp(1j*rng.uniform(-np.pi,np.pi));ys=b+a*q;s=.31;zz=z*np.exp(2j*np.pi*s/n);r=np.exp(-ys[:,None]/n)
        X=(1-r*r)/(np.abs(1-r*zz*angles[None,:])**2);X=X.mean(axis=1)
        A=np.exp(-(b+a)/n);C=np.exp(-(b-a)/n);Z=np.exp(-2*a)*np.prod(np.abs(1-C*zz*angles)**2/np.abs(1-A*zz*angles)**2)
        close(np.log(Z),-a*np.dot(w,X),'fixed ratio minus integral of positive Poisson density',tol=2e-9)
        x0=np.mean((1-np.exp(-2*R/n))/np.abs(1-np.exp(-R/n)*z*angles)**2);require(X.min()>0 and x0>0,'positive ratio density comparison');count+=1
    return count

def adverse(mode):
    if mode=='bad-mark-sign':
        d=Q(3,5);h=Q(1,3);n=Q(7);t=Q(2,3);trans=-(h*n/t)**2*d/2
        require(trans==(h*n/t)**2*d/2,'marked derivative sign')
    if mode=='bad-tail':
        q=Q(1);x=z=Q(3);require(z*x<=q*z,'bad product cannot use small-field bound on high field')
    if mode=='bad-martingale':
        require(Q(4)**2<=Q(2)**2,'false unbounded increment guard')
    raise RuntimeError('invalid implementation did not fail')

def main():
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=['bad-mark-sign','bad-tail','bad-martingale']);args=p.parse_args()
    if args.adverse:adverse(args.adverse)
    rng=np.random.default_rng(20261230);one,worst=conditional_tests(rng);cross,err=cross_tests(rng)
    out=dict(conditional_rows=one,max_variance_ratio=worst,martingale_arrays=martingale_tests(rng),marked_cross_cells=cross,finite_cross_corrections=err,exact_tail_splits=exact_tail_tests(),ratio_integrals=ratio_tests(rng))
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=='__main__':main()
