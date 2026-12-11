#!/usr/bin/env python3
"""Direct native physical matrices, literal and stress pins; exact N=7 degeneracies treated with spectral projectors."""
import mpmath as mp,json
from replay_binary_shift_exact import sign,phase,ck

def E(x):return mp.expjpi(2*x)
def matrices(n):
 M=mp.matrix([[E(mp.mpf(phase(n,x,y))/n)/mp.sqrt(n) for y in range(n)] for x in range(n)]);A=mp.zeros(n);B=mp.zeros(n);rr=lambda x:(1-mp.cospi(14*x))*(1+mp.cospi(2*x))
 for x in range(n):
  q=mp.mpf(x)/n;A[x,x]=mp.cospi(14*q)+rr(q)*(mp.mpf('.1')+mp.sinpi(2*q)/100)-mp.mpf('.1');v=mp.mpc(-3,-4)/1000*rr(q+mp.mpf('.5')+mp.mpf(1)/(2*n));A[x,(x+1)%n]+=v;A[(x+1)%n,x]+=v.conjugate();B[x,(x-4)%n]=sign(x-2,n)
 return M,A,B
def tr(A):return sum(A[i,i] for i in range(A.rows))
def h2(A):return sum(abs(z)**2 for z in A)
def fmt(v,n=22):return mp.nstr(v,n)
def calc(n):
 M,A,B=matrices(n);k=1/(n*mp.sinpi(mp.mpf(1)/(2*n)))**2;bare=tr(B.H*M.H*B*M)/n;t=mp.mpf('1e-80');norm=sum(mp.svd(A*B-B*A,compute_uv=False));ck(abs(bare-k)<mp.mpf('1e-140') and norm<4832,'direct native bare optimizer and trace norm');res=[]
 for z in [t,mp.mpf('.037')]:
  U=mp.expm(mp.j*n*z*A)*M;v=tr(B.H*U.H*B*U)/n;diff=abs(v-k);ck(diff<z*norm+mp.mpf('1e-130'),'Duhamel with independently calculated trace norm');res.append(dict(tau=str(z),actual_marked_character=fmt(v,30),absolute_change_over_tau=fmt(diff/z,15)))
 out=dict(N=n,cyclic_mask_variation=sum(abs(sign(i+1,n)-sign(i,n)) for i in range(n)),bare_exact_center=fmt(k,30),actual_commutator_trace_norm=fmt(norm,18),measurements=res)
 if n==7:
  ck(max(abs(z) for z in A-mp.mpf('.9')*mp.eye(n))<mp.mpf('1e-140'),'native 7-kick is scalar');W=E(-mp.mpf(1)/12)*M;P=[sum([E(-mp.mpf(j*h)/3)*(W**h) for h in range(3)],mp.zeros(n))/3 for j in range(3)];r=[int(mp.nint(tr(p).real)) for p in P];mass=[sum(h2(P[j]*B*P[i]) for i in range(3) for j in range(3) if (i-j)%3==k)/n for k in range(3)];ck(r==[2,2,3] and abs(sum(mass)-1)<mp.mpf('1e-140'),'complete spectral blocks and mass');
  for h in range(-4,5):ck(abs(sum(mass[j]*E(mp.mpf(h*j)/3) for j in range(3))-tr(B.H*(M**(-h))*B*(M**h))/n)<mp.mpf('1e-135'),'true degenerate all-gaps Fourier orientation')
  out['exact_native_scalar_kick_degenerate_projectors']=dict(ranks=r,three_gap_masses=[fmt(x,30) for x in mass])
 return out
if __name__=='__main__':
 mp.mp.dps=165;rows=[calc(n) for n in [3,5,7,9,13,17,25]];print(json.dumps(dict(scope='true finite native unitary and coordinate binary shift including composites, scalar-kick spectral block resolution, dense high precision not its own asymptotic proof',decimal_precision=mp.mp.dps,continuum_lower_center=fmt(4/mp.pi**2,45),finite=rows),indent=2))
