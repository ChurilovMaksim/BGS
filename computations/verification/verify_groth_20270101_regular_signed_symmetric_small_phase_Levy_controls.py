#!/usr/bin/env python3
"""Finite actual Haar-rank-one determinant / symmetric Taylor controls.
Not a proof of uniform integrability, the weak generator, or native BGS."""
import json, math
import numpy as np


def require(pred, context):
    if not pred: raise RuntimeError(f"control failed: {context}")


def det_quotient(U,V,z):
    n=len(U); eye=np.eye(n)
    return np.linalg.det(eye-z*V.conj().T)/np.linalg.det(eye-z*U.conj().T)


def main():
    rng=np.random.default_rng(20270101); out={}; count=0; err=0.; sign_bad=0.; scaled=0.; exact_good=0.; bad_count=0.
    for N in [3,5,11,21,41,81]:
        for trial in range(10):
            x=np.arange(N,dtype=float)+rng.uniform(-.45,.45,N)
            if trial%3==0: x[:max(2,N//4)]=x[0]
            x-=rng.random()*N
            ev=np.exp(2j*np.pi*x/N); U=np.diag(ev)
            v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);w=np.abs(v)**2
            p=1+trial%3
            u=rng.uniform(-2,2,p)+1j*rng.choice([-1,1],p)*rng.uniform(.4,2.,p)
            d=rng.uniform(-2,2,p)+1j*rng.choice([-1,1],p)*rng.uniform(.4,2.,p)
            probes=np.concatenate([u,d]); z=np.exp(2j*np.pi*probes/N)
            a=np.array([np.sum(w*(-zz/ev)/(1-zz/ev)) for zz in z])
            cot=np.array([np.sum(N*w*np.pi/N/(np.tan(np.pi*(ww-x)/N))) for ww in probes])
            require(np.max(np.abs(a-(.5-1j/(2*np.pi)*cot)))<2e-12,(N,trial))
            sign_bad=max(sign_bad,float(np.max(np.abs(a-(.5+1j/(2*np.pi)*cot)))))
            M=1+float(np.max(np.abs(a)))
            for phi in [.1,.014,.0025,.0004]:
                values=[]
                for sign in [-1,1]:
                    delta=np.exp(-1j*sign*phi)-1
                    V=(np.eye(N)+(np.exp(1j*sign*phi)-1)*np.outer(v,v.conj()))@U
                    pred=1+delta*a
                    actual=np.array([det_quotient(U,V,zz) for zz in z])
                    re=float(np.max(np.abs(pred-actual)/np.maximum(1.,np.abs(pred))))
                    err=max(err,re);require(re<4e-11,(N,trial,phi,sign,re))
                    values.append(np.prod(pred[:p])/np.prod(pred[p:]));count+=len(z)
                if phi*M<=.25:
                    sc=abs(values[0]+values[1]-2)/(phi*phi*(M+M*M))
                    scaled=max(scaled,float(sc));require(sc<30.,(N,trial,phi,sc));exact_good+=1
                else: bad_count+=1
    require(sign_bad>.2,sign_bad)
    out['genuine_rank_one']={'determinant_cases':count,'max_relative_error':err,'wrong_cot_sign_adverse_error':sign_bad,'Taylor_good_cases':exact_good,'Taylor_bad_cases':bad_count,'max_normalized_symmetric_second_difference':scaled}
    # Adversarial coefficients (not necessarily true spectra) explicitly test
    # good-set algebra at varied p and tiny φ, independently of determinant.
    count=0; sc=0.;bad=0.
    for p in range(1,9):
        for j in range(200):
            a=(rng.normal(size=2*p)+1j*rng.normal(size=2*p))*rng.uniform(.2,200.)
            M=1+np.max(np.abs(a));phi=rng.uniform(.005,.24)/M
            pp=np.exp(1j*phi)-1;mm=np.exp(-1j*phi)-1
            plus=np.prod(1+pp*a[:p])/np.prod(1+pp*a[p:])
            minus=np.prod(1+mm*a[:p])/np.prod(1+mm*a[p:])
            x=abs(plus+minus-2)/(phi**2*(M+M*M));sc=max(sc,float(x));require(x<=200.,(p,j,x));count+=1
            # wrong one-sided uncompensated increment is first-order.
            bad=max(bad,abs(plus-1)/(phi*phi*(M+M*M)))
    require(bad>20.,bad)
    out['Taylor_adversarial']={'cases':count,'max_normalized_symmetric_second_difference':sc,'max_wrong_one_sided_second_order_ratio':bad}
    # Exact inverse gamma mean product for q and N; finite N warning avoided.
    max_inv=0.;count=0
    for q in range(1,13):
        for N in [4*q,8*q,16*q,100*q]:
            inv=math.prod(N/(N-j) for j in range(1,2*q+1))
            cap=2.**(2*q)
            require(inv<=cap*(1+1e-14),(q,N,inv,cap));max_inv=max(max_inv,inv/cap);count+=1
    out['gamma_inverse']={'cases':count,'max_fraction_of_elementary_cap':max_inv}
    out['scope']='finite determinant, Taylor, and normalized mark moment controls only';out['status']='PASS';print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__': main()
