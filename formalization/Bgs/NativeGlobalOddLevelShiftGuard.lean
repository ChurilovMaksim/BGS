import Std

/-! Finite algebraic guards; neither the operator perturbation nor averaging theorem is formalized. -/

theorem evenShiftKeepsOdd (n ell : Int) (h : n % 2 = 1) :
    (n+2*ell)%2 = 1 := by omega

theorem levelActionDifference (n ell a b : Int) :
    (n+2*ell)*(b-a) = n*(b-a)+2*(ell*(b-a)) := by
  rw [Int.add_mul, Int.mul_assoc]

theorem evenDeckShift (n ell deck : Int) :
    ((n+2*ell)*deck)%2 = (n*deck)%2 := by
  rw [Int.add_mul, Int.mul_assoc]
  omega

theorem twoActionAliasesCleared (p q : Int) (_hp : 0 ≤ p) (h : p < q)
    (k : Int) (hk0 : 0 ≤ k) (hk1 : k ≤ 1) (he : 2*p = k*q) :
    p = 0 ∨ 2*p = q := by
  have hh : k=0 ∨ k=1 := by omega
  rcases hh with h0 | h1
  · rw [h0, Int.zero_mul] at he
    omega
  · rw [h1, Int.one_mul] at he
    exact Or.inr he

theorem squaredTentCenterSlopesCleared :
    (128 : Int) * (4*3-5*2) = 256 ∧
       -128 * (7*2-4*3) = -256 := by decide
