import Std
import Std.Tactic

/-! Narrow exact arithmetic: partial matching factorial ratio with cleared
integer denominators and concrete exponent example. No polar, Schatten,
native transfer, or moderate-deviation formalization is claimed. -/
namespace Bgs.HeisenbergRelativeTraceFinite

/-- Write c=choose(r,d), a=d!, b=(r-d)!, f=r!, q=(r)_d.
The defining identities c*a*b=f and c*a=q imply the exact cleared ratio
(c² b)/f=q/a² used in the trace-weight sum. -/
theorem factorialRatioCleared (c a b f q : Nat)
    (hf : c*a*b=f) (hq : c*a=q) : (c*c*b)*(a*a)=q*f := by
  calc
    (c*c*b)*(a*a) = (c*a)*(c*a*b) := by ac_rfl
    _ = q*f := by rw [hf, hq]

/-- γ=1/9<1/8; X can be polylog in the relative trace theorem. -/
theorem relativeDegreeMargin : 2*4<9 := by decide

#print axioms factorialRatioCleared
#print axioms relativeDegreeMargin
end Bgs.HeisenbergRelativeTraceFinite
