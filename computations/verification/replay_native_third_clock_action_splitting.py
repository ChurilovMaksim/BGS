#!/usr/bin/env python3
"""Independent second-order orbit derivative closure on the Laurent-Fourier potential; rigorous real embedding and actual odd matrices."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import combinations,product,permutations
from math import lcm
from collections import defaultdict, Counter
from hashlib import sha256
import sympy as sp,mpmath as mp,json
from replay_native_third_clock_local_action_jets import full
from replay_native_no_unit_charge import literal_U
def ck(v,s):
    if not v:raise ArithmeticError(s)
def modp(P,R,rows):
    iv=lambda x:pow(x%P,-1,P);I=pow(R,7,P);cos=lambda i,j:{(i,j):iv(2),(-i,-j):iv(2)};sin=lambda i,j:{(i,j):iv(2*I),(-i,-j):(-iv(2*I))%P}
    def plus(u,v):
        c=dict(u)
        for k,r in v.items():c[k]=(c.get(k,0)+r)%P
        return {k:x for k,x in c.items() if x}
    def scale(u,a):return {k:a*v%P for k,v in u.items()}
    def times(u,v):
        w=defaultdict(int)
        for (i,j),x in u.items():
            for (p,q),y in v.items():w[i+p,j+q]+=x*y
        return {k:x%P for k,x in w.items() if x%P}
    one={(0,0):1};c7=cos(7,0);c1=cos(1,0);r=times(plus(one,scale(c7,-1)),plus(one,c1));t=times(plus(one,c7),plus(one,scale(c1,-1)));b=plus(scale(cos(0,1),-3),scale(sin(0,1),4));A=plus(plus(plus(plus(c7,scale(r,iv(10))),scale(times(r,sin(1,0)),iv(100))),scale(one,-iv(10))),scale(times(t,b),iv(500)))
    def L(z):a,b=z;return [(3*a-4*b)%P,(-2*a+3*b)%P]
    def add(u,v):return [(x+y)%P for x,y in zip(u,v)]
    def f(z):
        a,b=z;return [sum(c*pow(R,(2*a*k+2*b*l)%28,P)*pow(I*k%P,u,P)*pow(I*l%P,v,P) for (k,l),c in A.items())%P for u,v in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
    def solve(h):
        ans=[]
        for k in range(3):
            a,b=add(h[k],L(add(h[(k-1)%3],L(h[(k-2)%3]))));ans.append([(7*a+10*b)*iv(14)%P,(5*a+7*b)*iv(14)%P])
        return ans
    cas=0
    for row in rows:
        a,b=row['z'];z=[(a,b)]
        for _ in range(2):a,b=(3*a-4*b)%14,(-2*a+3*b)%14;z.append((a,b))
        v=list(map(f,z));X=[[-f[2]%P,f[1]] for f in v];u=solve(X);H=[]
        for i,g in enumerate(v):
            a,b=add(L(u[(i-1)%3]),[x*iv(2)%P for x in X[i]]);H.append([(-g[4]*a-g[5]*b)%P,(g[3]*a+g[4]*b)%P]);
        t=solve(H);d0=sum(x[0] for x in v)%P;d1=0;d2=0
        for i,g in enumerate(v):
            a,b=u[i];x,y=t[i];d1+=g[1]*a+g[2]*b;d2+=g[1]*x+g[2]*y+iv(2)*(g[3]*a*a+2*g[4]*a*b+g[5]*b*b)
        modK=lambda e:sum(v*pow((R+iv(R))%P,j,P) for j,v in enumerate(e[:-1]))*iv(e[-1])%P
        ck(list(map(modK,row['jets']))==[d0,d1%P,d2%P],'all three native Q(2cos(pi/14)) jet coefficients vs separate modular Fourier, linear closure and direct second flow variation');cas+=3
    return cas

def displace(r):
    l=Q(19,10);h=Q(2);p=lambda z:z**6-7*z**4+14*z*z-7
    # Largest root: derivative is positive on [1.9,2], since 3u²−14u+14>0 at u=1.9² and increases thereafter.
    ck(p(l)<0<p(h) and 3*l**4-14*l**2+14>0 and 6*l*l-14>0,'unique isolating interval')
    for _ in range(110):
        m=(l+h)/2
        if p(m)>0:h=m
        else:l=m
    def val(v):
        a=b=Q(0)
        for x in reversed(v[:-1]):
            v0=[a*l,a*h,b*l,b*h];a=x+min(v0);b=x+max(v0)
        return a/v[-1],b/v[-1]
    V=[[val(e) for e in h['jets']] for h in r];mins=[None]*3;cnt=[0]*3
    for i,j in combinations(range(len(r)),2):
        for n in range(3):
            if r[i]['jets'][n]==r[j]['jets'][n]:continue
            a,b=V[i][n];c,d=V[j][n];z=max(a-d,c-b);ck(z>0,'isolated physical real embedding separates algebraically distinct jets');cnt[n]+=1;mins[n]=min(mins[n],z) if mins[n] else z;break
    M=defaultdict(list)
    for k,row in enumerate(r):M[tuple(row['jets'])].append(k)
    rem=[[r[k]['z'] for k in c] for c in M.values() if len(c)>1];ck(rem==[[(0,0),(0,7)],[(7,0),(7,7)]],'complete eventual coincident list only protected');ck(cnt==[2222,8,46],'all first-nonzero-order counts')
    # Native first/second-clock products can have protected slopes in this finite set. Every primitive is separated from them already at the first jet; for mixed m1+unprotected m2 use the uniform parity intervals in the proof.
    tar=[Q(27,10),Q(7,10),Q(-13,10),Q(-33,10)];gap=min(max(a-y,y-b) for h,row in enumerate(r) if row['period']==3 for a,b in [V[h][0]] for y in tar);ck(gap>Q(1,10**7),'mixed third-clock slopes')
    return dict(real_root_bracket=[str(l),str(h)],first_separating_pair_counts=cnt,smallest_nonzero_absolute_jet_certified_lower=[str(q) for q in mins],smallest_resolutions_decimal=[float(q) for q in mins],smallest_third_primitive_vs_protected_mixed_first_slope_lower=str(gap),all_persistent_twins=rem)

def plateaus(r):
    out=[]
    for j in range(4):
        M=defaultdict(list)
        for h in r:M[tuple(h['jets'][:j])].append(h)
        total=0;residue=[]
        for c in M.values():
            for x,y in product(c,repeat=2):
                b=(Q(x['B'])-Q(y['B']))%1
                if b in (0,Q(1,2)):total+=(-1 if b else 1)*x['period']*y['period']
        for u in range(1,28,2):
            # Exact polynomial reduction via cyclotomic Φ28: value should be rational at each stage if conjugate classes happen to cancel; keep full cyclotomic vector even otherwise.
            Y=[0]*28
            for c in M.values():
                for x,y in product(c,repeat=2):Y[int(28*u*(Q(x['B'])-Q(y['B'])))%28]+=x['period']*y['period']
            X=sp.symbols('X');a=sp.rem(sum(t*X**k for k,t in enumerate(Y)),sp.cyclotomic_poly(28,X),domain=sp.QQ);residue.append([u,str(a/196)]);ck(j!=3 or a==580,'terminal every odd residue equals 145/49')
        c=Q(total,196);out.append(dict(stage=j,frequency_classes=len(M),all_odd_plateau=str(c),phase_residue_plateau=residue))
    ck([x['all_odd_plateau'] for x in out]==['55/7','316/49','352/49','145/49'],'all odd plateau sequence');return out

def check_hess():
    a,b,c=sp.symbols('a:3'),sp.symbols('b:3'),sp.symbols('c:3');T=lambda i:sp.Matrix([[-a[i]/b[i],-1/b[i]],[b[i]-a[i]*c[i]/b[i],-c[i]/b[i]]]);H=sp.Matrix(3,3,lambda i,j:(c[(i-1)%3]+a[i] if i==j else b[i] if j==(i+1)%3 else b[j]));ck(sp.cancel((-H).det()-sp.prod(b)*((T(2)*T(1)*T(0)).trace()-2))==0,'independent algebraic 3-coordinate determinant vs actual monodromy factors')
def character_check():
    out=[];I=sp.I
    for r in range(1,28,2):
        d=(1+I**r)/(2*sp.sqrt(2));u=sp.Matrix([1,d,sp.Rational(1,7)]);M=u*u.conjugate().T+sp.diag(0,sp.Rational(5,4),sp.Rational(144,49));h=(-I)**r;native=sp.Matrix([[1,sp.conjugate(d),sp.Rational(1,7)],[d,sp.Rational(3,2),sp.conjugate(I**r/7)*(-h*d)],[sp.Rational(1,7),I**r*sp.conjugate(-h*d)/7,sp.Rational(145,49)]]);ck((M-native).applyfunc(sp.simplify)==sp.zeros(3),'independent protected-match cubic Gram signs')
        chars=[sp.Matrix([1,3,2])/6,sp.Matrix([1,-3,2])/6,sp.Matrix([1,0,-1])/3];vals=[sp.simplify((x.T*M*x)[0]) for x in chars];expected=[sp.Rational(293,392)+3/(28*sp.sqrt(2)),sp.Rational(293,392)-3/(28*sp.sqrt(2)),sp.Rational(20,49)];ck(all(sp.simplify(a-b)==0 for a,b in zip(vals,expected)),'S3 Schur projected returns');out.append([r,*map(str,vals)])
    return out

def true():
    mp.mp.dps=165;out=[]
    for n in (3,5,7,9,13,15,21):
        U=literal_U(n,mp);t=U**3;tr=mp.fsum(t[i,i] for i in range(n));tri=mp.fsum(U[i,j]*U[j,k]*U[k,i] for i in range(n) for j in range(n) for k in range(n));err=abs(tr-tri);ck(err<mp.mpf('1e-153'),'actual native cube via direct three edge placements');p1=mp.fsum(U[i,i] for i in range(n));V=U*U;p2=mp.fsum(V[i,i] for i in range(n));P=[p1**3,p1*p2,tr];ce=mp.mpf(0)
        if n<=7:
            W=[]
            for sig in permutations(range(3)):
                inversions=sum(sig[i]>sig[j] for i,j in combinations(range(3),2));fixed=sum(k==i for i,k in enumerate(sig));z=mp.fsum(mp.fprod(U[x[i],x[sig[i]]] for i in range(3)) for x in product(range(n),repeat=3));W.append((fixed,(-1)**inversions,z));ce=max(ce,abs(z-P[0 if fixed==3 else 1 if fixed==1 else 2]));
            qs=mp.fsum(z for f,sg,z in W)/6;qa=mp.fsum(sg*z for f,sg,z in W)/6;qm=mp.fsum((f-1)*z for f,sg,z in W)/6;ce=max(ce,abs(qs-(P[0]+3*P[1]+2*P[2])/6),abs(qa-(P[0]-3*P[1]+2*P[2])/6),abs(qm-(P[0]-P[2])/3));ck(ce<mp.mpf('1e-150'),'six explicit cubic native permutation traces and three Schur characters')
        ck(abs(abs(tr)**2-(49 if n%7==0 else 1))<mp.mpf('1e-70'),'low-dimensional pinned vs exact bare energy check');out.append(dict(N=n,bare_energy=49 if n%7==0 else 1,pinned_energy_minus_bare=mp.nstr(abs(tr)**2-(49 if n%7==0 else 1),10),three_edge_identity_error=mp.nstr(err,8),cubic_tensor_identity_error=(mp.nstr(ce,8) if n<=7 else None)))
    return out
if __name__=='__main__':
    r=full(2);ck(len(r)==68 and sum(h['period'] for h in r)==196 and sum(h['period']==3 for h in r)==64,'complete simple grid');mods=[]
    for p in (7340033,998244353):
        rt=pow(int(sp.primitive_root(p)),(p-1)//28,p);ck(pow(rt,14,p)==p-1 and pow(rt,4,p)!=1,'primitive 28th root');mods.append(dict(prime=p,root28=rt,verified_jet_coefficients=modp(p,rt,r)))
    check_hess();print(json.dumps(dict(self='actual m=3; dimension averaged; phase representation Q[X]/(X^6−7X^4+14X²−7), X=2cos(pi/14)',independent_modular=mods,real_separations=displace(r),plateaus=plateaus(r),cubic_Gram_residue_algebra=character_check(),actual_odd_native_matrices=true(),jet_data=r),indent=2))
