#!/usr/bin/env python3
"""Actual nonflat singular components and Weyl recentering with arbitrary adaptive labels."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np
from scipy.linalg import expm
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from fractions import Fraction as R
import itertools,math,json,mpmath as mp
def req(b,t):
    if not b:raise RuntimeError(t)
def coef():
    r={0:R(1),1:R(1,2),-1:R(1,2),6:R(-1,4),-6:R(-1,4),8:R(-1,4),-8:R(-1,4),7:R(-1,2),-7:R(-1,2)}
    get=lambda k:r.get(k,R(0));co={}
    for k in range(-9,10):
        co[k,0]=(R(int(abs(k)==7),2)+get(k)/10-R(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in r:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(-4,1000));co[k,-1]=(sg*r[k]*R(-3,1000),sg*r[k]*R(4,1000))
    return {d:ab for d,ab in co.items() if any(ab)}
CO=coef()
def bare(n):
    j=np.arange(n)[:,None]/n;k=np.arange(n)[None,:]/n
    vals=sum(np.exp(-2j*np.pi*n*(3*j*j-2*j*(k+ell)+3*(k+ell)**2)/8) for ell in range(4))
    return np.exp(2j*np.pi*(3*n-1)/8+1j*np.pi/4)/(2*np.sqrt(n))*vals
def weyl(n,u,l):
    j=np.arange(n);v=np.zeros((n,n),complex);v[j,(j+l)%n]=np.exp(2j*np.pi*u*(j+l/2)/n);return v
def matrix(n,t):
    if not t:return bare(n)
    js=np.arange(n);row=[];col=[];vals=[]
    for (u,l),(a,b) in CO.items():
        row.extend(js);col.extend((js+l)%n);vals.extend(complex(a,b)*np.exp(2j*np.pi*u*(js+l/2)/n))
    A=coo_matrix((vals,(row,col)),shape=(n,n)).tocsr()
    req(np.max(abs((A-A.conj().T).toarray()))<1e-11,"true real symbol")
    return expm_multiply(1j*t*n*A,bare(n),traceA=1j*t*n*A.diagonal().sum())
from scipy.linalg import schur
def chart(X):
    n=len(X);j=np.arange(n);u=j[:,None];l=j[None,:]
    return np.fft.fft(X[u,(u+l)%n],axis=0)*np.exp(-1j*np.pi*u*l/n)/np.sqrt(n)
def unchart(c):
    n=len(c);j=np.arange(n);u=j[:,None];l=j[None,:];X=np.zeros((n,n),complex)
    X[u,(u+l)%n]=np.fft.ifft(c*np.exp(1j*np.pi*u*l/n)*np.sqrt(n),axis=0);return X
def unit(r,n):
    x=r.normal(size=(n,n))+1j*r.normal(size=(n,n));return np.linalg.qr(x)[0]
def main():
    rng=np.random.default_rng(180622);counts=dict(positive_fejer=0,true_filter=0,plateau=0,product_center=0,support=0,adaptive_state=0,actual_floquet_pair=0,wrong_untranslated=0,nonflat=0,flat_excluded=0,arbitrary_rank=0)
    mx=dict(translation=0.,folded_product=0.,filter_ratio=0.,frobenius=0.);details=[]
    for n in (17,31,41,61,83):
        j=np.arange(n);z=np.minimum(j,n-j);rad=np.hypot(z[:,None],z[None,:]);U=matrix(n,.0009);t,v=schur(U,output='complex')
        req(np.linalg.norm(U@v-v@t)<1e-10,'true physical eigenbasis')
        left=unit(rng,n);right=unit(rng,n)
        for k,r in itertools.product((1,2),(1,3,n//2,n-1,n)):
            f=lambda a:np.maximum(1-z/a,0);fe=f(k)
            req(np.fft.ifft(fe).real.min()>-1e-13 and abs(np.fft.ifft(fe).sum()-1)<1e-12,'positive normalized finite Fejer');counts['positive_fejer']+=1
            g=2*f(2*k)-f(k);V=g[:,None]*g[None,:];src=left[:,:r]@right[:,:r].conj().T/np.sqrt(r)
            norm=np.linalg.norm(src,2);eta=(np.linalg.norm(src.conj().T@src,'fro')**2-np.linalg.norm(src,'fro')**4/n)/(norm**2*np.linalg.norm(src,'fro')**2)
            req(abs(eta-(1-r/n))<4e-13,'all partial isometry ranks incl full');counts['arbitrary_rank']+=1;counts['flat_excluded']+=int(r==n);counts['nonflat']+=int(r<n)
            any_state=src
            for jj in range(5):
                c=chart(any_state);req(np.linalg.norm(unchart(c)-any_state)<1e-12,'ordinary finite gauge chart')
                a=(abs(c)**2);mask=rad<=k
                masses=np.fft.ifft2(np.fft.fft2(a)*np.fft.fft2(mask)).real
                center=np.unravel_index(np.argmax(masses),a.shape) if jj%2 else tuple(rng.integers(0,n,2))
                Z=weyl(n,-int(center[0]),-int(center[1]))@any_state;Y=unchart(V*chart(Z));err0=np.linalg.norm(Z.conj().T@Z-any_state.conj().T@any_state);mx['translation']=max(mx['translation'],float(err0))
                req(err0<2e-12,'left uncentering preserves right Gram');counts['product_center']+=1
                e=np.sqrt(max(0,a.sum()-masses[center]));req(np.linalg.norm(Y-Z)<=e+2e-12,'true plateau on arbitrary translated ball');counts['plateau']+=1
                mx['filter_ratio']=max(mx['filter_ratio'],float(np.linalg.norm(Y,2)/norm));req(np.linalg.norm(Y,2)<=9*norm+1e-12,'uniform operator filter');counts['true_filter']+=1
                yy=chart(Y.conj().T@Y);forbidden=rad>4*np.sqrt(2)*k+1e-10;ferr=np.linalg.norm(yy[forbidden]);mx['folded_product']=max(mx['folded_product'],float(ferr));req(ferr<3e-12,'true product differential support after folds');counts['support']+=1
                lhs=np.linalg.norm(chart(any_state.conj().T@any_state)[forbidden]);req(lhs<=10*norm*e+3e-12,'mixed HS bound, all states and arbitrary adaptive centers');counts['adaptive_state']+=1
                alt=np.linalg.norm(chart(any_state@any_state.conj().T)-chart(any_state.conj().T@any_state));counts['wrong_untranslated']+=int(alt>.01)
                any_state=U@any_state@U.conj().T
        for il,ir in ((0,0),(1,2),(2,0),(n//2,n//2),(n-1,2)):
            X=np.outer(v[:,il],v[:,ir].conj());cs=abs(chart(X))**2;req(abs(cs.sum()-1)<1e-12,'true Floquet ambiguity probability')
            for k in (2.,3.,.13*n):
                miss=1-np.max(np.fft.ifft2(np.fft.fft2(cs)*np.fft.fft2(rad<=k)).real);req(miss>1e-5,'finite actual all-center individual cross-ambiguity escape')
                details.append(dict(n=n,pair=[il,ir],radius=k,min_outside=float(miss)));counts['actual_floquet_pair']+=1
    req(counts['wrong_untranslated']>80 and counts['actual_floquet_pair']>60,'untranslated and rank controls')
    return dict(status='PASS',scope='Actual Gabor/Weyl matrices and original-periodic-Fresnel physical U at explicitly nonliteral stress 0.0009, all-center minima finite; not an asymptotic proof.',counts=counts,max_errors=mx,finite_pairs=details)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
