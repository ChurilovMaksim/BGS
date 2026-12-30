import Lean

/-! Finite algebra in the conditional Jensen inverse construction. The Poletsky,
Herglotz and limiting analyses are not axioms of these statements. -/
namespace Bgs.NativeConditionalJensenRealizationFinite

def rs (x : Nat → Rat) : Nat → Rat
  | 0 => 0
  | k+1 => rs x k + x k

theorem finiteSummationByParts (d k : Nat → Rat) (n : Nat) :
    rs (fun j => (d (j+1) - d j) * k j) n +
    rs (fun j => d (j+1) * (k (j+1) - k j)) n =
    d n * k n - d 0 * k 0 := by
  induction n with
  | zero => simp only [rs]; grind
  | succ n ih =>
    simp only [rs]
    grind

theorem exactDiscrepancyIdentity (d k : Nat → Rat) (n : Nat)
    (hl : d 0 = 0) (hr : d n = 0) :
    rs (fun j => (d (j+1)-d j)*k j) n =
      -rs (fun j => d (j+1)*(k (j+1)-k j)) n := by
  have q := finiteSummationByParts d k n
  rw [hl,hr] at q
  grind

/-- A positive integer carrier above every envelope frequency cannot introduce
a zero or a negative mode into any strictly positive analytic frequency. -/
theorem carrierStrict (w m h b : Int) (wid : 0 ≤ m) (lower : -m ≤ w)
    (big : m < h) (freq : 0 < b) : 0 < w + h*b := by
  have z : 0 ≤ h*(b-1) := Int.mul_nonneg (by omega) (by omega)
  grind

/-- Integer scaled midpoint count: exactly the half-bin band, without assuming
the total spectral size is divisible by the number of cells. -/
theorem midpointBand (j u n : Int) (hlo : (2*j-1)*n ≤ 2*u)
    (hhi : 2*u ≤ (2*j+1)*n) : -n ≤ 2*(j*n-u) ∧ 2*(j*n-u) ≤ n := by
  constructor <;> grind

/-- Reflected negative Fourier coefficient creates exactly this real-part defect. -/
def cadd (u v : Int × Int) : Int × Int := (u.1+v.1,u.2+v.2)

theorem conjugateLeakage (x y : Int) : cadd (x,y) (x,-y) = (2*x,0) := by
  apply Prod.ext <;> simp [cadd] <;> omega

/-- Two high-height values suffice for uniqueness of a real affine ambiguity. -/
theorem affinePinned (a b : Rat) (h1 : a+b=0) (h2 : 2*a+b=0) : a=0 ∧ b=0 := by
  grind

end Bgs.NativeConditionalJensenRealizationFinite
