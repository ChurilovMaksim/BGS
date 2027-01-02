import Std
namespace LowMixedWindingFinite
abbrev Mat := Int × Int × Int × Int
def mul (A B : Mat) : Mat :=
  let (a,b,c,d) := A; let (e,f,g,h) := B
  (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def subI (A : Mat) : Mat := let (a,b,c,d) := A; (a-1,b,c,d-1)
def pow (A : Mat) : Nat → Mat
  | 0 => (1,0,0,1)
  | n+1 => mul (pow A n) A
def det (A : Mat) : Int := let (a,b,c,d) := A; a*d-b*c
def S : Mat := (3,4,2,3)
def Si : Mat := (3,-4,-2,3)
def balanced (d : Nat) : Bool :=
  let A := subI (pow S d)
  let B := mul A (pow Si (d/2))
  decide (det A = det B ∧ mul B (pow S (d/2)) = A)
theorem finite_balance : (List.range 10).all (fun k => balanced (k+1)) = true := by decide
#print axioms finite_balance
end LowMixedWindingFinite
