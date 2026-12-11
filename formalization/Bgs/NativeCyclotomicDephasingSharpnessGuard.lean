import Lean.Elab.Tactic.Omega
namespace Bgs.NativeCyclotomicDephasing
/-- The first Pell denominators in the square-root sharpness obstruction. -/
def pell : Nat → Int × Int
  | 0 => (1,1)
  | n+1 => let (p,q) := pell n; (p+2*q,p+q)
theorem pell_cases : (List.range 14).all (fun n =>
  let (p,q) := pell n
  decide (Int.natAbs (p^2-2*q^2)=1)) = true := by decide
/-- Balancing exponents: large-N part R^(r/2+d-1)/(X·tau^J)≤R^(-1)
uses the doubled integer exponent r+2d. -/
theorem power_balance (r d : Nat) (hd : 1≤d) : r+2*d-2+2=r+2*d := by omega
end Bgs.NativeCyclotomicDephasing
#print axioms Bgs.NativeCyclotomicDephasing.pell_cases
#print axioms Bgs.NativeCyclotomicDephasing.power_balance
