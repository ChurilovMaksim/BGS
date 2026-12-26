"""Exact no-argument certificate of native cyclic energy contact.
No external files are read; all polynomial calculations are in F_1009.
"""
import itertools,math,hashlib,json
import numpy as np
from functools import reduce
from collections import defaultdict
def require(cond, message):
    if not cond:
        raise ArithmeticError(message)
p=1009
ii=469
require(ii*ii%p==p-1, 'ii*ii%p==p-1')
inv=lambda x: pow(int(x)%p,-1,p)
rat=lambda a,b=1:a*inv(b)%p
z=(-3+4*ii)*inv(5)%p
d=z*z%p
def trim(u):
    a=np.asarray(u,dtype=np.int64)%p
    z=np.flatnonzero(a)
    return a[:z[-1]+1] if len(z) else np.zeros(1,dtype=np.int64)
def add(a,b):
    c=np.zeros(max(len(a),len(b)),dtype=np.int64)
    c[:len(a)]+=a
    c[:len(b)]+=b
    return trim(c)
def scale(a,c):return trim(a*(c%p))
def mul(a,b):return trim(np.convolve(a,b))
def sh(a,u):return np.r_[np.zeros(u,dtype=np.int64),a]
def quo_rem(a,b):
    a=trim(a); b=trim(b)
    require(any(b), 'any(b)')
    if len(a)<len(b):return np.array([0]),a
    q=np.zeros(len(a)-len(b)+1,dtype=np.int64)
    r=a.copy(); ib=inv(b[-1]); n=len(b)
    for j in range(len(q)-1,-1,-1):
        q[j]=r[j+n-1]*ib%p
        r[j:j+n]=(r[j:j+n]-q[j]*b)%p
    return trim(q),trim(r)
def div(a,b):
    q,r=quo_rem(a,b)
    require(not any(r), 'not any(r)')
    return q
def gcd(a,b):
    while any(b):a,b=b,quo_rem(a,b)[1]
    return scale(a,inv(a[-1]))
def xgcd(a,b):
    u,v=np.array([1]),np.array([0])
    while any(b):
        q,r=quo_rem(a,b);a,b=b,r
        u,v=v,add(u,scale(mul(q,v),-1))
    return scale(a,inv(a[-1])),scale(u,inv(a[-1]))
def lin(a,b):
    c=defaultdict(int)
    for q,v in a.items():c[q]+=v
    for q,v in b.items():c[q]+=v
    return {q:v%p for q,v in c.items() if v%p}
def times(a,b):
    c=defaultdict(int)
    for (u,v),s in a.items():
        for (r,w),t in b.items():c[(u+r,v+w)]+=s*t
    return {q:v%p for q,v in c.items() if v%p}
def scl(a,c):return {q:v*c%p for q,v in a.items() if v*c%p}
one={(0,0):1}
c7={(7,0):inv(2),(-7,0):inv(2)}
c1={(1,0):inv(2),(-1,0):inv(2)}
s1={(1,0):inv(2*ii),(-1,0):-inv(2*ii)%p}
r=times(lin(one,scl(c7,-1)),lin(one,c1))
A=lin(lin(c7,scl(r,inv(10))),lin(scl(times(r,s1),inv(100)),scl(one,-inv(10))))
B=scl(times(lin(one,c7),lin(one,scl(c1,-1))),inv(100))
a=lin(A,times(B,{(0,1):inv(2*z),(0,-1):z*inv(2)%p}))
b_symbol={(3*u+2*v,4*u+3*v):t for (u,v),t in a.items()}
J=defaultdict(int)
for (u,v),s in a.items():
    for (r,w),t in b_symbol.items():J[(u+r,v+w)]+=s*t*(u*w-v*r)
J={q:v%p for q,v in J.items() if v%p}
def polyx(g):
    n=max(u+9 for u,v in g); out=np.zeros(n+1,dtype=np.int64)
    for (u,v),t in g.items():
        require(v==0 and u+9>=0, 'v==0 and u+9>=0')
        out[u+9]=t
    return trim(out)


