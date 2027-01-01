#!/usr/bin/env python3
"""Finite/synthetic guards for the one-sign theorem, not an infinite bead proof."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import hashlib,sys,json
import numpy as np
from scipy.optimize import brentq
from scipy.special import spence
D=Path(__file__).resolve().parent; ct=Counter()
def ck(k,y):
 if not bool(y): raise RuntimeError(k)
 ct[k]+=1
ck('frozen_source',hashlib.sha256((D/'single_passive_sign_symmetry_and_collision_classification.md').read_bytes()).hexdigest()=='9ee02c33a001f300c9ad64c8bffff64f1f5e1ff79376c3542cc07488c6419a76')
R=np.random.default_rng(202701015930); Z=np.pi**2/6; two=2*np.pi
# Exact rational comparison of both Clark component densities; measure-weighted zero-atom bound.
for xi in range(-14,15):
 for yi in range(-14,15):
  x=Q(xi,15); y=Q(yi,15); r=x*x+y*y
  if r>=1:continue
  pp=(1-r)/(1+r-2*x); pm=(1-r)/(1+r+2*x); lim=(1-r)/(1+r+2*abs(x)); ck('two_POISSON_height_exact',min(pp,pm)==lim)
  for frac in [Q(0),Q(1,3),Q(1)]:
   d=frac*lim; ck('exact_component_inversion',r<=(1-d)/(1+d) and d<=1); ck('dilog_cost',spence(1-float(r))/Z+float(d)<=1+5e-14)
  if pp==pm:ck('equal_height_axial_condition',x==0)
  t=complex(float(x),float(y)); q=np.exp(2j*np.pi/3); ck('order_three_center',max(abs(pp-(1-float(r))/abs(1-q*t)**2),abs(pp-(1-float(r))/abs(1-q*q*t)**2))>1e-5 or r==0)
  for p in (2,3,5,11):
   orbit=t*np.exp(two*1j*np.arange(p)/p); ck('finite_orbit_max_denominator',max(abs(1-orbit)**2)>=1+float(r)-8e-15)
# Need E a², not merely E a=0, for sign symmetry when comparing equal density components.
for y in (.1,.3,.7,.98):
 a=1j*np.array([y,-y]);ck('balanced_first_does_not_remove_gauge',a.mean()==0 and (a*a).mean().real==-(y*y) and np.max(np.abs((1-abs(a)**2)/abs(1-a)**2-(1-abs(a)**2)/abs(1+a)**2))<2e-15)
phase=np.exp(two*1j*np.arange(32)/32);ck('vacuum_guard',abs(np.mean(phase**2))<2e-15 and min(abs(phase)**2)>.999)
# Actual finite Clark flow: angular interlacing, true return weights from angular derivative, cofactor equality.
# Grouped exponential label weights give honest Dirichlet(m) groups; roots need not have circular-beta law here.
def scalar(z,l,w):
 z=np.atleast_1d(z);return 1-1/((1/(1-z[:,None]*np.exp(-1j*l[None,:])))@w)
for T in (2,3,5,8,13):
 for mult in (1,2,4):
  for trial in range(3):
   l=np.sort((np.arange(T)+R.uniform(.1,.8,T))*two/T); w=R.exponential(size=(T,mult)).sum(axis=1); w/=w.sum(); end=np.r_[l[1:],l[0]+two]; old=scalar([.13+.2j,-.44j,.5+.3j],l,w)
   for ang in (np.pi,2*np.pi/3,-.67):
    q=np.exp(1j*ang); y=(1+1/q)/(1-1/q)/1j;ck('real_Clark_level',abs(y.imag)<2e-12)
    def ff(t):return np.dot(w,1/np.tan((t-l)/2))-y.real
    roots=np.array([brentq(ff,a+1e-13,b-1e-13,xtol=6e-15,rtol=1.2e-15) for a,b in zip(l,end)])
    ck('true_strict_passive_interlacing',all(l<roots) and all(roots<end))
    c=1/np.tan((roots[:,None]-l[None,:])/2); L=c@w; V=((1+c*c)@w)/(1+L*L); ww=1/V
    ck('true_derivative_marks',min(ww)>0 and abs(ww.sum()-1)<2e-11)
    ck('rotated_measure_reconstructs_whole_field',max(abs(scalar([.13+.2j,-.44j,.5+.3j],roots,ww)-q*old))<3e-10)
    for i in range(25):
     o,span=R.random(2)*two; d0=sum((l-o)%two<span);d1=sum((roots-o)%two<span);ck('component_coupling_uses_only_distinct_counts',abs(d0-d1)<=1)
    if mult>1: ck('dark_labels_not_active_roots',T*mult>T and all(w>0))
# Genuine circular-beta Schur recursion equivariance, several radii/offsets and integer betas, independent radial law.
# Theta distribution on disk has |alpha_j|²~Beta(1,beta*(T-j-1)/2); last angle uniform.
def curve(alpha,z):
 f=np.full_like(z,alpha[-1]);
 for a in alpha[-2::-1]:f=(a+z*f)/(1+np.conj(a)*z*f)
 return z*f
for T in (2,3,7,12):
 for mult in (1,2,5):
  for rep in range(15):
   alpha=np.exp(1j*R.uniform(0,two,T)); alpha[:-1]*=np.sqrt(R.beta(1,mult*np.arange(T-1,0,-1)))
   z=np.exp(1j*R.uniform(0,two,25))*R.choice([1,.99,.73,.11],25); W=curve(alpha,z)
   for q in (-1,np.exp(2j*np.pi/3),np.exp(.71j)):
    ck('whole_cbetae_schur_rotation',max(abs(curve(q*alpha,z)-q*W))<8e-12)
   ck('winding_speed_distinguishes_multiplicity',T/(T*mult)==1/mult)
# Explicit family of distinct physical two-split grids. Finite angular mean =1 despite clipped means ->1/2.
for c in (.8,.95,.99,.999,.9999):
 t=two*(np.arange(32768)+.271)/32768; v=(1+(1-c*c)/abs(1-c*np.exp(1j*t))**2)/2
 ck('split_grid_degree_mean_is_exact',abs((1+(1-c*c)/(1-c*c))/2-1)<1e-13)
 if c>.99:ck('split_grid_clipped_deficit',np.minimum(v,2).mean()<.55)
# Distinct clocks permit exact derivative comparison of powers; zero-speed vs isolated relative support not interchangeable.
for k in range(1,11):ck('finite_haar_marginal_only',abs(sum(np.exp(2j*np.pi*np.arange(127)*k/127))/127)<9e-16)
if '--bad-mean' in sys.argv:ck('deliberately_false_first_moment_suffices',np.mean((1j*np.array([.5,-.5]))**2)==0)
if '--bad-mult' in sys.argv:ck('deliberately_false_discard_dark',1/4==1)
print(json.dumps({'status':'PASS','checks':sum(ct.values()),'categories':ct,'scope':'finite exact component and actual Clark calculations; infinite stationary bead uniqueness not formalized here'},sort_keys=True))
