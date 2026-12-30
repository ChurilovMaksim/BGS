import numpy as np, math
s=.45

def kdirect(nodes,x,y):
    out=0.
    for j,a in enumerate(nodes):
        others=np.delete(nodes,j);P=np.poly1d(np.poly(others))/np.prod(a-others);f=P(x)
        for l in range(1,len(others)//2+1):f+=(-s/2)**l/math.factorial(l)*np.polyder(P,2*l)(x)
        out+=np.exp(-(y-a)**2/(2*s))/np.sqrt(2*np.pi*s)*f
    return out

checks=0;worst=0
for L in [10.,20.,40.,80.,160.,320.]:
 for near in [np.array([-1.9,-.2,1.3]),np.array([-.8,.1,.7,1.8])]:
  for far in [np.array([L+3,L+8,-L-4]),np.array([L+3,L+8,L+4,-L-9])]:
   full=np.r_[near,far]; Y=np.sum(far/(1+far*far));u=s*Y
   for x in [-.5,.1]:
    for y in [-.3,.3]:
     k0=kdirect(full,x,y);k1=np.exp(-Y*(x-y))*kdirect(near,x+u,y+u)
     budget=np.sum(1/(far*far));err=abs(k0-k1);worst=max(worst,err/budget)
     assert err<=3*budget+1e-10,(err,budget);checks+=1
print({'kernel_gauge_clip_cases':checks,'max_error_over_far_a_minus2':worst})
