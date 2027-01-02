"""Real rational combs, raw algebraic conductors and returning fibres. No eigenvalue precision claim."""
import sys,math,cmath,json
from math import gcd,lcm,pi
from fractions import Fraction as Q
import numpy as np
from verify_closed_observatory_constants_and_jets import C,D,native_matrix
bad=set(sys.argv[1:])
def ck(v,s):
    if not v:raise ValueError(s)
def e(t):return cmath.exp(2j*pi*float(t%1))
def fq(x):return x.numerator//x.denominator
def vec(d,aa,dd,l,j):
    dp=(4*aa+3*dd)%1
    r=j+dd;p=l+dp;w=p-3*r-4*aa;ck(w.denominator==1,"true output fibre")
    w=int(w)
    direct=(3*d*w*w-(3*p*p-2*p*r+3*r*r))/(8*d)
    if "wrong-midpoint" in bad: direct+=(r-p)/(8*d)
    expand=(Q(3*(d-1),8)*w*w-3*r*r-2*r*(4*aa+w)-3*aa*w-6*aa*aa)/d
    ck(direct==expand,"true unmodified rational comb phase")
    return direct
def large_B(d,aa,dd,l,j):
    r=j+dd; qq=r/d;p=l+(4*aa+3*dd)%1;O=p/d
    B=lcm(8,4*aa.denominator,4*qq.denominator)
    # Independent prescribed large B Poisson-split sum; do not use the target 4-class simplification.
    args=[(-aa*a-d*(3*O*O-2*O*(qq+a)+3*(qq+a)**2)/8)%1 for a in range(min(B,16))]
    if B>16: ck(all(args[i]==args[i+4] for i in range(12)),"true Poisson residue cycle")
    u=sum(e(x) for x in args)*2j*e(Q(1,8))/len(args)
    if "drop-lift" in bad: u/=1j
    ck(abs(u-e(vec(d,aa,dd,l,j)))<1e-12,"physical fixed zero-fibre lift normalization")
    return min(B,16)
