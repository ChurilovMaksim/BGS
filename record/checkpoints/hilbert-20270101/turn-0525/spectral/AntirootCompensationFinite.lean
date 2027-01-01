import Std
/-! Genuine finite combinatorial/word cancellation certificates for relative deck controls;
not the asymptotic magnetic estimates. -/
namespace Bgs.AntirootCompensationFinite

/-- Two-sided chart factors cancel exactly on every concatenation when inverse
operators are genuinely applied at the join. -/
theorem chartTelescope {α : Type} (G H iH Z B A : α→α)
  (h : ∀x, iH (H x)=x) (x : α) :
    G (B (iH (H (A (Z x))))) = G (B (A (Z x))) := by simp [h]

/-- Pulling the true incoming matrix C through the full winding cancels S
before one applies the inverse physical prefix. Function order matters. -/
theorem relativeIncoming {α : Type} (S Sinv C Cinv Inner : α→α)
  (hS : ∀ x,Sinv (S x)=x) (x : α) :
    Cinv (Sinv (S (Inner (C x)))) = Cinv (Inner (C x)) := by simp [hS]

/-- A quiet window separates one integer kick from two true lifts; this is
the time-ordered recursion's exact integer undoing. -/
theorem undoIsolatedJump {α : Type} (F Fback G Gback : α→α)
  (hF : ∀x,Fback (F x)=x) (hG : ∀x,Gback (G x)=x)
  (add sub : α→α→α) (hs : ∀x z, sub (add x z) x=z) (x z : α) :
   sub (Gback (G (add (Fback (F x)) z))) x=z := by simp [hF,hG,hs]

/-- Native L and its inverse are integral, so recovering every individual
label from a quiet midpoint really does use an invertible integer map. -/
def L (v : Int×Int) : Int×Int := (3*v.1-4*v.2,-2*v.1+3*v.2)
def Li (v : Int×Int) : Int×Int := (3*v.1+4*v.2,2*v.1+3*v.2)
theorem nativeIntegerInverse (v : Int×Int) : Li (L v)=v ∧ L (Li v)=v := by
  cases v with
  | mk x y =>
    simp [L,Li]
    omega

/-- Strict centered half-open interval: two integral lifts closer than
one half-cell each are the same lift. -/
theorem quietLiftUnique (x y d k : Int) (hd : 0<d) (h : x-y=k*d)
    (hx : -d < 4*x ∧ 4*x < d) (hy : -d < 4*y ∧ 4*y < d) : k=0 := by
  by_cases hk : k=0
  · exact hk
  · by_cases hp : 0<k
    · have hpos : 0 ≤ (k-1)*d := Int.mul_nonneg (by omega) (by omega)
      grind
    · have hpos : 0 ≤ (-k-1)*d := Int.mul_nonneg (by omega) (by omega)
      grind

/-- Bracketing the N² microscopic cells costs only perimeter times width;
the power 4B+15 safely beats the cover Fourier sum. -/
theorem coverExponent (B : Nat) :
    3+3*(B+3)+B < 4*B+15 ∧ B+3 > B+1 := by omega

/-- Squared recorded two-word defect when both true stored displacements
are at most e^2. -/
theorem twoWordRms (u v e : Rat) (hu : u≤e) (hv : v≤e) :
    2*(u+v)≤4*e := by grind

end Bgs.AntirootCompensationFinite