# construct quotient and all requested Laurent numerator reductions
def fibre(E,Ep):
    C=polyx(lin(A,scl(one,-E)))
    D=polyx(scl(B,inv(2*z)))
    def reduce_y(g):
        U=max(0,-min(u for u,v in g)); V=max(abs(v) for u,v in g)
        R={0:np.array([1])}; S={0:np.array([0])}
        dp=[np.array([1])]
        for k in range(1,V+1):
            dp.append(mul(dp[-1],D))
            Rp,Sp=R[k-1],S[k-1]
            R[k]=scale(mul(D,Sp),-d)
            S[k]=add(mul(D,Rp),scale(mul(C,Sp),-1))
            Rp,Sp=R[1-k],S[1-k]
            R[-k]=add(mul(D,Sp),scale(mul(C,Rp),-inv(d)))
            S[-k]=scale(mul(D,Rp),-inv(d))
        G0=np.array([0]);G1=np.array([0])
        for (u,v),t in g.items():
            w=V-abs(v)
            G0=add(G0,scale(sh(mul(dp[w],R[v]),u+U),t))
            G1=add(G1,scale(sh(mul(dp[w],S[v]),u+U),t))
        return G0,G1,sh(dp[V],U)
    G0,G1,den=reduce_y(lin(b_symbol,scl(one,-Ep)))
    raw=add(add(mul(D,mul(G0,G0)),scale(mul(C,mul(G0,G1)),-1)),scale(mul(D,mul(G1,G1)),d))
    R=raw; xD=sh(D,1)
    while True:
        h=gcd(R,xD)
        if len(h)==1:break
        R=div(R,h)
    R=scale(R,inv(R[-1]));n=len(R)-1
    if n!=1296 or len(gcd(R,np.arange(1,n+1,dtype=np.int64)*R[1:]%p))!=1 or len(gcd(R,G1))!=1 or len(gcd(R,xD))!=1 or len(raw)-len(R)!=71:
        raise ValueError('bad spec')
    def reduce(g):
        J0,J1,denJ=reduce_y(g)
        g,v=xgcd(mul(denJ,G1),R)
        require(len(g)==1,'len(g)==1')
        return quo_rem(mul(v,add(mul(J0,G1),scale(mul(J1,G0),-1))),R)[1]
    return R,reduce

class Mod:
    def __init__(self,R):
        self.R=R;self.n=len(R)-1
        rev=R[::-1]; self.rinv=np.zeros(self.n+2,dtype=np.int64);self.rinv[0]=1
        for k in range(1,self.n+2):
            self.rinv[k]=-int(np.dot(rev[1:k+1],self.rinv[:min(k,self.n)][::-1]))%p if k<=self.n else -int(np.dot(rev[1:],self.rinv[1:k][::-1]))%p
    def red(self,t):
        e=len(t)-1
        if e<self.n:return t
        if e>2*self.n:return quo_rem(t,self.R)[1]
        q=trim((np.convolve(t[::-1],self.rinv)[:e-self.n+1]%p)[::-1])
        return trim(add(t,scale(mul(q,self.R),-1))[:self.n])
    def power(self,a,k):
        r=np.array([1],dtype=np.int64)
        while k>0:
            if k&1:r=self.red(mul(r,a))
            k>>=1
            if k:a=self.red(mul(a,a))
        return r
    def frob(self,a,k):
        for _ in range(k):a=self.power(a,p)
        return a
    def mul(self,a,b):return self.red(mul(a,b))

def ddf(R):
    F=R;xx=np.array([0,1],dtype=np.int64);u=xx;D=[];k=1
    while len(F)-1>=2*k:
        m=Mod(F);u=m.power(u,p)
        g=gcd(F,add(u,scale(xx,-1)))
        if len(g)>1:
            D.append((k,g)); F=div(F,g);u=quo_rem(u,F)[1]
            require((len(g)-1)%k==0,'distinct-degree group size')
        k+=1
    if len(F)>1:D.append((len(F)-1,F))
    test=np.array([1],dtype=np.int64)
    for _,G in D:test=mul(test,G)
    require(np.array_equal(test,R),'complete distinct-degree factorization')
    return D
# additional exact tests
def bracket(g,h):
    out=defaultdict(int)
    for (u,v),s in g.items():
        for (r,w),t in h.items():out[(u+r,v+w)]+=s*t*(u*w-v*r)
    return {k:v%p for k,v in out.items() if v%p}
J_E_num=bracket(J,b_symbol)
J_Ep_num=bracket(a,J)

def values(R,reduce):
    H=reduce(J)
    g,gain=xgcd(H,R);require(len(g)==1,'J nonzero on fibre')
    m=Mod(R)
    return H,m.mul(reduce(J_E_num),gain),m.mul(reduce(J_Ep_num),gain)

def adjdet4(A,m):
    ans=np.array([0],dtype=np.int64)
    for pi in itertools.permutations(range(4)):
        prod=np.array([1],dtype=np.int64)
        for i in range(4):prod=m.mul(prod,A[i][pi[i]])
        sgn=(-1)**sum(pi[i]>pi[j] for i in range(4) for j in range(i+1,4))
        ans=add(ans,scale(prod,sgn))
    return ans

