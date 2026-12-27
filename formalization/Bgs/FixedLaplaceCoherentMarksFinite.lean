import Std
import Std.Tactic

/-! Exact two-atom covariance arithmetic for the coherent-mark rate barrier.
This is not a formalization of Baire category, simultaneous recurrence,
Riemann-Lebesgue, Sine point processes, or the real analytic argument. -/
namespace Bgs.FixedLaplaceCoherentMarksFinite

theorem covarianceTwoAtom (a b c d : Int) :
  2 * (a*b+c*d) - (a+c)*(b+d) = (a-c)*(b-d) := by
  simp only [Int.mul_add, Int.add_mul, Int.sub_mul, Int.mul_sub]
  omega

theorem strictPositiveCoherent (a b c d : Int) (hac : c<a) (hbd : d<b) :
  (a+c)*(b+d) < 2*(a*b+c*d) := by
  have h1 : 0 < a-c := by omega
  have h2 : 0 < b-d := by omega
  have h3 := Int.mul_pos h1 h2
  rw [← covarianceTwoAtom a b c d] at h3
  omega

#print axioms covarianceTwoAtom
#print axioms strictPositiveCoherent
end Bgs.FixedLaplaceCoherentMarksFinite
