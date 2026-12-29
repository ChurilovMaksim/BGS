import Lean

/-! Finite period-deletion and bin arithmetic only. The physical geometry,
positive weighted orbit counting, and signed asymptotic remain analytic. -/
namespace Bgs.NativeMultipleFixedPointInsertionsCompensationFinite

theorem retainedProperPeriod (d s t : Nat) (hs : 1 < s)
    (ht : 0 < t) (hd : d = s*t) : t < d := by
  rw [hd]
  have h := Nat.mul_lt_mul_of_pos_right hs ht
  simpa using h

theorem runLengthMarker (r : Nat) : r < r+1 := by omega

theorem deletionCount (m d k r : Nat) (hm : m = d+k*r) :
    m-k*r = d := by omega

theorem twoBinSquareIdentity (a b : Int) :
    (a-b)*(a-b) + (a+b)*(a+b) = 2*(a*a+b*b) := by
  simp [Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_comm]
  omega

theorem twoBinCauchy (a b : Int) :
    (a+b)*(a+b) ≤ 2*(a*a+b*b) := by
  have he := twoBinSquareIdentity a b
  have hn : 0 ≤ (a-b)*(a-b) := by
    by_cases h : 0 ≤ a-b
    · exact Int.mul_nonneg h h
    · have h' : a-b ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h' h'
  omega

theorem fourBinCauchy (a b c d : Int) :
    ((a+b)+(c+d))*((a+b)+(c+d)) ≤ 4*(a*a+b*b+c*c+d*d) := by
  have h1 := twoBinCauchy a b
  have h2 := twoBinCauchy c d
  have h3 := twoBinCauchy (a+b) (c+d)
  omega

theorem eightBinCauchy (a b c d e f g h : Int) :
    (((a+b)+(c+d))+((e+f)+(g+h)))*(((a+b)+(c+d))+((e+f)+(g+h))) ≤
      8*(a*a+b*b+c*c+d*d+e*e+f*f+g*g+h*h) := by
  have h1 := fourBinCauchy a b c d
  have h2 := fourBinCauchy e f g h
  have h3 := twoBinCauchy ((a+b)+(c+d)) ((e+f)+(g+h))
  omega

theorem orderedDistinct (q : Int) : q*(q-1) = q*q-q := by
  simp [Int.mul_sub]

end Bgs.NativeMultipleFixedPointInsertionsCompensationFinite
#print axioms Bgs.NativeMultipleFixedPointInsertionsCompensationFinite.retainedProperPeriod
#print axioms Bgs.NativeMultipleFixedPointInsertionsCompensationFinite.twoBinCauchy
#print axioms Bgs.NativeMultipleFixedPointInsertionsCompensationFinite.eightBinCauchy
#print axioms Bgs.NativeMultipleFixedPointInsertionsCompensationFinite.orderedDistinct
