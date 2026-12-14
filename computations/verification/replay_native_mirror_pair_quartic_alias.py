"""Finite 220-digit check of the actual fixed-point jet; not a trace asymptotic."""
import mpmath as mp
mp.mp.dps=220
A=-mp.mpf('78.424')*mp.pi**2
B=mp.mpf('3.92')*mp.pi**3
D=mp.mpf('.064')*mp.pi**3
t=mp.mpf('1e-80')/(2*mp.pi)
d=mp.mpf('1.5')-2*A*t
H=mp.matrix([[d if i==j else -mp.mpf('.25') if abs(i-j)==1 else 0 for j in range(4)] for i in range(4)])
J=mp.lu_solve(H,mp.matrix([mp.mpf('.25'),0,0,mp.mpf('.25')]))
J=[mp.mpf(1)]+list(J)+[mp.mpf(1)]
c=D*t/4
b=t*(B-3*D/4)+D*A*t*t
r=mp.matrix([6*b*J[i]**2+2*c*(2*J[i]*J[i-1]+J[i+1]**2) for i in range(1,5)])
K=mp.lu_solve(H,r)
R=mp.matrix([[1,0],[0,1],[0,1],[1,0]])
Ka=R*mp.lu_solve(R.T*H*R,R.T*r)
W=Ka-K
coef=(W.T*H*W)[0]/8
if not (K[0]-K[3]<0 and K[1]-K[2]<0 and coef>0):
    raise ArithmeticError("quartic")
print("fixed physical quartic alias PASS", mp.nstr(K[0]-K[3],12), mp.nstr(K[1]-K[2],12), mp.nstr(coef,12))
