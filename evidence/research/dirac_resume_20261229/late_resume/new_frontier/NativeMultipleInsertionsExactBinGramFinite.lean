import Lean

/-! Exact finite rank-one opposite-bin and cancellation arithmetic for real and
imaginary coordinates, and cyclic gap translation. Analytic phase-measure,
local amplitude and physical Gram convergence are not formalized. -/
namespace Bgs.NativeMultipleInsertionsExactBinGramFinite

def gramRe (u v : Int × Int) : Int := u.1*v.1 + u.2*v.2
def gramIm (u v : Int × Int) : Int := u.2*v.1 - u.1*v.2
def neg (u : Int × Int) : Int × Int := (-u.1,-u.2)

theorem oppositeBinRe (u : Int × Int) :
    gramRe u (neg u) = -(gramRe u u) := by
  simp [gramRe, neg, Int.mul_neg, Int.neg_add]

theorem oppositeBinIm (u : Int × Int) : gramIm u (neg u) = 0 := by
  simp [gramIm, neg, Int.mul_neg, Int.mul_comm]

theorem diagonalNonnegative (u : Int × Int) : 0 ≤ gramRe u u := by
  have h1 : 0 ≤ u.1*u.1 := by
    by_cases h : 0 ≤ u.1
    · exact Int.mul_nonneg h h
    · have h' : u.1 ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h' h'
  have h2 : 0 ≤ u.2*u.2 := by
    by_cases h : 0 ≤ u.2
    · exact Int.mul_nonneg h h
    · have h' : u.2 ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h' h'
  simp [gramRe]
  omega

theorem eightOppositeSum (a b c d : Int) :
    a+b+c+d+(-a)+(-b)+(-c)+(-d)=0 := by omega

theorem gapTranslation (a b c g : Int) :
    (a-g)+(b-g)+(c-g)=a+b+c-3*g := by omega

end Bgs.NativeMultipleInsertionsExactBinGramFinite
#print axioms Bgs.NativeMultipleInsertionsExactBinGramFinite.oppositeBinRe
#print axioms Bgs.NativeMultipleInsertionsExactBinGramFinite.diagonalNonnegative
#print axioms Bgs.NativeMultipleInsertionsExactBinGramFinite.eightOppositeSum
