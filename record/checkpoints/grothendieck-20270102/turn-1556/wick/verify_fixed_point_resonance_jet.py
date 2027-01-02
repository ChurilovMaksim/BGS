import json
from fractions import Fraction as F
A0=F(14**4,24)+(-F(14**4,12)-196)/10+(196+F(4,3))*F(3,5)/100
A1=-F(14**4,24)-(196+F(4,3))/10+(F(14**4,12)+196)*F(3,5)/100
B0=4*F(6,5)/100
B1=196*F(6,5)/100
rows=[(A0,B0),(A1,B1)]
if rows != [(F(473294,375),F(6,125)),(F(-200002,125),F(294,125))]:raise ValueError(rows)
c=[3*A-B/2 for A,B in rows]
if c[0]<1000 or c[1]>-1000:raise ValueError(c)
# π>3, |κ'|=|c|π³ > 27000. Verify slack in actual τ remainder.
tau=F(1,10**80)
if 2*10**75*tau*tau>=1000*27*tau:raise ValueError('remainder')
# finite adverse alternate sign wrong half shift changes exact quartic coefficient
badA0=F(14**4,24)+(-F(14**4,12)-196)/10+(F(14**4,12)+196)*F(3,5)/100
if badA0==A0:raise ValueError('half shift undetected')
print(json.dumps(dict(A=[str(A) for A,B in rows],B=[str(B) for A,B in rows],resonant_pi4=[str(x) for x in c],checked='fixed quartic and strict Taylor margin'),indent=2))
