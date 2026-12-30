#!/usr/bin/env python3
"""Exact theta exponents and finite Gaussian/Cartan checks; finite bare/nonliteral stress only."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools as it
import math
import json
import random
import numpy as np
from scipy.special import eval_hermite
from scipy.linalg import expm
def req(b,tag):
    if not b:raise RuntimeError(str(tag))
def exponent(ns,ls):
    K=sum(ns)
    return sum(Q(l*l,n)for l,n in zip(ls,ns))-Q(sum(ls)**2,K)
def theta_matrix(ns):
    # coefficient formula in physical comb basis, target reps centred.
    K=sum(ns);r=len(ns)
    J=[range(-(n//2),n//2+1)for n in ns]  # odd sources
    A=list(it.product(*J))
    M=np.zeros((K,len(A)))
    pref=(2**(r-1)*K/math.prod(ns))**.25
    for j,aa in enumerate(A):
        for c in range(-(K//2),K-(K//2)):
            ss=0.
            for sh in it.product(range(-3,4),repeat=r-1):
                ll=[a+n*k for a,n,k in zip(aa[:-1],ns[:-1],sh)]
                last=c-sum(ll)
                if (last-aa[-1])%ns[-1]:continue
                ls=ll+[last]
                ss+=math.exp(-math.pi*float(exponent(ns,ls)))
            M[c%K,j]=pref*ss
    return M,A
def sample(n,degree):
    h=1/(2*np.pi*n);j=np.arange(n)
    out=np.zeros(n)
    for k in range(-2,3):
        y=(j/n+k)/np.sqrt(h)
        out+=eval_hermite(degree,y)*np.exp(-y*y/2)/(np.pi**.25*np.sqrt(2**degree*math.factorial(degree)))
    return out/(np.sqrt(n)*h**.25)
def cat(n):
    j=np.arange(n);x=j[:,None]; y=j[None,:]
    return np.exp(-2j*np.pi*((pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
def generator(n):
    # raw finite modular Weyl coefficients of f(q,p)-1/10; the ordinary symbol has +1/2 shift.
    r={0:1,1:.5,-1:.5,6:-.25,-6:-.25,8:-.25,-8:-.25,7:-.5,-7:-.5}
    co={}
    for k in range(-9,10):
        co[k,0]=.5*(abs(k)==7)+r.get(k,0)/10+(r.get(k-1,0)-r.get(k+1,0))/(200j)-.1*(k==0)
        if k in r:
            co[k,1]=r[k]*(-3-4j)/1000;co[k,-1]=r[k]*(-3+4j)/1000
    j=np.arange(n);A=np.zeros((n,n),complex)
    for (k,l),c in co.items():
        A[j,(j+l)%n]+=c*np.exp(2j*np.pi*((k*(j+pow(2,-1,n)*l))%n)/n)
    req(np.max(abs(A-A.conj().T))<1e-12,"physical generator Hermiticity")
    return A
def fast_triple_prod(n,fs):
    # Stable centered sum for r=3, equal levels; local relative Gaussian tail omitted only numerically.
    K=3*n;out=np.zeros(K,complex);pref=(4*K/n**3)**.25
    radius=int(np.ceil(5*np.sqrt(n)))+2
    for c in range(-K//2+1,K//2+1):
        center=int(round(c/3));ll=np.arange(center-radius,center+radius+1)
        u=ll[:,None];v=ll[None,:];w=c-u-v
        e=((u-c/3)**2+(v-c/3)**2+(w-c/3)**2)/n
        out[c%K]=pref*np.sum(np.exp(-np.pi*e)*fs[0][u%n]*fs[1][v%n]*fs[2][w%n])
    return out
def leakage(n,tau=0.):
    U=cat(n)
    if tau:U=expm(1j*n*tau*generator(n))@U
    v=[sample(n,j)for j in range(3)]
    def val(fs):return .5*fast_triple_prod(n,[fs[2],fs[0],fs[0]])-1/np.sqrt(2)*fast_triple_prod(n,[fs[1],fs[1],fs[0]])+.5*fast_triple_prod(n,[fs[0],fs[2],fs[0]])
    before=np.linalg.norm(val(v));after=np.linalg.norm(val([U@f for f in v]))
    return {"N":n,"tau":tau,"before":float(before),"after":float(after)}
def exact_ordinary_origin_jet():
    rr={0:Q(1),1:Q(1,2),-1:Q(1,2),6:Q(-1,4),-6:Q(-1,4),
        8:Q(-1,4),-8:Q(-1,4),7:Q(-1,2),-7:Q(-1,2)}
    get=lambda k:rr.get(k,Q(0))
    co={}
    for k in range(-9,10):
        co[k,0]=(Q(int(abs(k)==7),2)+get(k)/10-Q(int(k==0),10),-(get(k-1)-get(k+1))/200)
        if k in rr:
            sg=-1 if k%2 else 1
            co[k,1]=(sg*rr[k]*Q(-3,1000),sg*rr[k]*Q(-4,1000))
            co[k,-1]=(sg*rr[k]*Q(-3,1000),sg*rr[k]*Q(4,1000))
    grad=[[sum(d[i]*a[j]for d,a in co.items())for j in (0,1)]for i in (0,1)]
    hess=[[tuple(-4*sum(d[i]*d[j]*a[z]for d,a in co.items())for z in (0,1))for j in (0,1)]for i in (0,1)]
    req(grad==[[0,0],[0,0]],"exact physical ordinary symbol critical origin")
    req(hess==[[(Q(-19606,125),0),(0,0)],[(0,0),(0,0)]],"exact physical Hessian at origin")
    return str(hess[0][0][0])
def run():
    rng=random.Random(310241)
    checks=0
    for r in range(2,7):
        for _ in range(1000):
            ns=[rng.randrange(1,151)for _ in range(r)];ls=[rng.randrange(-300,301)for _ in range(r)]
            K=sum(ns);e=exponent(ns,ls)
            # exact weighted variance identity (parenthesization explicit)
            want=sum((Q(ns[i]*ns[j],K)*(Q(ls[i],ns[i])-Q(ls[j],ns[j]))**2
                      for i in range(r) for j in range(i+1,r)),Q(0))
            req(e==want and e>=0,"theta center-relative exponent")
            req(e==exponent(ns,[l+n for l,n in zip(ls,ns)]),"deck shift invariance")
            a,b=rng.randrange(-7,8),rng.randrange(-7,8)
            req(math.prod((-1)**((n*a*b)%2) for n in ns)==(-1)**((K*a*b)%2),"line parity")
            checks+=1
    cois=[]
    for ns in ([3,3],[5,5],[5,7],[7,7],[9,9],[3,3,3],[5,5,5],[7,7,7],[5,7,9],[9,9,9]):
        M,aa=theta_matrix(ns)
        err=np.linalg.norm(M@M.T-np.eye(sum(ns)),ord=2)
        cois.append({"levels":ns,"error":float(err)})
        req(np.isfinite(err) and err<1,("coisometry finite",ns,err))
    for r in (2,3):
        seq=[x["error"]for x in cois if len(x["levels"])==r and len(set(x["levels"]))==1]
        req(all(b<a for a,b in zip(seq,seq[1:])) and seq[-1]<.003,"coisometry decay")
    jet=exact_ordinary_origin_jet()
    L=np.array([[3.,-4.],[-2.,3.]])
    sigma=np.linalg.svd(L,compute_uv=False)[0]
    alpha=(sigma+1/sigma)/2;beta=(sigma-1/sigma)/2
    gamma=beta/(np.sqrt(2)*alpha**2)
    bare=[leakage(n)for n in (41,81,161,321)]
    req(bare[-1]["before"]<1e-9 and abs(bare[-1]["after"]-gamma)<1e-4,("bare oscillator leakage",gamma,bare))
    # Nonliteral nonzero kick, a finite stress only; not used in exact literal limit.
    stress=leakage(81,1e-4)
    req(stress["before"]<1e-8 and stress["after"]>.03,"nonliteral kick stress")
    print(json.dumps({"exact_exponent_deck_parity_cases":checks,"literal_H_qq_over_pi_squared":jet,"theta_coisometry_numeric":cois,
                      "bare_gamma_prediction":float(gamma),"bare_leakage_numeric":bare,
                      "NONLITERAL_kick_stress":stress},sort_keys=True))
if __name__=="__main__":run()
