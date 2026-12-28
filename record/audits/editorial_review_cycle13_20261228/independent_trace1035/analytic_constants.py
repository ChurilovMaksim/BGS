#!/usr/bin/env python3
"""Independent exact arithmetic for TRACE1035 derivative, contraction and cusp margins.
Retain source structural derivative/implicit function identities, native chart and
actual F-F0 C^4 error <1e-55. No trigonometric or floating arithmetic.
"""
from fractions import Fraction as F
from math import comb
import json

def check(x,msg):
    if not x:raise ArithmeticError(msg)
err=F(1,10**55)
# Fourier absolute derivative sums, except dominant cos(7t) mode.
V={1:F(11,100),2:F(1,200),5:F(1,400),6:F(55,1000),8:F(55,1000),9:F(1,400)}
Vrem={k:sum(w*n**k for n,w in V.items()) for k in (2,3,4)}
check(Vrem[2]<F('5.9') and Vrem[3]<F('42.4'),'pure remainder bounds')
a={0:F(1,100),1:F(1,100),6:F(1,200),7:F(1,100),8:F(1,200)}
A=[sum(w*n**k for n,w in a.items()) for k in range(5)];check(A==list(map(F,('0.04','0.15','1','7.08','50.98'))),'a Fourier derivative bounds')
def R(k,l):
    return sum(comb(k,i)*A[k-i]*F(3,4)**i*F(1,4)**l for i in range(k+1))+sum(comb(l,i)*A[l-i]*F(3,4)**i*F(1,4)**k for i in range(l+1))
check(R(2,0)+err<F('1.3') and R(1,1)+err<F('.1'),'Hessian mixed perturbation')
check(R(3,0)+err<10 and R(2,1)+err<F('.4'),'third derivative perturbation')
check(F('308.7')+Vrem[3]+R(3,0)+err<362,'pure third')
check(F(9,10)*7**4+Vrem[4]+R(4,0)+err<2600 and max(R(3,1),R(2,2),R(1,3))+err<3,'fourth derivative caps')
# If |X|<=12, derive large third derivative via |cos| cap and Pythagorean identity.
coscap=F('19.2')/F('44.1');check(coscap<F('.436'),'cosine cap')
check((220+F('42.4')+10)**2<F('308.7')**2*(1-coscap**2),'large pure third on small diagonal')
D=F('308.7')
# Localization to nearest dominant inflection point: sin(7 radius) exceeds cos cap.
for rad,bound in ((F('.03'),F('7.2')),(F('.035'),F('7.325'))):
    t=7*rad;check(t-t**3/6>bound/F('44.1'),'small diagonal localizes to contraction box')
check(D*(1-F('.245')**2/2)-F('42.4')-10>220,'large pure third on whole cusp box')
rank_contr=(D*F('.21')**2/2+F('42.4')+10+F('.4'))/D;rank_step=F('7.2')/D
check(rank_contr<F('.2') and rank_step<F('.0234') and rank_step+rank_contr*F('.03')<F('.03'),'rank box contraction')
# Large diagonal determinant fold proof after dividing leading term by X² and bounding at X=12.
check((F('.012')+F('.12')*12+F('.362')/12)/12**2<220,'large diagonal transversality')
check(F('.4')/(220-F('.4'))<F('.002'),'C derivative in X,Y coordinates')
# Cubic root existence, exclusion outside .8..1.3, derivative >400 with monotone bound for r>=.8.
lo,hi=F('.8'),F('1.3');cross=F('.4')
check(362*lo**3+3*cross*(lo**2+lo)<220,'cubic small magnitude excluded')
check(220*hi**3-3*cross*(hi**2+hi)>362,'cubic large magnitude excluded')
check(3*220*lo**2-6*cross*lo-3*cross>400,'cubic derivative lower')
check(6*220*lo-6*cross>0,'cubic derivative bound monotone')
ru=(2600*hi**3+9*hi**2+9*hi+3)/400
rv=(3*hi**3+9*hi**2+9*hi+2600)/400
check(max(ru,rv)<15,'implicit r derivatives')
# Weighted row-sum derivatives of each C/r,Cr term across both coordinates.
quotient_der=F('.4')/lo+F('.1')*15/lo**2
product_der=F('.4')*hi+F('.1')*15
check(quotient_der<F('2.85') and product_der<F('2.85'),'mixed implicit derivatives')
cusp_contr=(D*F('.245')**2/2+F('42.4')+10+F('.4')+2*max(quotient_der,product_der))/D;cusp_step=(F('7.2')+F('.1')/lo)/D
check(cusp_contr<F('.23') and cusp_step<F('.024') and cusp_step+cusp_contr*F('.035')<F('.035'),'cusp box contraction')
check(220*lo**2-2*cross*hi-cross>139,'cubic mixed derivative lower')
check(3*139**2/F('.125')>460000,'nonzero reduced fourth leading term')
check(2600*(hi**4+1)+3*(4*hi**3+6*hi**2+4*hi)<11000,'reduced fourth remainder')
# Error transfer from computed trial points with source residual thresholds.
rank_dist=F(1,10**9)/(D*(1-F('.2')));cusp_dist=F(1,10**8)/(D*(1-F('.23')))
check(rank_dist<F(1,10**11) and F(77,10**8)-2*cross*rank_dist-err>F(7,10**7),'rank root nonzero cross Hessian')
check(F('44.1')+F('5.9')+F('1.3')+F('.1')<60,'gradient row sum cap')
check(cusp_dist<F(5,10**11) and 60*cusp_dist+err<F(1,10**8),'actual image interval pad')
print(json.dumps({'status':'PASS','V_remainder':{str(k):str(v) for k,v in Vrem.items()},'a_derivative_bounds':list(map(str,A)),'R_derivative_bounds':{str((k,l)):str(R(k,l)) for k,l in ((2,0),(1,1),(3,0),(2,1),(4,0),(3,1),(2,2),(1,3))},'rank_contraction':str(rank_contr),'cusp_contraction':str(cusp_contr),'rank_center_step':str(rank_step),'cusp_center_step':str(cusp_step),'rank_root_displacement':str(rank_dist),'cusp_root_displacement':str(cusp_dist),'scope':'exact arithmetic of source derivative and contraction bounds given analytic mixed chart, phase-error bound and structural identities'},indent=2))