def ranktest(g,d,G,Hs):
    if d//g<4:return False
    m=Mod(G); v=[np.array([1],dtype=np.int64)]+[m.red(h) if len(h)<2*len(G) else quo_rem(h,G)[1] for h in Hs]
    rows=[v]
    for k in range(3):rows.append([m.frob(x,g) for x in rows[-1]])
    det=adjdet4(rows,m)
    return len(gcd(G,det))==1
def tensor_det(Gs,Vs,maxdim=2000):
    # Matrix of multiplication by contact expression in tensor quotient.
    deg=[len(g)-1 for g in Gs];n=math.prod(deg)
    if n>maxdim:return None
    mats=[]
    for G,vs in zip(Gs,Vs):
        m=Mod(G);ms=[]
        for v in vs:
            mm=np.empty((m.n,m.n),np.int64)
            for k in range(m.n):
                t=m.red(sh(v,k));mm[:,k]=0;mm[:len(t),k]=t
            ms.append(mm)
        mats.append(ms)
    Id=[np.eye(d,dtype=np.int64) for d in deg]
    (w,wx,wy),(u,uy,uz),(v,vz,vx)=mats
    kron=lambda a,b,c:np.kron(np.kron(a,b),c)%p
    # u w_y - v w_x + w(v_x-u_y) + v u_z-u v_z
    mat=(kron(wy,u,Id[2])-kron(wx,Id[1],v)+kron(w,Id[1],vx)-kron(w,uy,Id[2])+kron(Id[0],uz,v)-kron(Id[0],u,vz))%p
    for k in range(n):
        nz=np.flatnonzero(mat[k:,k])
        if not len(nz):return False
        piv=k+int(nz[0])
        if piv!=k:mat[[k,piv]]=mat[[piv,k]]
        if k+1<n:
            f=mat[k+1:,k]*inv(mat[k,k])%p
            mat[k+1:,k+1:]=(mat[k+1:,k+1:]-f[:,None]*mat[k,k+1:][None,:])%p
    return True

def sha(x):
    return hashlib.sha256(np.asarray(x,dtype='<u2').tobytes()).hexdigest()

