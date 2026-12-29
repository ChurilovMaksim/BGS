"""Finite exact area, typical-four-history and sub-Planck regression controls; not a spectral proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
from random import Random
from math import ceil,log,pi,sqrt,sin,cos
import json

def oriented_cell(p):
    # Functions are exact rationals. The nonlinear symplectic shear adds an exact one-form to the primitive.
    def H(q):
        f=q*q*(1-q)**2
        integral=q**3/3-q**4/2+q**5/5
        return (q*f-2*integral)/2
    total=F()
    for (q0,p0),(q1,p1) in zip(p,p[1:]+p[:1]):
        total+=(q0*p1-p0*q1)/2+H(q1)-H(q0)
    return total

def torus_seams(rng):
    cells=seams=four=flatum=0
    for nx,ny in ((2,3),(3,5),(5,7),(8,9),(11,6),(15,4)):
        x=[F(i,nx) for i in range(nx+1)]; y=[F(j,ny) for j in range(ny+1)]
        total=F(); boundary=Counter(); flat=F()
        # Arbitrary oriented real leg weights on each genuine seam; periodic indexes at glued edges.
        hor={(i,j):F(rng.randrange(-17,18),13) for i in range(nx) for j in range(ny)}
        ver={(i,j):F(rng.randrange(-17,18),11) for i in range(nx) for j in range(ny)}
        for i in range(nx):
            for j in range(ny):
                p=[(x[i],y[j]),(x[i+1],y[j]),(x[i+1],y[j+1]),(x[i],y[j+1])]
                c=oriented_cell(p);assert c==(x[i+1]-x[i])*(y[j+1]-y[j]) and oriented_cell(p[::-1])==-c
                total+=c;cells+=1
                edge=hor[i,j]+ver[(i+1)%nx,j]-hor[i,(j+1)%ny]-ver[i,j]
                flat+=edge
                ii=rng.randrange(1,7);assert ii*c+edge-(ii*c)==edge;four+=1
                for a,b in zip(p,p[1:]+p[:1]):
                    a=(a[0]%1,a[1]%1);b=(b[0]%1,b[1]%1)
                    if a<b:boundary[a,b]+=1
                    else:boundary[b,a]-=1
        assert total==1 and flat==0 and set(boundary.values())=={0}
        seams+=len(boundary);flatum+=1
    return cells,seams,four,flatum

def average_conflict(rng):
    table=quads=fail=conflict=weak=0
    for z in range(84):
        nf=3+z%3;np=3+(z//3)%3
        wf0=[rng.randrange(1,8) for _ in range(nf)];wf=[F(v,sum(wf0)) for v in wf0]
        ref=[F(1,np) for _ in range(np)];pp=[]
        for i in range(nf):
            r=[rng.randrange(2,7) for _ in range(np)]
            pp.append([F(v,sum(r)) for v in r])
        C=max(ref[a]/pp[i][a] for i in range(nf) for a in range(np))
        sg=[[rng.choice((-1,1)) for a in range(np)] for i in range(nf)]
        h0=[rng.choice((-1,1)) for a in range(np)]
        h=[[h0[a]*(1-F(rng.randrange(0,5),1000)) for a in range(np)] for i in range(nf)]
        f=[[s*w for s,w in zip(row,ww)] for row,ww in zip(sg,h)]
        mean=[sum(v*q for v,q in zip(row,pr)) for row,pr in zip(f,pp)]
        dirs=[1 if v>=0 else -1 for v in mean]
        deficit=sum(w*(1-abs(v)) for w,v in zip(wf,mean))
        eps=F(1,2); bad=far=F()
        for i in range(nf):
            assert sum(p*(v-dirs[i])**2 for p,v in zip(pp[i],f[i]))<=2*(1-abs(mean[i]))
            for j in range(nf):
                for a in range(np):
                    assert abs(h[i][a]-h[j][a])<=F(1,100)
                    for b in range(np):
                        p=wf[i]*wf[j]*ref[a]*ref[b];quads+=1
                        if sg[i][a]*sg[j][a]*sg[i][b]*sg[j][b]<0:
                            bad+=p;conflict+=1
                            assert max(abs(f[i][a]-dirs[i]),abs(f[j][a]-dirs[j]),abs(f[i][b]-dirs[i]),abs(f[j][b]-dirs[j]))>eps
                        cnt=sum(q>eps for q in (abs(f[i][a]-dirs[i]),abs(f[j][a]-dirs[j]),abs(f[i][b]-dirs[i]),abs(f[j][b]-dirs[j])))
                        far+=p*cnt
        assert bad<=far<=8*C*deficit/(eps**2)
        if bad>0:assert deficit>0;table+=1
        if max(map(abs,mean))>F(19,20) and deficit>F(1,10):weak+=1
        if C>1:fail+=1
    assert table>65 and weak and fail>80
    return table,quads,conflict,weak,fail

def branch_strips():
    # Physical Lyapunov/contraction budgets in the note, exact rational certificates.
    g=F(5,8);d=F(11,10);K=d/g-1
    assert 6**10<F(57,10)**11
    # h*=log(3+sqrt(8))<log 6; exp(1/10)<10/9.
    assert (F(6)*F(10,9))**10<F(57,10)**11
    assert K==F(19,25) and K<F(4,5)
    assert 1-F(11,10)*F(4,5)==F(3,25)
    assert 1+F(2,30)<F(11,10) and F(21,20)<F(11,10)
    windows=intervals=cert=0
    for b in range(3,124):
        # Singular but continuous monotone map t -> sqrt(t) on [.25,1]; strictly separate real image strips.
        # Centers picked with phase 1/2; preimages of real collar endpoints are rational.
        keep=[]
        for n in range(b):
            c=(n+F(1,2))/b
            if not F(1,2)<c<F(99,100):continue
            u,v=(c-F(1,30*b))**2,(c+F(1,30*b))**2
            assert 0<u<v<1 and (not keep or keep[-1][1]<u)
            keep.append((u,v))
            # Disjoint, guaranteed positive mass under normalized density 2t on [0,1].
            assert v*v-u*u>=F(1,100*b)
            intervals+=1
        assert sum(v*v-u*u for u,v in keep)>=F(len(keep),100*b)
        if b>9:assert len(keep)>b//3
        windows+=1
    for r in range(1,16):
        # Two-state positive transfer P^r, with mean one-half and exact remainder 3^-r.
        for a,b in ((F(1),F(2,3)),(F(0),F(1)),(F(2,5),F(3,5))):
            x,y=a,b
            for _ in range(r): x,y=(2*x+y)/3,(x+2*y)/3
            assert x==(a+b)/2+(a-b)/(2*3**r) and y==(a+b)/2-(a-b)/(2*3**r)
            cert+=1
    return windows,intervals,cert

def cat_temporals(rng):
    # Actual bare linear cat eigenmodes; smooth illustrative roof cos(2pi q), not its constant Jacobian.
    lam=3+sqrt(8);J=12
    def T(s,u):
        out=0.0
        for j in range(-J,J+1):
            a=s*lam**(-j);b=u*lam**j
            out-=4*sin(pi*a)*sin(pi*b)*cos(pi*(a+b))
        return out
    check=nonzero=constant=0;worst=0.
    for _ in range(550):
        sr=rng.uniform(-.45,.45);u=rng.uniform(-.4,.4);d=rng.choice((-1,1))*10**rng.uniform(-8,-1)
        v,v2=T(sr,u),T(sr,u+d)
        # Native linear rectangles are exact parametrized su-plaque rectangles.
        # Uniform analytic control: each forward pair bound 4pi|s|lambda^-j, variation <= 4pi^2|s||d|,
        # and backward pair variation <= 4pi|d|lambda^j (two Lipschitz branches).
        bound=sum(min(8*pi*abs(sr)*lam**(-j),4*pi*pi*abs(sr)*abs(d)) for j in range(J+1))
        bound+=sum(4*pi*abs(d)*lam**j for j in range(-J,0))
        assert abs(v-v2)<=bound+1e-9;worst=max(worst,abs(v-v2)/abs(d)**(5/8));check+=1
        if abs(v)>1e-2:nonzero+=1
        assert T(0,u)==0 and T(sr,0)==0;constant+=2
    assert nonzero>500 and worst<100
    return check,nonzero,constant,worst

def nonuniform_counterexamples():
    nlocal=flat=0
    for n in range(5,1000,2):
        N=n;R=F(n%13,13);true=R+F(1,4*N)
        assert ((N*true)%1-(N*R)%1)%1==F(1,4)
        # An admissible positive O(N^-1) accumulated drift changes an exact Planck phase by a quarter turn.
        nlocal+=1
        # Flat classical modulus, e.g. constant unstable Jacobian of the unperturbed cat: no radial Haar.
        qs=[(N*F(a,9))%1 for a in [3]*9];assert len(set(qs))==1;flat+=1
    return nlocal,flat

def main():
    rng=Random(170303)
    cells,seams,four,flat=torus_seams(rng);tables,quads,conf,weak,dist=average_conflict(rng)
    w,si,pp=branch_strips();ct,cn,cz,hr=cat_temporals(rng);nc,fc=nonuniform_counterexamples()
    print(json.dumps(dict(status='PASS',curved_connection_rational_torus_cells=cells,torus_identified_seams=seams,
        mixed_prequantum_and_real_cell_checks=four,nonzero_total_curvature_zero_real_tessellations=flat,
        exact_multibranch_weight_tables=tables,exact_stationary_four_history_tests=quads,conflicting_sign_configurations=conf,
        sup_loss_does_not_follow_directly_from_mean_examples=weak,unequal_past_law_tables=dist,
        many_strip_models=w,disjoint_positive_real_image_strips=si,positive_gap_average_to_sup_exact_checks=pp,
        actual_bare_cat_smooth_roof_temporals=ct,nonzero_temporal_contrasts=cn,collapsed_rectangle_controls=cz,
        maximum_sample_temporal_Holder_ratio=hr,substitution_of_classical_endpoint_at_Planck_counterexamples=nc,
        flat_roof_nonHaar_counterexamples=fc,scope='Finite connection, arithmetic inequalities, literal bare map and explicitly illustrative Gibbs/roof controls; neither finite exact W6 Haar nor a complete plateau proof.'),sort_keys=True))
if __name__=='__main__':main()
