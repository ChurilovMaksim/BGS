if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
"""Uniform finite range/rounding and box-closure proof for all 93 B1 interval parameters."""
import json,math,pathlib
from flint import arb,ctx
ctx.prec=160
P=pathlib.Path(__file__).resolve().parent
intervals=json.load(open(P/'b1_intervals.json'));assert len(intervals)==93
lam=3+2*arb(2).sqrt();lf=3+2*math.sqrt(2);dlam=abs(lam-arb(lf));u=arb(2)**-53;deg=40*(1+2+5+6+8+9)
# p,q in all meshed lattice states and in their candidate transitions; source n support <=degree
maxp=maxq=0;minclosure=arb(100);minbox=arb(100)
for a,b in intervals:
 R1=min(20,8+round(b/4))*4*math.sqrt(2);x2=min(50,25+round(b/2));R=lf*(R1+2*x2)*(1+1e-12)+1
 Pm=math.ceil(R/(4*math.sqrt(2)))+2;Qm=math.ceil(R*(1+1/(4*math.sqrt(2)*lf)))+2
 maxp=max(maxp,Pm,Qm);maxq=max(maxq,Qm,6*Qm+Pm+3+deg)
 # rectangle exceeds exact N<=R bound by >=1 integer unit.
 pmgap=arb(Pm)-arb(R)/(4*arb(2).sqrt())
 qmgap=arb(Qm)-arb(R)*(1+1/(4*arb(2).sqrt()*lam))
 assert pmgap>1 and qmgap>1;minbox=min(minbox,pmgap,qmgap,key=lambda z:float(z.lower()))
 # if exact N(s)>R-2e-9 and |n-a|<x2, all next states strictly beyond R1+margin.
 closure=(arb(R)-arb('2e-9'))/lam-2*x2-arb(R1)
 assert closure>arb('.16');minclosure=min(minclosure,closure,key=lambda z:float(z.lower()))
# lambda approximation and one operation rounding each, p,q exact integers <2^53.
p=arb(maxp);q=arb(maxq)
# errors for fl(p/lf), fl(p*lf) vs exact corresponding quantities.
eD=p*dlam/(lam*arb(lf))+u*p/arb(lf)
eM=p*dlam+u*p*arb(lf)
eU=eD+u*(q+p/arb(lf)+eD)
eT=eM+u*(q+p*arb(lf)+eM)
# abs exact; norm summation and N±1e-9 enclosure endpoints additional rounding.
absN=q*2+p*(lam+1/lam)+eU+eT
eN=eU+eT+u*absN
enderr=u*(absN+arb('1e-9'))
assert eN+enderr < arb('1e-10')
print('global max |p|, |q|',maxp,maxq,'lambda abs error',dlam.upper())
print('uniform N rounding incl endpoints upper', (eN+enderr).upper(),'<<1e-9')
print('rectangle integer gap',minbox.lower(),'small-letter next-state gap beyond R1',minclosure.lower())
