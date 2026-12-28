import Lean

/-! Exact finite ingredients only: clock centering, polynomial splitting,
and squared geometric pressure scales. No asymptotic or probability
assertion is formalized. -/
namespace Bgs.NativePressureDiskResonanceFinite

/-- Scalar centered cross-product expansion before complex polarization. -/
theorem centerProduct (n a b s t : Rat) :
    (n*a-s)*(n*b-t)=n*n*a*b-n*a*t-n*b*s+s*t := by grind

def poly (z : Rat) : List Rat → Rat
  | [] => 0
  | a::s => a+z*poly z s

/-- Exact tail factor at the pressure cutoff, without dropping a clock. -/
theorem polyAppend (z : Rat) (a b : List Rat) :
    poly z (a++b)=poly z a+z^a.length*poly z b := by
  induction a with
  | nil => simp [poly] <;> grind
  | cons h t ih =>
    simp [poly,ih,Rat.pow_succ]
    grind

/-- The factor 4 r^2 is the ratio of adjacent squared coherent
clock terms in the rational pressure example. -/
theorem geometricStep (r : Rat) (k : Nat) :
    (4 : Rat)^(k+1)*r^(2*(k+1)) = (4*r*r)*(4^k*r^(2*k)) := by
  rw [Rat.pow_succ]
  have h : 2*(k+1)=2*k+1+1 := by omega
  rw [h,Rat.pow_succ,Rat.pow_succ]
  grind

theorem coherentLower (s q l : Nat) (h : s<q) :
    q*l+s < q*(l+1) := by
  rw [Nat.mul_succ]
  omega

end Bgs.NativePressureDiskResonanceFinite
