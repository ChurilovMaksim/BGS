import Lean.Elab.Tactic.Omega

namespace Bgs.NativeProtectedMixedTrace

/-- Integer-pair ring used only for the flat cyclotomic four-phase and coefficient guards. -/
abbrev G := Int × Int
def one : G := (1,0)
def mul (x y : G) : G := (x.1*y.1-x.2*y.2,x.1*y.2+x.2*y.1)
def sub (x y : G) : G := (x.1-y.1,x.2-y.2)
def pow (x : G) : Nat → G
  | 0 => one
  | k+1 => mul x (pow x k)

/-- Coefficients of [x(1-w²)]^q, including arbitrary q rather than a finite field sample. -/
def flat (x : G) : Nat → Nat → G
  | 0, 0 => one
  | 0, _+1 => (0,0)
  | n+1, 0 => mul x (flat x n 0)
  | n+1, 1 => mul x (flat x n 1)
  | n+1, k+2 => mul x (sub (flat x n (k+2)) (flat x n k))

theorem constant_term (x : G) (q : Nat) : flat x q 0 = pow x q := by
  induction q with
  | zero => rfl
  | succ n ih => change mul x (flat x n 0) = mul x (pow x n); rw [ih]

/-- Exact angular support of products of the three protected factors (in native tenth units). -/
def exps : List Int := [9,-11,-1]
theorem exponents : (exps.flatMap (fun x => exps.map (fun y => x-y))).all
  (fun h => [-20,-10,0,10,20].contains h) = true := by decide

theorem stability_first_order :
  48612+49788 = (98400:Nat) ∧ 3*98400=32*(9225:Nat) ∧
  2*6150+9225 = (21525:Nat) := by decide

/-- Clearing denominators: q·(1.2e-34)/(1-q·1.2e-34)<6e-14 up to q≤10^22/22. -/
theorem uniform_relative_margin :
  (10:Nat)^22*12*(10^14+6)<6*22*10^35 := by decide
end Bgs.NativeProtectedMixedTrace
#print axioms Bgs.NativeProtectedMixedTrace.constant_term
#print axioms Bgs.NativeProtectedMixedTrace.exponents
#print axioms Bgs.NativeProtectedMixedTrace.stability_first_order
#print axioms Bgs.NativeProtectedMixedTrace.uniform_relative_margin
