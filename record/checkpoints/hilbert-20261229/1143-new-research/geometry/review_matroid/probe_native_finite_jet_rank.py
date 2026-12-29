"""Private exploratory finite test, not yet a theorem; imports public exact input verification."""
import sys,importlib.util
f='/workspace/scratch/dc3084d96c94/BGS/computations/verification/replay_native_41_late_clock_gaussian_plateau.py'
sp=importlib.util.spec_from_file_location('z',f);z=importlib.util.module_from_spec(sp);sp.loader.exec_module(z)
def rank(rows):
    cols=len(rows[0]);W=[row[:] for row in rows];piv=[];s=0
    for j in range(cols):
        i=next((i for i in range(s,len(W)) if W[i][j]%41),None)
        if i is None:continue
        W[i],W[s]=W[s],W[i];u=pow(W[s][j]%41,-1,41)
        W[s]=[t*u%41 for t in W[s]]
        for k in range(s+1,len(W)):
            v=W[k][j]%41
            if v:W[k]=[(t-v*g)%41 for t,g in zip(W[k],W[s])]
        s+=1;piv.append(j)
    return piv
def tags(xs):return [z for x in xs for z in [x%41,x//41]]
def run():
    z.PREC=38;prec=38;D,U,E,V,R=z.local_data()
    roots=[];drifts=[]
    for d,lam in enumerate(R[:21]):
        if d<20:s,delta,X=z.pair_factor(lam,D,E,R)
        else:
            s=0;g0,_=z.g0_g1(lam,R);x=[lam]+[0]*(prec-1)
            for k in range(1,prec):
                c,_,_=z.chi_jet(x,D,U,E,V,k+1,False);x[k]=-c[k]*pow(g0,-1,41)%41
            X=[x]
        for x in X:
            P,A,B=z.chi_jet(x,D,U,E,V,prec);lm=next(i for i,e in enumerate(A) if e);assert lm==s and not any(P)
            out=[]
            for j in range(prec-s):
                a=z.qsub(0,B[j+s])
                for i in range(1,j+1):a=z.qsub(a,z.qmul(out[j-i],A[s+i]))
                out.append(z.qmul(a,z.qinv(A[s])))
            roots.append(x[:prec-s]);drifts.append(out)
    for k in range(5,32):
        W=[tags([z.qsub(x,y) for x,y in zip(row[:k],roots[-1][:k])]) for row in roots[:-1]]
        piv=rank(W);print('root',k,len(piv),piv)
    for k in range(16,25):
        W=[tags(row[:k]) for row in drifts]
        piv=rank(W);print('delta',k,len(piv),piv)
if __name__=='__main__':run()
