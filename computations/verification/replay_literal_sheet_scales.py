#!/usr/bin/env python3
"""Actual literal action through its certified second time jet on huge native grids; empirical diagnostics, not dense diagonalization or an onset bound."""
import random,json,cmath,math
import mpmath as mp
from replay_four_sheet_coordinate_exact import ck
def run(N,samples=3072):
 mp.mp.dps=145;lng=len(str(N))-1;rng=random.Random(13711+lng);t=mp.mpf(10)**-80;q2=2*mp.pi;N1=N*t;N2=N*t*t;ch=[0j]*5;mom=[0]*4
 for _ in range(samples):
  j=rng.randrange(N);k=rng.randrange(N);x=mp.mpf(j)/N;y=mp.mpf(k)/N;c=mp.cospi(2*x);s=mp.sinpi(2*x);c7=mp.cospi(14*x);s7=mp.sinpi(14*x);rq=(1-c7)*(1+c);dr=7*s7*(1+c)-(1-c7)*s
  # derivatives below are divided by 2 pi
  V=c7+rq*(mp.mpf(1)/10+s/100)-mp.mpf(1)/10;Vq=-7*s7+dr*(mp.mpf(1)/10+s/100)+rq*c/100
  B=(1+c7)*(1-c)/100;Bq=(-7*s7*(1-c)+(1+c7)*s)/100
  p=(y-3*x)/4;cp=mp.cospi(2*p);sp=mp.sinpi(2*p);ph=[]
  for r in range(4):
   co=(-3*cp+4*sp)/5; dp=(3*sp+4*cp)/5;F=(V+B*co)/q2;Hp=B*dp;Hq=Vq+Bq*co;H=Hp*(Hq-mp.mpf(3)/4*Hp)/2
   kr=k+N*r;v=(-3*j*j+2*j*kr-3*kr*kr)%(8*N);turn=mp.frac(mp.mpf(v)/(8*N)+N1*F+N2*H);ph.append(cmath.exp(2j*math.pi*float(turn)));cp,sp=-sp,cp
  pe=ph[0]*ph[2]*(ph[1]*ph[3]).conjugate();chars=[ph[0],ph[0]*ph[1].conjugate(),pe,pe**2,ph[0]*ph[3]]
  for n,a in enumerate(chars):ch[n]+=a
  I=abs(sum(ph)/2)**2
  for n in range(4):mom[n]+=I**(n+1)
 ch=[a/samples for a in ch];mom=[v/samples for v in mom];ck(abs(mom[0]-1)<.15 and abs(mom[1]-1.75)<.26,'literal truncated-action empirical first/second intensities, not a proof of expectations');ck(abs(ch[0])<.13 and abs(ch[1])<.13,'generic sampled characters')
 if lng==101:ck(abs(ch[3]+1)<1e-12,'literal doubled alternating branch relation coherent below second threshold')
 if lng==172:ck(max(abs(q) for q in ch)<.13,'sampled doubled parity decoheres beyond true second scale')
 E=(N*2*mp.mpf('1e-11')*(t/mp.mpf('1e-12'))**3);return dict(N='10^'+str(lng)+'+1',samples=samples,decimal_precision=mp.mp.dps,uniform_HJ_phase_truncation_error_in_turns=mp.nstr(E,6),sample_character_means=[[round(z.real,8),round(z.imag,8)] for z in ch],sample_equal_amplitude_intensity_moments=[round(z,8) for z in mom])
if __name__=='__main__':print(json.dumps(dict(scope='Deterministic-seed uniform sampling of the literal four native HJ phases at two astronomically different N. Exact bare phases reduced modulo 8N; genuine action Taylor tail bounded. Amplitudes set to 1/2 (uniform O(10^-73) correction). These are not dense U matrices and cannot resolve the 10^-162 fourth-moment offset.',character_order=['sheet0','sheet0/sheet1','alternating','doubled alternating','sheet0*sheet3'],data=[run(10**101+1),run(10**172+1)]),indent=2))
