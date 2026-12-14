import Lean

namespace Bgs.RoughPositivePacket

abbrev Q2 := Int × Int
def add (x y : Q2) : Q2 := (x.1+y.1,x.2+y.2)
def mul (x y : Q2) : Q2 := (x.1*y.1+2*x.2*y.2,x.1*y.2+x.2*y.1)
def sc (r : Int) (x : Q2) : Q2 := (r*x.1,r*x.2)
def lam : Q2 := (3,2)
def w1 : Q2 := (2,0)
def w2 : Q2 := (0,1)

/-- Exact positive Pell-field identities used for the weighted Weyl seminorm. -/
theorem perron :
    add (sc 3 w1) (sc 4 w2) = mul lam w1 ∧
    add (sc 2 w1) (sc 3 w2) = mul lam w2 := by decide

/-- Symplectic bilinearity: the quadratic seam's defect is purely mixed. -/
def skew (u v : Q2) : Int := u.1*v.2-u.2*v.1
theorem seam_cross (a b c d u v x y : Int) :
    skew (add (a,b) (c,d)) (add (u,v) (x,y)) -
       skew (a,b) (u,v) - skew (c,d) (x,y) =
       skew (a,b) (x,y) + skew (c,d) (u,v) := by
  simp [add, skew]
  grind

/-- Cleared complex two-label Bernoulli covariance: diagonal variances remain,
    while the mixed term is exactly the product of means. -/
theorem bernoulli_covariance (p q scale e f u v : Int) :
    p*(scale-q)*(e*e+f*f) + (scale-p)*q*(u*u+v*v) +
      p*q*((e+u)*(e+u)+(f+v)*(f+v)) -
      ((p*e+q*u)*(p*e+q*u)+(p*f+q*v)*(p*f+q*v)) =
    p*(scale-p)*(e*e+f*f) + q*(scale-q)*(u*u+v*v) := by grind

end Bgs.RoughPositivePacket
