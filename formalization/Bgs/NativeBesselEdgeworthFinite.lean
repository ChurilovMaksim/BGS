import Lean

/-! Finite algebraic kernels for the dispersion barrier and first centered
integer-mean Edgeworth correction, not the asymptotic Fourier inversion. -/
namespace Bgs.NativeBesselEdgeworthFinite

theorem barrierSlack (a v : Rat) (h : 0 < a) (hv : v = a*a+a/2) :
    0 < v - (a/2)*(2*a+1/2) := by grind

theorem sparseFirst (z : Rat) (h : 24*z=3*1-5*1*1) : 12*z = -1 := by grind

theorem denseFirst (z : Rat) (h : 24*z=3*(1/4)-5*(1/2)*(1/2)) :
    24*(2*z) = -1 := by grind

def total : List (Nat×Nat) → Nat
 | [] => 0
 | (j,n)::xs => (j+2)*n + total xs
def weight : List (Nat×Nat) → Nat
 | [] => 0
 | (j,n)::xs => j*n + weight xs
def count : List (Nat×Nat) → Nat
 | [] => 0
 | (_,n)::xs => n + count xs

theorem hermiteParityLift (xs : List (Nat×Nat)) :
 total xs = weight xs + 2*count xs := by
 induction xs with
 | nil => simp [total,weight,count]
 | cons x xs ih =>
   rcases x with ⟨j,n⟩
   simp only [total,weight,count]
   grind
#print axioms barrierSlack
#print axioms denseFirst
#print axioms hermiteParityLift
end Bgs.NativeBesselEdgeworthFinite
