/- Exact finite arithmetic of the relative physical Taylor and central
Green tariffs. No claim to formalize the complex semiclassical theorem. -/
import Std
namespace Bgs.AdaptiveRelativeBlochAperture

theorem relativeCapAbsorb : 2*12*10^64 < (10:Nat)^69 := by decide
theorem windowExponent : (10^63+9)*(10^63-1) > (10^63+7)*(10:Nat)^63 := by decide
theorem adaptiveTailTariff : 10*6000*(3*10^7 +16*10^80)<(10:Nat)^87 := by decide
theorem liftedJump (l M L : Nat) (h : l≤10^7*M+L) :
  9*l≤10^11*M+9*L := by omega

/-- Uniform finite comparison after normalization by a positive supersolution:
an additive forcing C and a half-contraction permit the 2C replay bound. -/
theorem finiteSupersolution (a C : Nat) (h : 2*a≤2*C+a) : a≤2*C := by omega

def applyLinear (rows : List Nat) (x : Nat) : Nat := (rows.map (fun r => r*x)).sum
theorem exactScaledRow (rows : List Nat) (x : Nat) :
    applyLinear rows x = rows.sum*x := by
  induction rows with
  | nil => simp [applyLinear]
  | cons a r ih => simp [applyLinear, Nat.add_mul, ←ih]

/-- Adaptive truncation uses the centered residue, not the unwrapped lift. -/
theorem sameResidueCut (N a h : Nat) :
    (a+N*h)%N = a%N := by
  simp [Nat.add_mod]

end Bgs.AdaptiveRelativeBlochAperture
