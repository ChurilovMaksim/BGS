import Lean.Elab.Tactic.Omega
namespace Bgs.HyperbolicWeylEscape

/-- Entire safe native box, both signs of a one-step T transport: the true
integer images, not merely their residues, remain in the centered grid. -/
theorem nativeNoWrap (x y : Int) (hx₁ : -2260 ≤ x) (hx₂ : x ≤ 2260)
    (hy₁ : -2260 ≤ y) (hy₂ : y ≤ 2260) :
    (-32767 ≤ 3*x+2*y ∧ 3*x+2*y ≤ 32767) ∧
    (-32767 ≤ 4*x+3*y ∧ 4*x+3*y ≤ 32767) ∧
    (-32767 ≤ 3*x-2*y ∧ 3*x-2*y ≤ 32767) ∧
    (-32767 ≤ -4*x+3*y ∧ -4*x+3*y ≤ 32767) := by omega

def forward (v : Int × Int) : Int × Int := (3*v.1+2*v.2,4*v.1+3*v.2)
def backward (v : Int × Int) : Int × Int := (3*v.1-2*v.2,-4*v.1+3*v.2)
def it (F : Int × Int → Int × Int) : Nat → Int × Int → Int × Int
| 0, v => v
| n+1, v => F (it F n v)
theorem twoSignsLeave :
    it forward 4 (1,0) = (577,816) ∧ it forward 5 (1,0) = (3363,4756) ∧
    it backward 4 (1,-1) = (985,-1393) ∧ it backward 5 (1,-1) = (5741,-8119) := by decide
theorem oldRadiusNotUsed : let K : Nat := 10^18; let N : Nat := 10^30+1
    K < N ∧ K^2 > N ∧ N/(6000*10^9) > 10^12 := by decide
/-- Algebra behind the balanced powers: (N^(−2/3))^(3/2)=N^(−1) at N=t³. -/
theorem endpointBalance (t : Nat) : (t^2)^3 = (t^3)^2 := by
  rw [← Nat.pow_mul, ← Nat.pow_mul]
end Bgs.HyperbolicWeylEscape
#print axioms Bgs.HyperbolicWeylEscape.nativeNoWrap
#print axioms Bgs.HyperbolicWeylEscape.twoSignsLeave
#print axioms Bgs.HyperbolicWeylEscape.oldRadiusNotUsed
#print axioms Bgs.HyperbolicWeylEscape.endpointBalance
