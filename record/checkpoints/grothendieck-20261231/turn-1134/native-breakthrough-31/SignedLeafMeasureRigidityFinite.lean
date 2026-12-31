import Lean

-- Algebraic/finite guards only; no actual structural-dynamical theorem formalized.
theorem anchor_lattice_generation (t : Int) (a b : Int) (h7 : 7*t=a) (h2 : 2*t=b) :
  t=a-3*b := by omega

theorem maximal_weight_matching (p q1 q2 q3 L : Int) (hp : 0 < p) (hL : 3 < L)
    (h1 : L*q1 ≤ p) (h2 : L*q2 ≤ p) (h3 : L*q3 ≤ p) (hs : p ≤ q1+q2+q3) : False := by
  have hL0 : 0 ≤ L := by omega
  have hprod := Int.mul_le_mul_of_nonneg_left hs hL0
  have hsum : L*(q1+q2+q3)=L*q1+L*q2+L*q3 := by grind
  have hcoef : 0 < L-3 := by omega
  have hmul := Int.mul_pos hcoef hp
  have hdiff : (L-3)*p=L*p-3*p := by grind
  omega

theorem same_sign_match_remainder (p x y : Int) (hyp : p+x=p+y) : x=y := by omega

theorem structural_pair_subtraction (a b c d : Int) (h : a+b=c+d) (hpair : a=c) : b=d := by omega

theorem reflected_compose_shift (x b c : Int) : b-(c-x)=x+b-c := by omega

theorem nonzero_slope_sign_guard (a b p q : Int) (hp : 0 < p) (hq : 0 < q)
    (hab : a*b*p*q>0) : a*b>0 := by
  by_cases h : a*b>0
  · exact h
  · have h1 : a*b ≤ 0 := by omega
    have h2 := Int.mul_nonpos_of_nonpos_of_nonneg h1 (Int.le_of_lt hp)
    have h3 := Int.mul_nonpos_of_nonpos_of_nonneg h2 (Int.le_of_lt hq)
    omega

#print axioms anchor_lattice_generation
#print axioms maximal_weight_matching
#print axioms same_sign_match_remainder
#print axioms structural_pair_subtraction
#print axioms reflected_compose_shift
#print axioms nonzero_slope_sign_guard
