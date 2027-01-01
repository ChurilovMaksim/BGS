#!/usr/bin/env python3
"""Finite scalar normalization, clocks, density pin and Fourier checks only."""
import sys
if sys.flags.optimize:raise RuntimeError('Assertions required')
import mpmath as mp
import itertools,json
mp.mp.dps=70
checks=0;max_clock=mp.mpf('0');max_transform=mp.mpf('0');sharp=[]
for a,b in itertools.product((mp.mpf('.1'),mp.mpf('.8'),mp.mpf('2')), (mp.mpf('2.5'),mp.mpf('5'),mp.mpf('20'))):
 if b<=a:continue
 for xi in (mp.mpf('0'),mp.mpf('.17'),mp.mpf('2.4')):
  val=mp.quad(lambda v:mp.exp(-v*abs(xi)),[b-a,b+a])/(2*a)
  target=mp.exp(-b*abs(xi))*(mp.sinh(a*abs(xi))/(a*abs(xi)) if xi else 1)
  max_transform=max(max_transform,abs(val-target));assert abs(val-target)<mp.mpf('1e-60');checks+=1
 # Exact finite equispaced clock degree formula vs positive Fourier integral.
 D=(1-mp.exp(-2*a))**2*mp.exp(-2*b)/(1-mp.exp(-2*(a+b)))
 def Y(u):
  # Exact summation of log Poisson kernel using q_± on the clock.
  q1=mp.exp(-(b-a));q2=mp.exp(-(b+a))
  c=mp.cos(2*mp.pi*u)
  return 1+(mp.log(1-2*q2*c+q2*q2)-mp.log(1-2*q1*c+q1*q1))/(2*a)
 observed=mp.quad(lambda u:mp.exp(-2*a*Y(u)),[0,.25,.5,.75,1])-mp.exp(-2*a)
 max_clock=max(max_clock,abs(observed-D));assert abs(observed-D)<mp.mpf('1e-60');checks+=1
for theta in (mp.mpf('.4'),mp.mpf('1.2')):
 for n in (10,30,100):
  L=mp.mpf(n)+mp.mpf('.5');a=mp.mpf('.8');b=theta*L
  D=(1-mp.exp(-2*a))**2*mp.exp(-2*b)/(1-mp.exp(-2*(a+b)))
  sharp.append(float(mp.log(1/D)/ (2*L)));assert abs(mp.log(1/D)/(2*L)-theta)<mp.mpf('.1')
# Strict tangent inequality for concrete mixtures (including vacuum, means<=1).
rng=__import__('random').Random(20270101);mix=0
for a,b in ((mp.mpf('.1'),mp.mpf('.8')),(mp.mpf('.8'),mp.mpf('2.5'))):
 def Z(d):return (b*b*mp.exp(-2*a*d)-a*a*mp.exp(-2*b*d))/(b*b-a*a)
 for _ in range(120):
  ds=[mp.mpf(rng.random())*4 for j in range(4)]
  ws=[mp.mpf(rng.random()) for j in ds];w=sum(ws);ws=[x/w for x in ws]
  mean=sum(d*w for d,w in zip(ds,ws))
  ds=[d/max(mean,mp.mpf('1'))*(mp.mpf('.3')+mp.mpf('.7')*rng.random()) for d in ds]
  avg=sum(Z(d)*w for d,w in zip(ds,ws));assert avg>=Z(1);mix+=1
print(json.dumps(dict(status='PASS',scope='finite scalar checks; no native BGS proof',
  transform_clock_checks=checks,max_transform_absolute_error=float(max_transform),max_exact_clock_absolute_error=float(max_clock),
  density_mixture_checks=mix,sharp_log_rate_samples=sharp),indent=2,sort_keys=True))
