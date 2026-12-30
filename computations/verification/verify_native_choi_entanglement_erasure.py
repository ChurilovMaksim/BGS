#!/usr/bin/env python3
"""Independent finite Choi chord/fidelity/conditional-information and full-rank counterexamples."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
import numpy as np,itertools,math,json
def ck(v,s):
    if not v:raise ArithmeticError(s)
def weyl(n,u,v):
    j=np.arange(n);M=np.zeros((n,n),complex);M[j,(j+v)%n]=np.exp(2j*np.pi*u*(j+v/2)/n);return M
def H(p):
    p=np.asarray(p);p=p[p>0];return -float(np.sum(p*np.log(p)))
def h(p):return H([p,1-p])
def I(A):return H(A.sum(0))+H(A.sum(1))-H(A)
def cond(A):return H(A)-H(A.sum(0))
def U(r,n):
    a=r.normal(size=(n,n))+1j*r.normal(size=(n,n));return np.linalg.qr(a)[0]
def nu(X):
    n=len(X);u=np.arange(n)[:,None];v=np.arange(n)[None,:]
    return np.abs(np.fft.fft(X[u,(u+v)%n],axis=0))**2/n
def conv(x,y):return np.fft.ifft2(np.fft.fft2(x)*np.fft.fft2(y)).real
def soft(n,q=3):
    K=4;xy=np.indices((n,n)).reshape(2,-1).T;cur=xy.copy();w=[np.ones(len(cur))]
    for j in range(q):
        lab=(cur[:,0]>=n/2).astype(int)+2*(cur[:,1]>=n/2).astype(int);prob=np.full((K,n*n),.025);prob[lab,np.arange(n*n)]=.925
        w=[a*prob[i] for a in w for i in range(K)];cur=cur@np.array([[3,4],[2,3]])%n
    return np.array(w)
def main():
    cc=dict(true_joint=0,fft_difference=0,marginal=0,wrong_factorization=0,normalized_chord=0,rank_domination=0,mi=0,smooth_rank=0,continuity=0,date_cost=0,entropy_rank=0,flat_obstruction=0)
    err=dict(joint=0.,rank=0.,trace=0.);summary=[];rng=np.random.default_rng(55071)
    for n in (5,9,13,17,23):
        j=np.arange(n);g=sum(np.exp(-np.pi*(j+t*n)**2/n) for t in range(-5,6));g/=np.linalg.norm(g);ds=list(itertools.product(range(n),repeat=2));G=np.stack([weyl(n,u,v)@g for u,v in ds],axis=1)
        idx=np.array(ds);dif=(idx[:,None,:]-idx[None,:,:])%n;bins=(dif[:,:,0]*n+dif[:,:,1]).ravel();K=nu(np.outer(g,g));step=U(rng,n);left=U(rng,n);right=U(rng,n);pw=soft(n)
        def joint(X):return abs(G.conj().T@X@G)**2/n**2
        for rk in (1,2,min(4,n-1),n):
            v=left[:,:rk];w=right[:,:rk];weights=np.linspace(.5,1.2,rk);weights/=weights.sum();X=(v*np.sqrt(weights))@w.conj().T
            if rk==n:X=np.eye(n)/np.sqrt(n);weights=np.full(n,1/n)
            A=joint(X);pd=nu(X);ck(abs(A.sum()-1)<2e-12 and abs(pd.sum()-1)<2e-12,'physical pure Choi and full chord norm');cc['normalized_chord']+=1
            lhs=np.bincount(bins,weights=A.ravel(),minlength=n*n).reshape(n,n);rhs=conv(pd,K);e=np.max(abs(lhs-rhs));err['joint']=max(err['joint'],float(e));ck(e<3e-13,'true difference law via all Gabor pairs');cc['fft_difference']+=1;cc['true_joint']+=n**4
            px=(G.conj()*(X@X.conj().T@G)).sum(0).real/n;py=(G.conj()*(X.conj().T@X@G)).sum(0).real/n
            ck(np.max(abs(px-A.sum(1)))<1e-12 and np.max(abs(py-A.sum(0)))<1e-12,'both actual marginals');cc['marginal']+=2
            prod=np.outer(px,py);cc['wrong_factorization']+=int(np.max(abs(A-prod))>1e-8)
            P=v@v.conj().T if rk<n else np.eye(n);ref=(G.conj()*(P@G)).sum(0).real/(n*rk);B=pw@A;u=pw@ref
            conditional=np.divide(B,B.sum(0)[None,:],out=np.zeros_like(B),where=B.sum(0)[None,:]>1e-14)
            excess=float(np.max(conditional-rk*u[:,None]));err['rank']=max(err['rank'],excess);ck(excess<2e-12,'P_E/r dominates every conditional soft word law times rank');cc['rank_domination']+=int(conditional.size)
            ck(I(B)<=math.log(rk)+2e-10,'elementary relative entropy rank-information bound');cc['mi']+=1
            if rk==n:
                ck(abs(pd[0,0]-1)<2e-12 and abs(H(weights)-math.log(n))<1e-12,'full entanglement erases entire chord with ONE point: sharp missing purity guard');cc['flat_obstruction']+=1;continue
            tail=.0007;rest=(left[:,rk:]@right[:,rk:].conj().T)/np.sqrt(n-rk);Xt=np.sqrt(1-tail)*X+np.sqrt(tail)*rest
            At=joint(Xt);Bt=pw@At;tvd=.5*abs(Bt-B).sum();ck(tvd<=np.sqrt(tail)+2e-12,'smooth Schmidt truncation trace-distance');cc['smooth_rank']+=1
            ck(abs(cond(Bt)-cond(B))<=h(tvd)+tvd*math.log(len(pw))+3e-12,'alphabet-efficient classical conditional continuity');cc['continuity']+=1
            ws=np.r_[weights*(1-tail),np.full(n-rk,tail/(n-rk))];ss=H(ws)
            for ee in (.02,.2,.4):ck(ws[ws<np.exp(-ss/ee)].sum()<=ee+1e-12,'surprisal rank-tail');cc['entropy_rank']+=1
            dates=[];z=Xt.copy()
            for k0 in range(5):dates.append(pw@joint(z)/5);z=step@z@step.conj().T
            BJ=np.concatenate(dates,axis=1);ck(I(BJ)<=math.log(5)+math.log(rk)+2*h(np.sqrt(tail))+2*np.sqrt(tail)*math.log(len(pw))+1e-12,'date-conditioned true mutual information budget');cc['date_cost']+=1
            summary.append(dict(n=n,r=rk,information=I(B),smoothed_tv=tvd))
    ck(cc['wrong_factorization']>=12 and cc['flat_obstruction']==5,'actual negative controls')
    return dict(status='PASS',scope='Exact periodized Gabor Choi difference and finite information checks; full-rank flat counterexample and approximate truncations. Asymptotic soft-word lower bound is analytical, not inferred from controls.',counts=cc,max_errors=err,finite_smooth_ranks=summary)
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