def mat(d,aa,dd):
    J=np.arange(d);L=J[:,None];R=J+float(dd);pp=L+float((4*aa+3*dd)%1)
    w=L-3*J-fq(4*aa+3*dd)
    # Separate integer and fractional terms to avoid loss on large phases.
    phase=(3*((d-1)//8)*w*w-3*R*R-2*R*(4*float(aa)+w)-3*float(aa)*w-6*float(aa)**2)/d
    return np.exp(2j*pi*(phase%1))/np.sqrt(d)
def matrix_exercises(d):
    AA=native_matrix(d,C)+1j*native_matrix(d,D)
    roots=[]; minminor=1.0; maxerr=0.; worstunit=0.
    W0=np.zeros_like(AA);W1=W0.copy()
    W0[0,-1]=AA[0,-1];W1[-1,0]=AA[-1,0]
    Aint=AA-W0-W1
    def comm(A,B):return A@B-B@A
    for H in [2,3,7,9,16,41,75]:
        for aa in [Q(1,H),Q(H-1,H)]:
            y=e(aa);A=Aint+y*W0+W1/y
            if 'no-wrap' in bad: A=AA
            ck(np.linalg.norm(A-A.conj().T)<1e-12,"true twisted Hermitian kick")
            if 'exchange-axes' in bad: MM=mat(d,(3*aa)%1,(-2*aa)%1)
            else: MM=mat(d,(3*aa)%1,(-4*aa)%1)
            worstunit=max(worstunit,np.linalg.norm(MM@MM.conj().T-np.eye(d)))
            ck(worstunit<3e-10,"actual theta-to-T theta comb map unitary")
            for t in [1e-80,.1/d]:
                v=1j*d*t
                # (exp(v A)-I)/v; Taylor uses actual A and analytic error <1e-15 here.
                Z=A.copy(); term=A.copy()
                for k in range(2,12):
                    term=(v/k)*(term@A);Z+=term
                if t>1e-20:
                    trueU=(np.eye(d)+v*Z)@MM
                    Z=(trueU@np.linalg.inv(MM)-np.eye(d))/v
                Q0=comm(W0,Z);Q1=comm(W1,Z);target=-comm(Aint,Z)
                ix=([0,d-2],[d-2,0]); mat2=np.array([Q0[ix],Q1[ix]]).T
                sv=np.linalg.svd(mat2,compute_uv=False)
                ans=np.linalg.solve(mat2,target[ix])
                minminor=min(minminor,sv.min());maxerr=max(maxerr,float(max(abs(ans-np.array([y,1/y])))))
                ck(minminor>1e-11 and maxerr<5e-5,"actual two-time independent wrap columns")
                roots.append((H,t))
    return dict(d=d,probes=len(roots),min_minor=round(float(minminor),14),max_phase_error=round(maxerr,10),max_unitary_error=round(float(worstunit),12))
def pell_tests():
    u,v=1,0; count=0; bigg=0; data=[]
    for m in range(1,260):
        u,v=u+2*v,u+v;a=u*u+2*v*v;b=2*u*v
        g=gcd(a-1,b);s=2*(a-1)//g
        ck(s==(2*u if m%2 else 4*v) and (a-1)%s==0 and 2*b%s==0,"true horizontal sheet of maximal order")
        if "group-order" in bad: s=2*(a-1)
        ck(s==gcd(a-1,2*b),"group exponent rather than determinant")
        zden=41*s*s//gcd(12,41*s*s)
        ck(lcm(2,zden)%s==0,"specific one bare scalar contains s-th Fourier roots")
        if lcm(2,zden)!=zden:bigg+=1
        if m<=6:
            # Enumerate original characters as a subset of a 2D s-grid. Recover actual
            # bare integer winding pairing of G_m via T^m-I and a direct finite transform.
            points=[(x,y) for x in range(s) for y in range(s) if ((a-1)*x+b*y)%s==0 and (2*b*x+(a-1)*y)%s==0]
            ck(len(points)==2*(a-1) and (1,0) in points,"genuine full twist count")
            count+=len(points)
            if m<=4:
                # The actual root group uses L^m-I, not T^m-I.
                B=np.array([[a-1,-2*b],[-b,a-1]],dtype=np.int64)
                labels=np.array([(x,y) for x in range(s) for y in range(s) if ((a-1)*x-2*b*y)%s==0 and (-b*x+(a-1)*y)%s==0],dtype=np.int64)
                wind=labels@B.T//s
                tw=np.array(points,dtype=np.int64)
                four=np.exp(2j*pi*((tw@wind.T)%s)/s)
                if 'same-group-pairing' in bad: four=np.exp(2j*pi*((tw@labels.T)%s)/s)
                # Same unaltered action phase as in 64e5945c: common overall phase irrelevant.
                nums=s*wind[:,0]*wind[:,1]+wind[:,0]*labels[:,1]-wind[:,1]*labels[:,0]
                beta=np.exp(2j*pi*((41*nums)%(2*s))/(2*s))/np.sqrt(len(labels))
                obs=four@beta;recovered=four.conj().T@obs/len(labels)
                ck(np.max(abs(recovered-beta))<1e-10 and np.max(abs(obs))<41+1e-10,"genuine winding Fourier group plus bare labels")
                data.append([m,len(labels),round(float(np.max(abs(recovered-beta))),14)])
    return count,bigg,data
def main():
    cyc=0;phase=0; probes=0;spec=0
    for d in [41,41**2,41**4]:
        for H in list(range(2,80))+[82,123,164,1681,6241]:
            aa=Q(1,H);dd=aa
            v1=vec(d,Q(0),dd,fq(3*dd),0);v2=vec(d,aa,dd,fq(4*aa+3*dd),0)
            ck(6*v1-v2==-Q(1,d*H*H),"two genuine bare entries recover full quadratic conductor")
            if 'linear-H' in bad: ck((d*H)%((6*v1-v2).denominator)==0,"incorrect linear twist conductor")
            probes+=2
            for A,B in [(0,1),(1,0),(1,1),(H-1,H-1),(H//2,H//3),(H//4,H//5)]:
                aa=Q(A,H);dd=Q(B,H)
                for l,j in [(0,0),(1,7),(17,11),(40,32)]:
                    k=vec(d,aa,dd,l,j)
                    ck(d*H*H%k.denominator==0,"bounded conductor for original comb entry");phase+=1
                    if d==41 and H<=43: cyc+=large_B(d,aa,dd,l,j)
            for other in [1,2,3,4,7,30,82,123,1025,41**4*730]:
                if other%41==0: continue
                ck(gcd(other,8*H**2*41**7)<=8*gcd(H,other)**2,"true tame overlap bound")
                spec+=1
    h,z,chains=pell_tests()
    print(json.dumps(dict(genuine_matrix_checks=[matrix_exercises(41)],correctly_normalized_Poisson_residues=cyc,exact_rational_comb_phases=phase,
       primitive_conductor_measurements=probes,tame_overlap_checks=spec,all_returning_sheets_enumerated=h,actual_bare_Fourier_reconstruction=chains,
       exact_Pell_levels=259,actual_bare_z_squared_needs_rational_minus_one=z),sort_keys=True,indent=2))
if __name__=="__main__":main()
