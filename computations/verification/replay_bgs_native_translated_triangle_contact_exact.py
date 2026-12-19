"""Exact controls for translated triangle constants and support."""
from fractions import Fraction as F
def require(v,label):
    if not v:raise RuntimeError(label)
L,W,a=20,5,F(1,2000)
cap=2*L+F(4,3)*W
rotation_lo=F(L*W,2)*(1-a*(L+W)/2)*F(99,100)
require(cap==F(140,3),'phase cap')
require(rotation_lo==F(49_190_625,1_000_000),'rotation lower')
require(rotation_lo>cap,'strict gap')
mu=F(7,4);require(F(L-W,1)/(1+mu)==F(60,11),'physical lower endpoint')
print('phase cap <= 140/3')
print('rotation lower > 49.190625')
print('physical m/N >= 60/11 - o(1)')
