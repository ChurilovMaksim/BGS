"""Independent physical adjacent-shift, geometric matching, and forgotten-inlet controls."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product,permutations
from collections import Counter
from random import Random
import json
from math import pi
import numpy as np
C=Counter()
def ck(b,k):
    if not b:raise RuntimeError(k)
    C[k]+=1

def native(n):
    i=np.arange(n);x,y=np.meshgrid(i,i,indexing='ij');iv=pow(8,-1,n);M=np.exp(2j*pi*((-iv*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
    def r(z):return (1-np.cos(14*pi*z))*(1+np.cos(2*pi*z))
    q=i/n;A=np.diag(np.cos(14*pi*q)+r(q)/10+r(q)*np.sin(2*pi*q)/100-.1).astype(complex)
    for l in (-1,1):A[i,(i+l)%n]=r(q+l/(2*n)+.5)*(-3-4j*l)/1000
    ck(np.max(np.abs(A-A.conj().T))<1e-13,'true_midpoint_generator')
    w,H=np.linalg.eigh(A)
    return M,w,H

def physical():
    rng=Random(5718)
    for n in (9,13,17,25,33):
        M,w,H=native(n);I=np.arange(n);S=(8*((I[:,None]+I[None,:])%n)//n);V=np.exp(2j*pi*I/n);J=np.ones((n,n))/n
        for t in (0.,.000011,.013,.21):
            U=(H*np.exp(1j*n*t*w))@H.conj().T@M;P=abs(U)**2
            us={};ws={};absw={}
            for a in range(n-4):
                b=a+4;phi=np.exp(2j*pi*(-3*a-6)/n);z=np.outer(U[:,a]*U[:,b].conj(),U[a,:]*U[b,:].conj());qa=np.outer(P[:,a],P[a,:]);qb=np.outer(P[:,b],P[b,:]);u,v=np.meshgrid(I,I,indexing='ij')
                ck(np.linalg.norm(U[:,b]-phi*V*U[:,a])<100*t+5e-14 and np.linalg.norm(U[b,:]-phi*V*U[a,:])<700*t+5e-14,'literal_four_step_covariances_both_sides')
                ar=np.sum(np.abs(z-qa*np.exp(2j*pi*(6*a+12-u-v)/n)));ck(ar<800*t+2e-13 and np.sum(np.abs(qa-qb))<1600*t+2e-13,'geometric_phase_clock_at_actual_raw_endpoints')
                ck(abs(np.sum(qa*qb)-np.sum(abs(z)**2))<2e-14/n,'true_equal_badge_positive_product')
                cc=np.array([z[S==s].sum() for s in range(8)]);aa=np.array([abs(z[S==s]).sum() for s in range(8)]);W=2*np.vdot(cc,cc).real/n**2;A=2*np.dot(aa,aa)/n**2
                ck(-2e-14<=W<=A+2e-14 and A<=2/n**2+1e-14,'two_oriented_flat_assigned_swap_cost')
                if t<=.000011:ck(W*n**2>1/8 and np.sum(qa*qb)*n**2>.95,'nonasymptotic_small_kick_geometric_positive_factor')
                ck(np.max(abs(z.sum(axis=0)))<2e-13,'individual_exposed_outlet_unread_inlet_orthogonality')
                if a in (0,8):us[a]=z;ws[a]=W;absw[a]=A
                for length in (1,2,4):
                    G=np.linalg.matrix_power(P,length);z1=U[:,a]*U[:,b].conj();t1=G@z1
                    ck(np.max(abs(t1-(G-J)@z1))<2e-13 and np.max(abs(t1))<=np.max(abs(G-J))+1e-13,'physical_complete_partial_record_inlet_cancellation')
                    if length==2 and a%3==0:
                        j=rng.randrange(n);raw=sum(P[j,h]*P[h,u]*z1[u] for h,u in product(range(n),repeat=2));ck(abs(raw-t1[j])<2e-13,'direct_two_unread_raw_dates_not_a_flat_independence_assumption')
            if n<17 or t not in (.013,.21):continue
            # Crossed and uncrossed actual fixed-edge assignments. Sum exactly over the eight common geometric bins on each pair.
            for gap in (1,3):
                G=np.linalg.matrix_power(P,gap);eps=np.max(abs(n*G-1));blocks={}
                for a in (0,8):
                    for br in (False,True):
                        z=us[a].conj() if br else us[a]
                        for k in range(8):blocks[a,br,k]=np.where(S==k,z,0.)@G
                for perm in ((0,1,2,3),(0,2,1,3),(0,2,3,1)):
                    total=0j
                    for p0,p1,k,h in product((False,True),(False,True),range(8),range(8)):
                        v=(blocks[0,p0,k],blocks[0,not p0,k],blocks[8,p1,h],blocks[8,not p1,h]);total+=np.trace(v[perm[0]]@v[perm[1]]@v[perm[2]]@v[perm[3]])
                    flat=ws[0]*ws[8];cost=max(1,absw[0]/ws[0],absw[8]/ws[8]);ck(abs(total.imag)<1e-10*flat,'both_orientations_conjugation_closure_in_braided_date_order')
                    ck(abs(total-flat)<=flat*((1+eps*cost**2)**4-1+2e-10),'true_per_assigned_matching_relative_link_expansion')
                    if gap==3:ck(total.real>0 and abs(total.real/flat-1)<.25,'positive_actual_braided_geometric_assignment')
    return

def geometry():
    rng=Random(5207)
    for n in (127,41**3,41**52):
        m=156
        centers=[3+5*j for j in range(10)];pool=list(range(1,13));E={}
        for trial in range(70):
            x=[rng.randrange(n) for _ in range(m)];y=x[:];a=rng.randrange(n-4);i,j=centers[:2];x[i],x[j],y[i],y[j]=a,a+4,a+4,a
            xc=centers[2:];rng.shuffle(xc);bs=pool[:];rng.shuffle(bs);s=rng.randrange(5);match=[]
            for h in range(s):
                p,q=xc[2*h:2*h+2];a=8*bs[h];z=a+4
                if rng.randrange(2):p,q=q,p
                x[p],x[q],y[p],y[q]=a,z,z,a;match.append((min(p,q),max(p,q),a))
            d=[b-a for a,b in zip(x,y)];r=[6*d[h]-d[(h-1)%m]-d[(h+1)%m] for h in range(m)]
            ck(set(r)<={0,-4,4,-24,24} and sum(r)==0 and Counter(x)==Counter(y),'bounded_five_residue_true_strings_and_integer_occupation')
            ck(all(any(r[h]!=r[(h+j)%m] for h in range(m)) for j in range(1,m)),'physical_force_primitive_after_sparse_microscopic_badge')
            recovered={}
            for p in centers[2:]:
                if y[p]!=x[p]:recovered.setdefault(min(x[p],y[p]),[]).append(p)
            ck(sorted((min(v),max(v),a) for a,v in recovered.items())==sorted(match),'once_counted_matching_regardless_of_other_raw_values')
if __name__=='__main__':
    physical();geometry();print(json.dumps({'status':'PASS','checks':dict(sorted(C.items())),'scope':'independent finite physical and exact combinatorial controls; not the all-dimensional proof'},sort_keys=True))
