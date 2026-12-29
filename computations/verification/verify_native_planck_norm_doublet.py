#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import numpy as np
import json

def q(t,J):
    h=np.arange(1,J+1)[:,None]
    return np.vstack([np.ones((1,len(t))),-np.sin(h*t),np.cos(h*t)])

def stable_vdiff(t,d,J):
    h=np.arange(1,J+1)[:,None]
    mid=h*(t+d/2)
    s=2*np.sin(h*d/2)/h
    return np.vstack([d,-np.sin(mid)*s,np.cos(mid)*s]).mean(axis=1)

def trial(n,kind,seed):
    rng=np.random.default_rng(seed)
    J=max(2,int(np.log(n)/2))
    t=2*np.pi*np.arange(n)/n
    if kind==1:
        t+=rng.uniform(-.35,.35,n)*2*np.pi/n
    elif kind==2:
        t[1::2]=t[::2][:len(t[1::2])]
    elif kind==3:
        t+=.3/np.log(n)*np.sin(2*t)
    elif kind==4:
        # batched repeated labels in small clusters, exact prefix small
        t=np.repeat(t[::5],5)[:n]
    t=np.sort(t%(2*np.pi))
    pairs=np.arange(n-1).reshape(-1,2)
    gaps=(t[pairs[:,1]]-t[pairs[:,0]])*n/(2*np.pi)
    good=gaps<=4+1e-12
    assert good.sum()>=n/4-1
    reserve=rng.random(len(pairs))<.5
    R=pairs[reserve].ravel()
    edits=pairs[~reserve&good]
    assert len(edits)>=n/12
    m=t[edits].mean(axis=1)
    s=(t[edits[:,1]]-t[edits[:,0]])/2
    h=np.arange(1,J+1)[:,None]
    # Original minus collapsed, exact symmetric formula with stable sin².
    z=(-4*np.exp(1j*h*m)*np.sin(h*s/2)**2).sum(axis=1)/len(R)
    y=np.r_[0,z.real/h.ravel(),z.imag/h.ravel()]
    Q=q(t[R],J)
    B=Q@Q.T/len(R)
    eig=np.linalg.eigvalsh(B)
    assert eig.min()>0.15
    inv=np.linalg.inv(B)
    c=np.zeros(2*J+1)
    for it in range(20):
        d=c@Q
        res=y-stable_vdiff(t[R],d,J)
        if np.linalg.norm(res)<1e-18:
            break
        c+=inv@res
    d=c@Q
    residual=np.linalg.norm(y-stable_vdiff(t[R],d,J))
    assert residual<1e-15
    assert np.linalg.norm(c)<=6*np.linalg.norm(y)+1e-17
    fitted=t.copy()
    fitted[edits[:,0]]=m
    fitted[edits[:,1]]=m
    fitted[R]+=d
    assert np.max(np.abs(fitted-t))<=4*np.pi/n+1e-12
    assert abs(sum(d))<1e-12
    moments0=np.exp(1j*h*t).sum(axis=1)
    moments1=np.exp(1j*h*fitted).sum(axis=1)
    error=np.max(np.abs(moments1-moments0))
    assert error<1e-9
    return [len(edits),float(eig.min()),float(residual),float(error),float(np.max(np.abs(d))*n*n/(J*J))]
def main():
    rows=[]
    for n in (257,513,1025,4097):
        for kind in range(5):
            for seed in range(3):
                rows.append(trial(n,kind,seed+100*kind+n))
    a=np.asarray(rows)
    print(json.dumps({'status':'PASS','finite_fixtures':len(rows),'min_edited_pairs':int(a[:,0].min()),'min_gram_eigenvalue':a[:,1].min(),'max_vdiff_residual':a[:,2].max(),'max_trace_error':a[:,3].max(),'max_scaled_shift':a[:,4].max()},sort_keys=True))
if __name__=='__main__':
    main()
