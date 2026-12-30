#!/usr/bin/env python3
import argparse, itertools, json, random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import G, I, z, cot, p, require


def mul(a,b):
    out={}
    for i,x in a.items():
        for j,y in b.items(): out[i+j]=out.get(i+j,G())+x*y
    return out

def exact_cubic(rng):
    ncases=0
    for _ in range(500):
        h=rng.randrange(1,14)
        q={m:G(Q(rng.randrange(-7,8),17),Q(rng.randrange(-7,8),17)) for m in range(1,h+1)}
        x={0:G(Q(1)),**q,**{-m:v.conj() for m,v in q.items()}}
        cube=mul(mul(x,x),x)[0]
        d=G()
        for m,v in q.items():
            d+=v*v.conj()+G((v.conj()*sum((q.get(k,G())*q.get(m-k,G()) for k in range(1,m)),G())).r)
        require(cube==1+6*d,'exact analytic cubic collapse')
        ncases+=1
    return ncases

def fejer(rng):
    counts=0
    for _ in range(100):
        n=rng.randrange(2,7); xs=[z(Q(rng.randrange(-5,6),7)) for j in range(n)]; M=2*n
        # All positive Fourier difference moments, including shifts beyond N.
        t={m:(p(xs,m)*p(xs,-m)).r/n**2 for m in range(-M,5*n+M+1)}
        central=sum((1-Q(abs(k),M))*t[k] for k in range(-M+1,M))
        for l in range(0,5*n+1):
            got=sum((1-Q(abs(k),M))*t[l+k] for k in range(-M+1,M))
            require(0<=got<=central,'shifted Fejer positive block')
            if l+n<5*n+M:
                require(sum(t[k] for k in range(l,l+n))<=2*central,'late block central domination')
            counts+=1
    return counts

def mark(rng):
    cnt=0
    for _ in range(220):
        xs=[z(Q(rng.randrange(-9,10),11)) for j in range(rng.randrange(2,10))]
        w=G(Q(rng.randrange(1,5),11),Q(rng.randrange(1,7),11))
        norm=(w*w.conj()).r; C=(1+norm)/(1-norm)
        r=[cot(w,x) for x in xs]; aa=[x.r for x in r]; bb=[-x.i for x in r]
        A=sum(aa);B=sum(bb); H=sum(r,G());Q2=sum(b*b for b in bb);Q3=sum(b**3 for b in bb)
        By=sum(2*C*b-2*b*b for b in bb); Q2y=4*C*Q2-4*Q3; Q2t=-4*sum(a*b*b for a,b in zip(aa,bb))
        require(Q2==C*B-By/2,'height square sum')
        require(Q3==C*Q2-Q2y/4,'height cube sum')
        cross=sum((x*(x.conj()**2+1)-x.conj()*(x*x+1) for x in r),G())
        actual=H.conj()*(H*H+len(xs)**2)-H*(H.conj()**2+len(xs)**2)+cross
        expected=2*I*(-B*((H*H.conj()).r-len(xs)**2)+2*(C*C-1)*B-C*By)
        require(actual==expected,'conjugate resolvent wedge')
        f=[H.conj()*x-H*x.conj() for x in r]
        atop=sum((2*a*b*ff for a,b,ff in zip(aa,bb,f)),G())
        expected_mark=4*I*(B*(C*Q2-B+Q2y/4)+A*Q2t/4)
        # c=1: B(C Q2-B+Q2_y/4)+A Q2_t/4. The /2i version in the note has factor 2.
        require(atop==expected_mark,'marked conjugate derivative')
        cnt+=1
    return cnt

def physical():
    import mpmath as mp
    mp.mp.dps=90; tau=mp.mpf('1e-80'); out=[]
    def tr(M):return sum(M[i,i] for i in range(M.rows))
    for N in (3,5,7,9,11):
        M=mp.matrix(N); A=mp.matrix(N); i8=pow(8,-1,N);root=[mp.exp(2j*mp.pi*j/N) for j in range(N)]
        R=lambda x:(1-mp.cos(14*mp.pi*x/N))*(1+mp.cos(2*mp.pi*x/N))
        for x in range(N):
            for y in range(N):M[x,y]=root[(-i8*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
            A[x,x]=mp.cos(14*mp.pi*x/N)+R(x)/10+R(x)*mp.sin(2*mp.pi*x/N)/100-mp.mpf(1)/10
            A[x,(x+1)%N]=mp.mpc(-3,-4)/5*R((x+(N+1)//2)%N)/200
            A[(x+1)%N,x]=mp.conj(A[x,(x+1)%N])
        U=mp.expm(1j*N*tau*A)*M; E=mp.eye(N)
        require(mp.norm(U-M)>tau/100,'actual literal tiny kick not bare')
        r=mp.mpf(1)/20; h=50; powers=[mp.mpc(N)];P=E
        for m in range(1,h+1):P=P*U;powers.append(tr(P))
        coeff=[r**m*powers[m]/N for m in range(h+1)]
        pair_split=sum(abs(coeff[m])**2+mp.re(mp.conj(coeff[m])*sum(coeff[k]*coeff[m-k] for k in range(1,m))) for m in range(1,h+1))
        # Grid with more than three times the truncation degree, using matrix-resolvent X directly.
        grid=151; means=[]
        for j in range(grid):
            phase=mp.exp(2j*mp.pi*j/grid); v=r*phase
            # Positive Poisson trace from actual resolvent, as real part of Herglotz trace.
            X=mp.re(tr((E+v*U)*(E-v*U)**-1))/N
            require(X>0,'actual positive Poisson density')
            means.append(X**3)
        rhs=(sum(means)/grid-1)/6
        err=abs(rhs-pair_split);require(err<mp.mpf('1e-60'),'actual native positive cubic from matrix resolvent vs signed trace')
        out.append({'N':N,'error':str(err)})
    return out

def adverse(mode):
    if mode=='missing-split':
        q={1:G(Q(1,4)),2:G(Q(1,6))};x={0:G(Q(1)),**q,**{-m:v.conj() for m,v in q.items()}}
        require(mul(mul(x,x),x)[0]==1+6*sum(v*v.conj() for v in q.values()),'cubic needs split-join')
    elif mode=='bad-factor':
        q=Q(1,3);require((1+6*q*q-1)/3==q*q,'cubic factor six cannot be changed')
    elif mode=='bad-mark':
        b,c,C=Q(2),Q(1),Q(3); bd=2*c*C*b-2*b*b;require(b*b==c*C*b-bd,'height derivative half factor')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['missing-split','bad-factor','bad-mark']);args=a.parse_args()
    if args.adverse: adverse(args.adverse);raise RuntimeError('invalid implementation did not fail witness')
    rng=random.Random(938);r={'analytic_cubic':exact_cubic(rng),'fejer_blocks':fejer(rng),'marked_conjugate':mark(rng),'literal_native':physical()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()
