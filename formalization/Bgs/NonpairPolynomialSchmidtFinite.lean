import Std
/-! Narrow scalar and counting constituents of signed-route Schmidt variance.
This does not formalize the matrix concentration or native semiclassical limit. -/
namespace NonpairPolynomialSchmidt
set_option maxHeartbeats 0
set_option maxRecDepth 20000

def oddMoment : Nat → Nat
  | 0 => 1
  | p+1 => (2*p+1)*oddMoment p

theorem gaussianFiniteMomentBound :
  (List.range 41).all (fun p => decide (oddMoment p ≤ (2*p)^p)) = true := by decide

theorem routeVarianceScalar (m h v bound : Nat) (hm : m≤h) (hv : v≤bound) :
  m*v ≤ h*bound := Nat.mul_le_mul hm hv

theorem scalarCauchyTwoIdentity (a b : Int) :
  2*(a*a+b*b)-(a+b)*(a+b) = (a-b)*(a-b) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul]
  omega

theorem scalarCauchyTwo (a b : Int) : (a+b)*(a+b) ≤ 2*(a*a+b*b) := by
  have h := scalarCauchyTwoIdentity a b
  have hn : 0 ≤ (a-b)*(a-b) := by
    by_cases h : 0 ≤ a-b
    · exact Int.mul_nonneg h h
    · have h' : a-b ≤ 0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h' h'
  omega

theorem terminalCount (a b d H : Nat) (h1 : a*H≤d) (h2 : b*H≤d) :
  (a+b)*H ≤ 2*d := by simp only [Nat.add_mul]; omega

#print axioms gaussianFiniteMomentBound
#print axioms routeVarianceScalar
#print axioms scalarCauchyTwoIdentity
#print axioms scalarCauchyTwo
#print axioms terminalCount
end NonpairPolynomialSchmidt
