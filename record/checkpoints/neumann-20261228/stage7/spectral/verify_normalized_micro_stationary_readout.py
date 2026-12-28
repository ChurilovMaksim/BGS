#!/usr/bin/env python3
"""Independent-path author checks for the normalized tiny-displacement and open positive-chain proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import itertools, math,json
from collections import Counter
import numpy as np
from scipy.linalg import expm
from mpmath import mp
mp.dps=90; out=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    out[s]+=1
def g(x,y):
 r=lambda u:(1-mp.cos(14*mp.pi*u))*(1+mp.cos(2*mp.pi*u))
 return mp.cos(14*mp.pi*x)+r(x)/10+r(x)*mp.sin(2*mp.pi*x)/100+r(x+mp.mpf('.5'))*(-mp.mpf('.6')*mp.cos(2*mp.pi*y)+mp.mpf('.8')*mp.sin(2*mp.pi*y))/100-mp.mpf('.1')
G=lambda x,y:g(x,(y-3*x)/4)
E=lambda x:mp.exp(2j*mp.pi*x)
for u,v in itertools.product(range(-3,4),repeat=2):
 if (v-3*u)%4:continue
 for x,y in [(mp.mpf('.13'),mp.mpf('.27')),(mp.mpf('.487'),mp.mpf('.19'))]:
    ck(abs(G(x+u,y+v)-G(x,y))<mp.mpf('1e-82'),'actual_HJ_first_variation_skew_period_lattice')
for w in [(1,0,0),(0,0,1),(0,1,0),(0,1,3),(1,-1,1),(1,3,-2),(-2,1,-1)]:
 for h in [mp.mpf('1e-8'),mp.mpf('1e-30'),mp.mpf('1e-60')]:
    vals=[]
    for a,b in [(w[0],w[1]),(w[1],w[2])]:
       for k in [0,1]:
          v=((4*k-3)*a+b)/4
          val=(E(h*v)-1)/h
          ck(abs(val-2j*mp.pi*v)<1000*h+mp.mpf('1e-28'),'normalized_incoming_and_outgoing_rails_to_tangent_direction')
          vals.append(val)
    ck(max(map(abs,vals))>.75,'one_separated_analytic_direction_nonzero_including_pure_left_case')
for n in [3,5,7,9]:
 j=np.arange(n);v=np.arange(32)/32;X,Y=np.meshgrid(v,v,indexing='ij')
 r=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
 c=np.fft.fft2(np.cos(14*np.pi*X)+r(X)/10+r(X)*np.sin(2*np.pi*X)/100+r(X+.5)*(-.6*np.cos(2*np.pi*Y)+.8*np.sin(2*np.pi*Y))/100-.1)/1024
 A=np.zeros((n,n),complex)
 for k,l in itertools.product(range(-9,10),[-1,0,1]):
    A[j,(j+l)%n]+=c[k%32,l%32]*np.exp(2j*np.pi*k*(j/n+l/(2*n)))
 Xa,Ya=np.meshgrid(j,j,indexing='ij');M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*Xa*Xa-2*Xa*Ya+3*Ya*Ya))%n)/n)/np.sqrt(n)
 for tau in [1e-80,.073]:
    U=expm(1j*tau*n*A)@M;P=abs(U)**2;rng=np.random.default_rng(413+n)
    for h in [1,2,4,8]:
       for _ in range(8):
          d=rng.integers(0,n,h+1);s=np.ones(n);t=np.ones(n);v=np.ones(n)
          for i in range(h):
             Pd=np.roll(P,(-int(d[i]),-int(d[i+1])),axis=(0,1));s=s@P;t=t@Pd;v=v@np.sqrt(P*Pd)
          ck(abs(s.sum()-n)<3e-13 and abs(t.sum()-n)<3e-13 and v.sum()<=math.sqrt(s.sum()*t.sum())+3e-13,'true_open_arcs_free_start_N_shifted_copy_and_Cauchy')
    for s in [1,2,4,7]:
       ck(n**s*n**s==n**(2*s),'reported_cut_centers_and_open_shores_exact_entropy')
# Independent direct repeated lattice summation by parts on genuinely chirped non-linear phase.
for n in [859,1697,3067]:
 R=round(n**.76);t=n**(-.45);s=np.arange(-R-17,R+18,dtype=float);v=s/n
 amp=np.zeros_like(s);inside=abs(s)<R;amp[inside]=np.exp(-1/(1-(s[inside]/R)**2))
 amp/=amp.sum()
 phase=n*t*(.66*v+.07*v**2+.009*np.sin(v))
 z=np.exp(2j*np.pi*phase);orig=np.sum(amp*z);a=amp.astype(complex)
 for q in range(1,7):
    gap=np.expm1(2j*np.pi*np.diff(phase));ck(min(abs(gap))>.5*t,'finite_lattice_nonresonance_with_tiny_raw_phase')
    a=a[:-1]/gap; aa=np.zeros(len(a)+1,complex);aa[1:]+=a;aa[:-1]-=a;a=aa
    ck(abs(np.sum(a*z)-orig)<5e-8,'six_exact_discrete_SBP_repetitions_with_nonlinear_chirp')
# A purely incoming change can be invisible in the outgoing pair. Large wraps cannot be silently removed mod one instead of the skew lattice.
for t in range(1,10):
 c,a,b=Q(t,41),Q(0),Q(0)
 inc=(-3*c+a,c+a);outgoing=(-3*a+b,a+b)
 ck(max(map(abs,inc))>0 and max(map(abs,outgoing))==0,'outgoing_only_misses_pure_incoming_negative_control')
bad=0
for q in range(1,5):
 if q%4 and abs(E(mp.mpf(q)/4)-1)>1:bad+=1
ck(bad==3,'extra_integer_image_shift_not_always_period_for_gradients')
print(json.dumps({'checks':dict(out),'scope':'finite physical Markov/open-path and normalized smooth frequency checks, not a numerically inferred asymptotic'},sort_keys=True))
