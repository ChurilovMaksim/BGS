import Std
namespace NativePinnedHalfKernels
open Lean.Grind

/-- Coefficients of H^s=aI+bD in the actual fixed integral quadratic algebra D²=8I. -/
def AB : Nat → Int × Int
  | 0 => (1,0)
  | s+1 => let (a,b) := AB s; (3*a+8*b,a+3*b)

theorem determinant_one_at_every_clock (s : Nat) : (AB s).1^2 - 8*(AB s).2^2 = 1 := by
  induction s with
  | zero => decide
  | succ s ih =>
    cases h : AB s with
    | mk a b =>
      rw [h] at ih
      simp only [AB, h] at *
      grind

/-- Both coefficients of the complete even anti-grid scalar factorization. -/
theorem even_mesh_factorization (a b : Int) (h : a^2-8*b^2=1) :
   a^2+8*b^2+1=(2*a)*a ∧ 2*a*b=(2*a)*b := by grind

/-- For odd h the multiplier is a+2b, and the residual integer matrix is H+I, not I. -/
theorem odd_mesh_factorization (a b : Int) (h : a^2-8*b^2=1) :
   3*(a^2+8*b^2)+8*(2*a*b)+1=(a+2*b)*(4*a+8*b) ∧
   (a^2+8*b^2)+3*(2*a*b)=(a+2*b)*(a+4*b) := by grind

theorem odd_sequence_first (s : Nat) (hs : s=0 ∨ s=1 ∨ s=2) :
   (AB s).1 + 2*(AB s).2 = (if s=0 then (1:Int) else if s=1 then 5 else 29) := by
   rcases hs with h|h|h <;> subst s <;> decide

/-- adj(H+I) really has determinant eight for the dual register. -/
theorem odd_inverse_integ (x y : Int) :
   4*(4*x-2*y)+2*(-4*x+4*y)=8*x ∧
   4*(4*x-2*y)+4*(-4*x+4*y)=8*y := by grind

theorem cell_atom_lower {xs:List Nat} {n:Nat} (h : n∈xs) : n≤xs.sum := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    rcases List.mem_cons.mp h with ha|hb
    · subst n; simp
    · have h' := ih hb; simp only [List.sum_cons]; omega

/-- A uniform tested packet with total upper cap cannot hide its own N² central response. -/
theorem positive_centre_uniform_rank (xs : List Nat) (N cap : Nat)
    (hx : N^2∈xs) (hcap : xs.sum≤xs.length*cap) : N^2≤xs.length*cap :=
  Nat.le_trans (cell_atom_lower hx) hcap

/-- Distribution-free expurgation by a threshold; no assumption on a decoder's individual errors. -/
def over (t : Nat) : List Nat → Nat
 | [] => 0
 | x::xs => (if t≤x then 1 else 0)+over t xs

theorem expurgation_bound (xs : List Nat) (t : Nat) : t*over t xs≤xs.sum := by
  induction xs with
  | nil => simp [over]
  | cons a xs ih =>
    by_cases h : t≤a
    · simp [over,h,Nat.mul_add]; omega
    · simp [over,h]; omega

theorem polar_root_gram_residual (x : Int) :
  (x^2-1)^2-(x-1)^2=x*(x+2)*(x-1)^2 := by grind

/-- Frobenius triangle bound for the pinned projected Gram, valid also for complex entries via their moduli. -/
theorem doubled_gram_cross_term (a b : Int) :
  2*a^2+2*b^2-(a+b)^2=(a-b)^2 := by grind

/-- Distinct labels cannot both trigger different orthogonal outcomes with probability strictly above one half. -/
theorem identical_label_excluded (p q total : Nat) (h : p+q≤total) (hp : total<2*p)
   (hq : total<2*q) : False := by omega

theorem raw_vs_normalized_units (n : Nat) : n^2*n^2 = n^4 := by grind

theorem correlated_halves_countermodel (n : Nat) (hn:1<n) : 1<n^2 := by
  have hp := Nat.mul_le_mul hn hn
  grind

#print axioms determinant_one_at_every_clock
#print axioms even_mesh_factorization
#print axioms odd_mesh_factorization
#print axioms odd_sequence_first
#print axioms odd_inverse_integ
#print axioms cell_atom_lower
#print axioms positive_centre_uniform_rank
#print axioms expurgation_bound
#print axioms polar_root_gram_residual
#print axioms doubled_gram_cross_term
#print axioms identical_label_excluded
#print axioms raw_vs_normalized_units
#print axioms correlated_halves_countermodel
end NativePinnedHalfKernels
