import Std
-- Exact inclusion-exclusion coefficient per ordered triple of labels.
theorem distinctCoefficient (i j k : Nat) :
    (if i ≠ j ∧ i ≠ k ∧ j ≠ k then (1 : Int) else 0)
     = 1 - (if i = j then 1 else 0)
         - (if i = k then 1 else 0)
         - (if j = k then 1 else 0)
         + 2 * (if i = j ∧ i = k then 1 else 0) := by
  by_cases hij : i = j
  · subst j
    by_cases hik : i = k
    · subst k
      simp
    · simp [hik]
  · by_cases hik : i = k
    · subst k
      have hji : j ≠ i := Ne.symm hij
      simp [hij,hji]
    · by_cases hjk : j = k
      · simp [hik,hjk]
      · simp [hij,hik,hjk]
-- Exact signed third difference numerator.
theorem cubicDifference (x y z : Int) :
  (1-x)*(1-y)*(1-z) = 1-x-y-z+x*y+x*z+y*z-x*y*z := by grind
-- Finite-rank determinant lemma's scalar coefficient.
theorem clarkLinear (a b : Int) :
  2+(1-a)*(b-1) = 1+a+b-a*b := by grind
#print axioms distinctCoefficient
#print axioms cubicDifference
#print axioms clarkLinear
