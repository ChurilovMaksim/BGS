import Std

namespace SingleBallScoped

-- Only integer finite constituents, not the analytic moving-hole/FUP theorem.
theorem pairOmission (a b : Int) : 1 - (1-a)*(1-b) = a+b-a*b := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

theorem geometricDiameter (r dx dy : Int) (hr : 0 < r) (hx : dx < 9*r) (hy : dy < 9*r) : dx+dy < 20*r := by omega

theorem endpointPatch (e lo hi : Nat) (hl : lo ≤ e) (hh : hi ≤ e) : lo+hi ≤ 2*e := by omega

theorem clockNuclearOutside (m ell : Nat) (h : ell+1 < m) : ell < m-1 := by omega

theorem sameOrbitUnion (e bx byy : Nat) (h1 : bx ≤ e) (h2 : byy ≤ e) : bx+byy ≤ 2*e := by omega

#print axioms pairOmission
#print axioms geometricDiameter
#print axioms endpointPatch
#print axioms clockNuclearOutside
#print axioms sameOrbitUnion
end SingleBallScoped
