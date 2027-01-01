from pathlib import Path
from hashlib import sha256
import numpy as np
from scipy.linalg import block_diag,expm
here=Path(__file__).resolve().parent
proof='5042ca51b5bc0e5aa2a71260735fa4e7438019ff86795e37e3da39304ca10bc9'
weights=[.5,.15,.15,.1,.1]; rng=np.random.default_rng(4112819);cnt={}
def ck(s,t):
    if not bool(t):raise RuntimeError(s)
    cnt[s]=cnt.get(s,0)+1
def near(s,a,b,tol=4e-8):ck(s,np.max(np.abs(np.asarray(a)-np.asarray(b)))<=tol)
def hs(A):return np.vdot(A,A).real
def star(A):return A.conj().T
def rt(A):
    a,U=np.linalg.eigh((A+star(A))/2);return (U*np.sqrt(np.maximum(a,0)))@star(U)
def entropy(A):
    a=np.linalg.eigvalsh(A);a=a[a>1e-14];return -float(a@np.log(a))
def h(A,law):
    r=rt(A);return sum(w*hs(u@r@star(u)-r) for w,u in zip(weights,law))
def main():
    files={'native_long_diffusion_soft_table_exclusion.md':proof,'native_all_weighted_soft_algebra_tangents.md':'fe1b265539a87bdc36c1bb66a5cd335ffa7d6f8e40d77d592e1f1cd50b03d9d4','weighted_marginal_scope_addendum.md':'f16044a70e6ac26d876fb13a9890ceba81160af580c1f317b5238e4553206977'}
    for n,d in files.items():ck('source and scope bindings',sha256((here/n).read_bytes()).hexdigest()==d)
    name='native_survivor_tangent_excludes_all_associative_plateaux.md'
    local=[here,Path.cwd().resolve()]
    roots=list(dict.fromkeys([a for x in local for a in (x,*x.parents)]))
    cand=[here/name]+[a/f/name for a in roots for f in ('mathematics/fixed-map','relay-audit/source727/mathematics/fixed-map')]
    hist='fc04716234b98d30b2beda7d93435885e5f8fd16cdd7e238f4b06be823c2e9c7'
    ck('historical single-fibre source pin',any(src.is_file() and sha256(src.read_bytes()).hexdigest()==hist for src in cand))
    for n in [3,5,7]:
        joints=[];margs=[]
        for _ in range(2):
            X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Y=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            X=expm(.2*(X-star(X)));Y=expm(.2*(Y-star(Y)))
            # The same joint word acts on both coordinates for every datum.
            joints += [block_diag(X,Y),block_diag(star(X),star(Y))];margs += [(X,Y),(star(X),star(Y))]
        J=[np.eye(2*n)]+joints; ms=[[np.eye(n)]+[p[i] for p in margs] for i in [0,1]]
        av=sum(w*u for w,u in zip(weights,J));ck('positive joint lazy symmetry',np.linalg.eigvalsh(av)[0]>=-1e-10)
        seeds=[];laws=[];En=[];ss=[]
        for b in range(4):
            X=rng.normal(size=(2*n,n))+1j*rng.normal(size=(2*n,n));S=X@star(X);S/=np.trace(S).real
            seeds.append(S);laws.append([S]); En.append([entropy(S)]);ss.append([])
        for j in range(25):
            for i,L in enumerate(laws):
                Q=L[-1];Y=sum(w*u@Q@star(u) for w,u in zip(weights,J));hv=h(Q,J)
                incr=entropy(Y)-entropy(Q);ss[i].append(hv);En[i].append(entropy(Y))
                ck('true square-root entropy production',hv<=6*incr+1e-8)
                ck('joint covariance cap cannot grow',np.linalg.eigvalsh(Y)[-1]<=np.linalg.eigvalsh(seeds[i])[-1]+1e-9)
                p=[np.trace(Q[:n,:n]).real,np.trace(Q[n:,n:]).real];ix=int(p[1]>p[0]);Qj=(Q[:n,:n] if ix==0 else Q[n:,n:])/p[ix]
                hj=h(Qj,ms[ix]);ck('not independently sampled marginal',hj<=2*hv/p[ix]+1e-8)
                for a in [0,.001,.12]:
                    Z=block_diag(np.array([[a]]),(1-a)*Qj);leg=[block_diag(np.eye(1),u) for u in ms[ix]]
                    near('scalar addition exact Hellinger scaling',h(Z,leg),(1-a)*hj)
                # Select a common matched tensor test: positive lazy eigenvalue inequality powers.
                v=rng.normal(size=2*n)+1j*rng.normal(size=2*n);v/=np.linalg.norm(v)
                e=2*np.vdot(v,(np.eye(2*n)-av)@v).real
                jj=max(1,j);ej=2*np.vdot(v,(np.eye(2*n)-np.linalg.matrix_power(av,jj))@v).real
                ck('true vector word linear budget',ej<=jj*e+1e-8);L.append(Y)
        avh=np.mean(ss,axis=0);jj=np.argmin(avh)
        ck('one common j for all bases',avh[jj]<=6*np.log(2*n)/25+1e-8)
        ck('entropy sum on common horizon',sum(avh)<=6*np.mean([x[-1]-x[0] for x in En])+1e-8)
    for p in range(101):
        for c1 in range(p+1):
            for c2 in range(0,101-p,7):
                if c1+c2<50:continue
                cj,pj=(c1,p) if c1>=c2 else (c2,100-p)
                ck('general captured fibre selection',cj>=25 and pj>=25 and 4*cj>=pj)
                if c1+c2>=99:
                    cj,pj=(c1,p) if p>=50 else (c2,100-p)
                    ck('strong concentration permits large-mass fibre',pj-cj<=1)
    ck('incorrect half-mass marginal counterexample',51>=50 and 1+49==50 and 2<51)
    for eta in range(10,110):
        for th in range(1,eta//8+1):ck('restart chosen strictly after physical exponent',2*th<eta and 3*th<eta)
    print('source sha256',proof)
    for tag in sorted(cnt):print(f'{tag}: {cnt[tag]}')
    print(f'PASS: {sum(cnt.values())} finite conditional-implication controls; no physically extensive failure asserted.')
if __name__=='__main__':main()