def main():
    es=[7,11,13]
    expected=[[(1,1),(2,2),(25,25),(215,215),(1053,1053)],
              [(1,2),(2,4),(14,14),(29,29),(45,45),(119,119),(440,440),(643,643)],
              [(1,1),(2,2),(6,6),(7,7),(37,37),(48,48),(1195,1195)]]
    Ds=[]; Hs=[]; hashes=[]
    for i,(E,Ep) in enumerate(zip(es,es[1:]+es[:1])):
        R,r=fibre(E,Ep)
        H=values(R,r); D=ddf(R)
        obs=[(k,len(G)-1) for k,G in D]
        require(obs==expected[i],'expected distinct-degree factor degrees')
        Hs.append(H); Ds.append(D)
        hashes.append(dict(R=sha(R),H=sha(H[0]),H1=sha(H[1]),H2=sha(H[2]),
                           factors=[sha(G) for k,G in D]))
        print('fibre',E,Ep,'degrees',obs,flush=True)
    rankcache={}; direct=[]; total=0
    for factors in itertools.product(*Ds):
        total+=1
        deg=[d for d,G in factors]
        gs=[math.gcd(deg[i],math.lcm(*(deg[j] for j in range(3) if j!=i))) for i in range(3)]
        order=sorted(range(3),key=lambda i:deg[i]//gs[i],reverse=True)
        i=order[0]
        if deg[i]//gs[i]>=4:
            g=gs[i];d,G=factors[i];key=(i,d,g)
            if key not in rankcache:
                rankcache[key]=ranktest(g,d,G,Hs[i])
                require(rankcache[key],'relative Moore determinant coprime')
            continue
        Gs=[f[1] for f in factors]
        Vs=[[quo_rem(np.asarray(h,dtype=np.int64),G)[1] for h in hs] for G,hs in zip(Gs,Hs)]
        require(tensor_det(Gs,Vs,maxdim=196) is True,'finite tensor contact multiplication invertible')
        direct.append(deg)
    require(total==280 and len(direct)==13,'complete triple group coverage')
    out=dict(prime=p,i=ii,energies=es,factor_degrees=expected,hashes=hashes,
             moore_tests=sorted(rankcache),direct=direct,total=total)
    observed=json.dumps(out,sort_keys=True,separators=(',',':'))
    expected_receipt='{"direct":[[1,1,1],[1,1,2],[1,2,1],[1,2,2],[1,2,6],[1,14,7],[2,1,1],[2,1,2],[2,1,6],[2,2,1],[2,2,2],[2,2,6],[2,14,7]],"energies":[7,11,13],"factor_degrees":[[[1,1],[2,2],[25,25],[215,215],[1053,1053]],[[1,2],[2,4],[14,14],[29,29],[45,45],[119,119],[440,440],[643,643]],[[1,1],[2,2],[6,6],[7,7],[37,37],[48,48],[1195,1195]]],"hashes":[{"H":"c7811caab3685fdd780cc61bde61aa749b8db7ac459cb77eb5d59a1b967793a2","H1":"b096e9ac788e0d16aa33a74d1a8b44309afd3173c362139f12952b1fd8508393","H2":"99c30b9600f30d0d872b5acbeb264a5b555e5e87020c7e655d7508f50b078ac9","R":"ef967a2b4516e7708d31a275a821e1a92beb5f80de0464a4c9b49e7d661dbd8f","factors":["8deeeb05e2b09edfd82062caad4a57a85d2a4291e67e84ed3f9c2bf47c8ad0a1","e66abdf65a6e9866ac1079015dda1194e25d12654eea6703dba476859ceeb693","628a791d4bec6c043c4ba21c9fc7738706ab8726978d2921af965622fe805d3b","ee0af3a5af3b0cd5a5a5a2ef11e156bfbeafe1abf4629e13f870366fa328f4ca","1a35558b0184032d36bbd43a8d4470f7290b2c70ef55972559b81f34173e62fe"]},{"H":"20c605f6617591d922c9cebc14ab9a2d7c9cc34ba81565220be9203c4d7f2e77","H1":"d28c69f8d293fa410680a98677281b872f825f8bfadb22532bab94a43ba0bf83","H2":"56b8f5be6da7c6c61c1f41662c7948ec7af1262ddb2bcc10e1ee8a06293e431c","R":"48456a7a381c4a8274f37fb355df4d3fdd1b82a009c81b3d410b6ffa827a7cca","factors":["559d535ee1c0cded84304100d3870f92d6d55ad483d90b1a325972bddef3d4ca","897e2a3240cd61e26ef224e8d9ec29de86043a1c95991f2171f0f9825e2fb1f0","b206cb0d6971a659ee1bf91e26d5ce3120b2b25a0ffa26ba56f1a13b85c9920e","35ec582c26c5bf370a9bb8c9f840268e26d5aa7d761e2810fe77f51f4a03907c","c87517bafdc54cc2eb136eebaf575641a7806fd3e97644675be45373a241fa83","e81b19cb27c33af627ec287ae1d4fcb53039bd7f627d3cfd83d4fe7fab2ee17e","0dcc90e51c471b2d323909885ee2cce9df73bbb9cd888521a3d2ac6be8a7a6a2","ef098c5d8d81254ebcaa60e6460a1bbb4465cd23f2d0297f6627e7500c703cdc"]},{"H":"fcee61d81f11b28f8d16ed6ef655940d3b2bfea349d93c3d5b6ea241a2afdbdd","H1":"36f8703a29a7f11f535b94566d60343b493026b8bc1ea2e7522e45dffded287f","H2":"ca88dcefe996363d2f327a7e38982320dd7d82a1d7e728c41c8110ee2e600460","R":"3b09215ec4ebbe718e675cf878e6d784b549f6bd39eedbfb0c97fb2d03893e79","factors":["f88e7f45eb86921cecef1bca6d630380feba461a96dfd868aca0f5da7ed26f3c","f9a05e915807f11e8d87b36a9aad38edc9b107e48d3a429ad66b02b0e9e4c56c","6b9b24d13e65ac7ee991fc99f247912f723253b6713bc22cb450a1134e862954","dd411040ae3f46a78f3264e98c71f26048a08fa40890090cdef31e0ef81042d0","cd90522688cbe92884fa58de490b5eafe34227abc0e9a52be6ec155710e440be","b5084d34c14c05e9054d5efa2ea2a6d6f07060b1ce1e91921f1f1e992b78dd09","b8ec78ba6e6743d64fdb83173acc5e19a3f72c331dc886c943869220d5201954"]}],"i":469,"moore_tests":[[0,25,1],[0,25,5],[0,215,1],[0,215,5],[0,1053,1],[0,1053,3],[0,1053,9],[1,14,1],[1,14,2],[1,29,1],[1,45,1],[1,45,3],[1,45,5],[1,119,1],[1,119,7],[1,440,1],[1,440,2],[1,440,5],[1,440,8],[1,440,10],[1,440,40],[1,643,1],[2,6,1],[2,7,1],[2,37,1],[2,48,1],[2,48,2],[2,48,3],[2,1195,1],[2,1195,5]],"prime":1009,"total":280}'
    require(observed==expected_receipt,'complete exact replay receipt (hashes, Moore and direct groups)')
    print(observed)
    print('PASS all 280 contact groups, 13 direct residual groups')

if __name__=='__main__':
    main()
