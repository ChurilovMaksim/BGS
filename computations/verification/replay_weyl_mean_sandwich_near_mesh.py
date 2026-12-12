#!/usr/bin/env python3
"""Independent exact Pell contour inequalities and literal finite native complex-contour block tests."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import numpy as np,math,itertools as it,random,json
from scipy.linalg import expm
def matmul(T,S):return(T[0]*S[0]+T[1]*S[2],T[0]*S[1]+T[1]*S[3],T[2]*S[0]+T[3]*S[2],T[2]*S[1]+T[3]*S[3])
def mp(T,j):
    if j<0:T=(T[3],-T[1],-T[2],T[0]);j=-j
    A=(1,0,0,1)
    while j:
        if j&1:A=matmul(A,T)
        T=matmul(T,T);j//=2
    return A
def mv(T,v):return(T[0]*v[0]+T[1]*v[1],T[2]*v[0]+T[3]*v[1])
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def mi(a,b):return(a[0]-b[0],a[1]-b[1])
def sc(a,t):return (a[0]*t,a[1]*t)
def mult(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[1]*b[0]+a[0]*b[1])
def pp(a,j):
    u=(1,0)
    while j:
        if j&1:u=mult(u,a)
        a=mult(a,a);j//=2
    return u
def sg(x):
    a,b=x
    if a==0:return (b>0)-(b<0)
    if b==0:return (a>0)-(a<0)
    if (a>0)==(b>0):return 1 if a>0 else -1
    d=a*a-2*b*b
    return ((d>0)-(d<0))*(1 if a>0 else -1)
def ab(a):return sc(a,sg(a))
U=lambda v:(2*v[0],v[1]); S=lambda v:(2*v[0],-v[1])
def exact():
    rand=random.Random(3010031);counts=[0,0,0];mx=0;worst=0
    for sgn in (1,-1):
        T=tuple(x*sgn for x in (3,2,4,3))
        for q in (1,2,3,7,17,51,113,207):
            uq=pp((3,-2),q);uq2=mult(uq,uq);fwd=mp(T,q);back=mp(T,-q)
            spans=[1,10**33,10**100,10**205]
            for i in range(120):
                M=spans[i%4];v=(rand.randint(-M,M),rand.randint(-M,M));k=(rand.randint(-M,M),rand.randint(-M,M))
                if i%7==0:v=(0,0)
                if i%11==0:k=(0,0)
                P=mi(mv(fwd,v),mv(back,k))
                a=sg(U(v))*(sgn**q);b=-sg(S(k))*(sgn**q)
                left=mult(uq,add(sc(U(P),a),sc(S(P),b)))
                high=add(ab(U(v)),ab(S(k)));low=add(ab(U(k)),ab(S(v)))
                assert sg(mi(left,mi(high,mult(uq2,low))))>=0
                # log(weight ratio) - analytic shift, >= full norm terminal decay with coefficient 1/2.
                assert sg(mi(sc(mi(mi(high,low),sc(left,2)),2),sc(add(high,low),-1)))<=0
                counts[sgn<0]+=1;mx=max(mx,len(str(max(map(abs,k+v)))))
                if a<0 or b<0:counts[2]+=1
    return dict(exact_positive_eigenvalue_sign_cases=counts[0],exact_negative_eigenvalue_sign_cases=counts[1],negative_contour_component_cases=counts[2],max_input_digits=mx,largest_q=207)
def W(v,N):
    x,y=v; j=np.arange(N);m=np.zeros((N,N),complex); m[j,(j+y)%N]=np.exp(1j*np.pi*((x*(2*j+y))%(2*N))/N);return m
def nativeM(N):
    X,Y=np.meshgrid(np.arange(N),np.arange(N),indexing='ij')
    return np.exp(2j*np.pi*((-pow(8,-1,N)*(3*X*X-2*X*Y+3*Y*Y))%N)/N)/np.sqrt(N)
def r(x):return (1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
def HN(X,N):
    # Independent literal canonical midpoint row formula; not the Weyl commutator formula being integrated.
    q=X[:,0,None]+np.arange(N)[None,:]/N;j=np.arange(N);A=np.zeros((len(X),N,N),complex)
    A[:,j,j]=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-.1
    for c in (-1,1):
        A[:,j,(j+c)%N]+=r(q+.5+c/(2*N))*((-3-4j*c)/1000)*np.exp(2j*np.pi*c*X[:,1,None])
    return A
def controls(N,q,v,ell):
    T=(3,2,4,3);R=np.array(T,dtype=int).reshape(2,2).T;lam=3+2*math.sqrt(2);M=nativeM(N);V=np.linalg.matrix_power(M,2*q);Vinv=V.conj().T
    # Unit eigenbasis allocation creates an actual nonzero K-term in the selected Fourier block.
    n=(1,0);a=(0,1);b=mi(v,a);c=add(mv(mp(T,2*q),a),n);d=mv(mp(T,2*q),b)
    k=add(add(mv(mp(T,2*q),v),mv(mp(T,q),sc(ell,N))),n);P=mi(mv(mp(T,q),v),mv(mp(T,-q),k))
    u=lambda x:x[0]+x[1]/math.sqrt(2);s=lambda x:x[0]-x[1]/math.sqrt(2)
    yoff=(1/(16*math.pi))*lam**(-q)*(np.sign(u(v))*np.array([1.,1/math.sqrt(2)])-np.sign(s(k))*np.array([1.,-1/math.sqrt(2)]))
    hs={(0,0):1,(1,0):.10,(-1,0):.10,(0,1):.15,(0,-1):.15,(1,-1):.2,(-1,1):.2}
    # All support is contained in the exact rectangle |k|<=9,|c|<=1, without fitting tiny coefficients.
    fs={add(P,sc(l,N)) for l in hs}
    fs=fs|{add(hh,mv(mp(T,j),n)) for hh in fs for j in range(-q,q) for n in it.product(range(-9,10),range(-1,2))}
    fs.discard((0,0))
    for L in (257,509,1009,2027,4051,8209):
        A=next((a0 for a0 in range(2,L) if all((e[0]+a0*e[1])%L for e in fs)),None)
        if A is not None:break
    else: raise Exception('no quadrature')
    ix=np.arange(L);Yreal=np.stack([ix/L,(ix*A%L)/L],axis=1)
    def val(t):
        Y=Yreal+1j*t;Y1=Y[:1]
        h=sum(co*np.exp(2j*np.pi*(Y@np.array(l))*N) for l,co in hs.items())
        et=np.exp(2j*np.pi*(Y@np.array(P)))
        V1=np.zeros((L,N,N),complex);multlog=0.;stretch=0.
        for j in range(-q,q):
            Rj=np.array(mp(T,j),dtype=int).reshape(2,2).T
            X=Y@Rj.T;X=X.real%1+1j*X.imag;H=HN(X,N);step=j+q
            V1+=np.linalg.matrix_power(M,step)@(1j*H)@np.linalg.matrix_power(M,2*q-step)
            Z=expm(.37j*H[0])@M;sv=np.linalg.svd(Z,compute_uv=False)
            multlog+=math.log(sv[0]/sv[-1]);stretch+=float(np.max(abs(Rj@t)))
        Vi1=-(Vinv@V1@Vinv)
        def pair(x,z):
            A=W(x,N);B=W(z,N)
            first=V1@A@Vinv+V@A@Vi1
            return np.trace(B.conj().T@V@A@Vinv)/N,np.trace(B.conj().T@first,axis1=1,axis2=2)/N
        c0,c1=pair(a,c);d0,d1=pair(b,d)
        ret=np.mean(h*et*(c0*d1+c1*d0))
        assert np.mean(abs(h))<=math.exp(2*math.pi*N*sum(abs(t)))+1e-10
        assert multlog<=3000*.37*stretch+1e-10
        return ret,float(np.mean(abs(h))),multlog,stretch
    p0=val(np.zeros(2));p1=val(yoff);err=float(abs(p0[0]-p1[0]))
    assert err<1e-10 and abs(p0[0])>1e-7,(N,q,p0,p1)
    return dict(N=N,q=q,input_base=v,output_base=k,test_harmonic=ell,lattice_quadrature=L,slope=A,forbidden_nonzero_modes=len(fs),native_first_Taylor_block_real=[float(p0[0].real),float(p0[0].imag)],native_first_Taylor_block_shifted=[float(p1[0].real),float(p1[0].imag)],contour_identity_error=err,real_mean_abs_h=p0[1],shifted_mean_abs_h=p1[1],true_complex_multiplier_log_norm_sum=p1[2],sum_imaginary_offsets=p1[3])
def alias():
    ct=0
    for T in ((3,2,4,3),(-3,-2,-4,-3),(2,1,1,1),(-2,-1,-1,-1),(6,-1,7,-1)):
        for j in range(1,63):
            Q=mp(T,j);B=(Q[0]-1,Q[1],Q[2],Q[3]-1);detB=B[0]*B[3]-B[1]*B[2]
            for v in it.product(range(-7,8),repeat=2):
                if v==(0,0):continue
                q=lambda v:v[0]*mv(T,v)[1]-v[1]*mv(T,v)[0]
                assert q(mv(B,v))==detB*q(v) and abs(q(mv(B,v)))>=abs(detB)
                ct+=1
    return ct
def main():
    cc=[controls(*x) for x in [(3,1,(0,1),(1,0)),(5,1,(2,-1),(0,1)),(9,2,(-1,1),(1,-1)),(15,1,(2,1),(-1,1))]]
    rep={'scope':'Exact Q(sqrt2) endpoint decay signs and exact counting aliases, plus genuine native odd-matrix complex midpoint contour first-Taylor identity via no-alias quadrature. No finite empirical Sine-law inference.','exact':exact(),'aliases_exact':alias(),'native':cc}
    print(json.dumps(rep,sort_keys=True,indent=2)+'\n',end="")
if __name__=='__main__':main()
