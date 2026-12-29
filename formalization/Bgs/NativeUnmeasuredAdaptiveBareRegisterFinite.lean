import Lean

/-! Finite algebraic kernels for unmeasured bare-register collision escape.
This certifies the scalar arithmetic of the proof; it does not formalize free
Haar convergence, spectral calculus, polynomial equidistribution or BGS. -/
namespace Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite

-- The zero-depth reference space has one basis vector, and level n+1
-- adds eight copies of a cycle of length 5*41^n.
def squareRank : Nat → Nat
  | 0 => 1
  | n+1 => squareRank n + 336 * 41^n

theorem squareRank_exact (n : Nat) : 5 * squareRank n + 37 = 42 * 41^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    simp only [squareRank, Nat.pow_succ]
    omega

-- Eight added to every multiplicity in a stretched tooth register.
theorem per_tooth_increment (d : Nat) : (d+8)*(d+8)=d*d+16*d+64 := by grind

-- Inclusion-exclusion for free projections as centered alternating words.
theorem free_quartic_expansion (p q : Rat) :
  p*p*q*q + p*p*(q-q*q) + q*q*(p-p*p) = p*p*q + p*q*q - p*p*q*q := by grind

-- In C_j*C_k two and only two zero-edge cases survive; after clearing
-- the denominators the aggregate on j*k coarse atoms is j+k-1.
theorem equal_coarse_numerator (j : Nat) (hj : 0<j) : j+j-1+1=2*j := by omega

theorem scalar_refinement (x y : Rat) (h : 0≤x*y) : x*x+y*y ≤ (x+y)*(x+y) := by grind

-- Exact centered quadratic identity behind the finite list bound
-- (sum_i a_i)^2 <= (#i) sum_i a_i^2 on an adaptive mask.
def mass : List Rat → Rat
 | [] => 0
 | x::xs => x + mass xs

def squares : List Rat → Rat
 | [] => 0
 | x::xs => x*x + squares xs

def card : List Rat → Rat
 | [] => 0
 | _::xs => 1 + card xs

def dev (t : Rat) : List Rat → Rat
 | [] => 0
 | x::xs => (x-t)*(x-t) + dev t xs

theorem dev_id (xs : List Rat) (t : Rat) :
 dev t xs = squares xs - 2*t*(mass xs) + card xs*t*t := by
  induction xs with
  | nil => simp only [dev, mass, squares, card]; grind
  | cons x xs ih => simp only [dev, mass, squares, card, ih]; grind

theorem dev_positive (xs : List Rat) (t : Rat) : 0 ≤ dev t xs := by
  induction xs with
  | nil => simp [dev]
  | cons x xs ih =>
     have h0 : 0 ≤ (x-t)*(x-t) := by
       by_cases h : 0 ≤ x-t
       · exact Rat.mul_nonneg h h
       · have hn : 0 ≤ t-x := by grind
         have hp := Rat.mul_nonneg hn hn
         grind
     simpa only [dev] using Rat.add_nonneg h0 ih

theorem bare_diagonal_value : (42:Nat)*8*5 = 112*(5*3) := by decide

theorem bare_four_revival_floor : (35648:Nat)>21*1681 := by decide

theorem interleaved_cell_budget (d q : Nat) : q*(d*d)=(q*d)*d := by grind

end Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.squareRank_exact
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.per_tooth_increment
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.free_quartic_expansion
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.equal_coarse_numerator
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.scalar_refinement
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.dev_id
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.dev_positive
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.bare_diagonal_value
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.bare_four_revival_floor
#print axioms Bgs.NativeUnmeasuredAdaptiveBareRegisterFinite.interleaved_cell_budget
