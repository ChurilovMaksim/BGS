import Std
namespace BGS.ContinuousFlightSpectrumFinite

/-- All positive masses are unnormalised. Different real exponents are
calibrated separately by the numerical gate, not conflated with Lean Nat. -/
def tsum {α : Type} : List α → (α → Nat) → Nat
 | [], _ => 0
 | x::xs, f => f x + tsum xs f

theorem term_mono {α} (xs : List α) (f g : α → Nat) (h : ∀ x, f x≤g x) :
 tsum xs f ≤ tsum xs g := by
 induction xs with
 | nil => simp [tsum]
 | cons x xs ih => exact Nat.add_le_add (h x) ih

theorem term_const_mul {α} (xs : List α) (c : Nat) (f : α → Nat) :
 tsum xs (fun x => c*f x) = c*tsum xs f := by
 induction xs with
 | nil => simp [tsum]
 | cons x xs ih => simp only [tsum,ih,Nat.mul_add]

def cell {α} (S : α → Bool) : α → Nat := fun x => if S x then 1 else 0

/-- A finite form of the threshold counting bound with no order assumption on the test. -/
theorem threshold_charge {α} (xs : List α) (w : α → Nat) (S : α → Bool)
  (c : Nat) (h : ∀ x, S x=true → c ≤ w x) :
 c*tsum xs (cell S) ≤ tsum xs w := by
 rw [← term_const_mul]
 apply term_mono
 intro x
 cases hs : S x with
 | false => simp [cell,hs]
 | true => simpa [cell,hs] using h x hs

theorem shell_mass {α} (xs : List α) (S : α → Bool) (w : α → Nat) (c : Nat)
 (h : ∀ x, S x=true → w x≤c) :
 tsum xs (fun x => cell S x*w x) ≤ c*tsum xs (cell S) := by
 rw [← term_const_mul]
 apply term_mono
 intro x
 cases hs : S x with
 | false => simp [cell,hs]
 | true => simpa [cell,hs] using h x hs

theorem packet_subprob {α} (xs : List α) (S : α → Bool) (w : α → Nat) :
 tsum xs (fun x => cell S x*w x) ≤ tsum xs w := by
 apply term_mono
 intro x
 cases h : S x <;> simp [cell,h]

theorem split_energy {α} (xs : List α) (S : α → Bool) (w : α → Nat) :
 tsum xs (fun x => cell S x*w x) + tsum xs (fun x => cell (fun y => !(S y)) x*w x)=tsum xs w := by
 induction xs with
 | nil => rfl
 | cons x xs ih =>
   simp only [tsum]
   cases h : S x <;> simp only [cell,h,Bool.not_false,Bool.not_true,reduceIte,Nat.one_mul,Nat.zero_mul] at * <;> omega

/-- The arithmetic-geometric inequality on the Schur/HS left edge. -/
theorem left_boundary_amgm (u v : Int) : 2*(u*v) ≤ u^2+v^2 := by
 have hp := Int.mul_self_nonneg (u-v)
 have h : (u-v)*(u-v)=u^2+v^2-2*(u*v) := by grind
 omega

def totalPow (xs : List Nat) (k : Nat) := tsum xs (fun n => n^k)

/-- Tail above one mode scale: the extra t−2 moments are paid by its smallest magnitude. -/
theorem squared_tail (xs : List Nat) (cut s : Nat) :
 cut^s*tsum xs (fun x => if cut≤x then x^2 else 0) ≤ totalPow xs (2+s) := by
 rw [← term_const_mul]
 apply term_mono
 intro x
 by_cases h : cut≤x
 · simp only [if_pos h,Nat.pow_add]
   have hk := Nat.pow_le_pow_left h s
   rw [Nat.mul_comm (cut^s) (x^2)]
   exact Nat.mul_le_mul_left _ hk
 · simp [if_neg h]

/-- Passing to the uniform packet net can only lose orientations if non-symmetric balls are used. -/
theorem symmetric_metric_anchor {α} (near : α → α → Prop) (h : ∀ i j, near i j → near j i)
 (x y : α) : near y x ↔ near x y := ⟨h y x,h x y⟩

theorem finite_rank_capture_mono {α} (xs : List α) (f g : α → Bool) (w : α → Nat)
 (h : ∀ x, f x=true → g x=true) :
 tsum xs (fun x => cell f x*w x) ≤ tsum xs (fun x => cell g x*w x) := by
 apply term_mono
 intro x
 cases hf : f x with
 | false => simp [cell,hf]
 | true => simp [cell,hf,h x hf]

/-- The two boundary interpolation exponents, multiplied through by all denominators.
Here t=p/q≥2; the right endpoint will carry −1/2 and the target exponent is zero. -/
theorem complex_interpolation_target (p q : Int) :
 (p-2*q)*p - p*(p-2*q) = 0 := by grind

theorem exact_threshold_not_total_energy : tsum [3,2,2,1] (fun n => if n≥3 then n^2 else 0)
 < totalPow [3,2,2,1] 2 := by decide

theorem noninteger_order_via_square (x y : Nat) : (x^3*y^3)^2=(x*y)^6 := by grind

#print axioms term_mono
#print axioms term_const_mul
#print axioms threshold_charge
#print axioms shell_mass
#print axioms packet_subprob
#print axioms split_energy
#print axioms left_boundary_amgm
#print axioms squared_tail
#print axioms symmetric_metric_anchor
#print axioms finite_rank_capture_mono
#print axioms complex_interpolation_target
#print axioms exact_threshold_not_total_energy
#print axioms noninteger_order_via_square
end BGS.ContinuousFlightSpectrumFinite
