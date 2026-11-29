"""Dense diagnostic of all phases and cycle returns, not an analytic proof."""
from itertools import product
import numpy as np
from scipy.linalg import expm
def e(x):
    return np.exp(2j*np.pi*x)


def matrix_cat(N):
    j = np.arange(N)
    F = e(-j[:,None]*j/N)/np.sqrt(N)
    B = F.conj().T @ np.diag(e((j*j+N*j)/(2*N))) @ F
    return B @ np.diag(e(-(j*j+N*j)/N)) @ B


def weyl(N,a,b):
    j = np.arange(N)
    A = np.zeros((N,N),complex)
    A[j,(j+a)%N] = e(b*(j+a/2)/N)
    return A


MC=matrix_cat; W=weyl
S=np.array([[3,4],[2,3]],dtype=int)
tau=.037
coeff=[(0,1,.31+.04j),(1,2,.16+.27j),(-1,5,.22-.03j)]
coeff += [(-l,-k,c.conjugate()) for l,k,c in coeff]
def wedge(a,b):return int(a[0]*b[1]-a[1]*b[0])
def q(x):return int(x[0]*x[1])%2
cases=[(2,[[3,2],[1,3]]),(7,[[3,2],[1,3]]),
       (3,[[3,-2],[-1,3]]),(5,[[0,2],[1,0]]),(6,[[0,2],[1,0]]),
       (3,[[2,0],[0,2]]),(4,[[2,0],[0,2]]),(3,[[1,2],[1,1]])]

def main():
    err=0.
    for N,bb in cases:
        B=np.array(bb,dtype=int)
        D=wedge(B[:,0],B[:,1]);d=abs(D);L=d*N
        ad=np.array([[B[1,1],-B[0,1]],[-B[1,0],B[0,0]]],dtype=int)
        key=lambda x:tuple((ad@x)%d)
        reps={}; group={}
        p0=np.zeros((L,L),dtype=complex)
        for u in product(range(d),repeat=2):
            reps.setdefault(key(u),np.array(u,dtype=int))
            w=B@u
            group.setdefault(tuple(w%d),(u,w))
        if len(reps)!=d or len(group)!=d: raise RuntimeError('quotient')
        for u,w in group.values():
            label=N*w
            s0=q(label) if L%2 else q(u) if N%2 else 0
            p0+=(-1)**s0*W(L,*label)/d
        vals,J=np.linalg.eigh((p0+p0.conj().T)/2)
        J=J[:,vals>.5]
        if J.shape!=(L,N): raise RuntimeError('reference dimension')
        M=MC(L);M0=J.conj().T@M@J
        U_y={x:W(L,*xv)@J for x,xv in reps.items()}
        sig=lambda v:(-1)**((q(B@v)-q(v))%2) if L%2 else 1
        A=np.zeros((L,L),dtype=complex)
        modes=[]
        for l,k,c in coeff:
            v=np.array((l,k)); w=B@v; R=W(L,*w)
            A+=sig(v)*c*R
            modes.append((w,sig(v)*c,J.conj().T@R@J))
        t=np.sign(D)*N*tau
        U=expm(1j*t*A)@M
        Step={}; nxt={}
        for x,xv in reps.items():
            sx=S@xv; y=key(sx);yv=reps[y]
            aw=(ad@(sx-yv))//D
            if any(B@aw!=sx-yv):raise RuntimeError('integer step')
            Ay=sum(c*e(wedge(w,yv)/L)*R for w,c,R in modes)
            formula=e(-wedge(yv,sx)/(2*L))*expm(1j*t*Ay)@(J.conj().T@W(L,*(B@aw))@J)@M0
            real=U_y[y].conj().T@U@U_y[x]
            err=max(err,float(np.max(np.abs(formula-real))))
            Step[x]=formula;nxt[x]=y
        unseen=set(reps);ret=[];counts=[]
        while unseen:
            x0=next(iter(unseen));x=x0;mat=np.eye(N,dtype=complex);h=0
            while x in unseen:
                unseen.remove(x);mat=Step[x]@mat;h+=1;x=nxt[x]
            if x!=x0:raise RuntimeError('not cycle')
            ret.append((h,mat));counts.append(h)
        for k in range(1,10):
            expected=sum(h*np.trace(np.linalg.matrix_power(v,k//h)) for h,v in ret if k%h==0)
            err=max(err,abs(expected-np.trace(np.linalg.matrix_power(U,k))))
        print(f'N={N}, det={D}, cycles={sorted(counts)}')
    if err>5e-10:raise RuntimeError(('diagnostic failed',err))
    print(f'8 full cover cases, step and traces: max residual {err:.3g}')

if __name__ == "__main__":
    main()
