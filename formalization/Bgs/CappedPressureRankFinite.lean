import Lean

/-!
Finite rational/ordinal kernel only. This file does not formalize the native
semiclassical estimates, the Gibbs pressure, the construction of the frame,
the Hilbert-space exterior norm identities, or the main analytic theorem.

The central checked step is the arbitrary finite double-sum reindexing with
a shared column budget: the bound contains one factor m, not m times the
number of nonempty escape classes. The adjacent-coordinate identity applies
both to unitary middle-time telescoping and to trace-energy telescoping.
-/
namespace Bgs.CappedPressureRankFinite

/-- Finite rational total; labels need no order or equality operation. -/
def total (xs : List ι) (f : ι → Rat) : Rat := (xs.map f).sum

@[simp] theorem total_nil (f : ι → Rat) : total [] f = 0 := rfl
@[simp] theorem total_cons (x : ι) (xs : List ι) (f : ι → Rat) :
    total (x :: xs) f = f x + total xs f := rfl

theorem total_zero (xs : List ι) : total xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [ih, Rat.zero_add]

theorem total_add (xs : List ι) (f g : ι → Rat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => simp [Rat.zero_add]
  | cons x xs ih =>
    simp only [total_cons]
    rw [ih]
    grind

theorem total_mono (xs : List ι) (f g : ι → Rat)
    (h : ∀ i, f i ≤ g i) : total xs f ≤ total xs g := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [total_cons]
    have hx := h x
    grind

theorem total_swap (xs : List ι) (ys : List κ) (f : ι → κ → Rat) :
    total xs (fun x => total ys (f x)) =
    total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => simp [total_zero]
  | cons x xs ih =>
    simp only [total_cons]
    rw [total_add, ih]

/-- e(q,k) is the escaped contribution of common defect k at class q (zero
for k > q). The frame tail operator inequality gives the columnwise
hypothesis; no positivity assumption on separate signs is used algebraically. -/
theorem shared_column_budget (qs : List ι) (ks : List κ)
    (e : ι → κ → Rat) (budget : κ → Rat)
    (h : ∀ k, total qs (fun q => e q k) ≤ budget k) :
    total qs (fun q => total ks (e q)) ≤ total ks budget := by
  rw [total_swap]
  exact total_mono ks _ _ h

/-- The single clock factor appears outside the shared sum, and is not
repeated for the different first-exit dates. -/
theorem first_exit_scalar (qs : List ι) (ks : List κ)
    (e : ι → κ → Rat) (budget : κ → Rat) (d v b m loss : Rat)
    (hm : 0 ≤ m)
    (hcolumn : ∀ k, total qs (fun q => e q k) ≤ budget k)
    (henergy : total ks budget ≤ loss)
    (hframe : d ≤ v + 2*b + 2*m*total qs (fun q => total ks (e q))) :
    d ≤ v + 2*b + 2*m*loss := by
  have hc := shared_column_budget qs ks e budget hcolumn
  have htotal := Rat.le_trans hc henergy
  have hm' : 0 ≤ 2*m := by grind
  have hscaled := Rat.mul_le_mul_of_nonneg_left htotal hm'
  grind

/-- Absorption in the threshold corridor 2mε ≤ 1/4. -/
theorem absorb_quarter (d v b k : Rat) (hd : 0 ≤ d)
    (hk : k ≤ 1/4) (h : d ≤ v+2*b+k*d) : 3*d/4 ≤ v+2*b := by
  have hscaled := Rat.mul_le_mul_of_nonneg_right hk hd
  grind

def prefixSum (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => prefixSum f n + f n

/-- Common-prefix telescope in any single rational coordinate. -/
theorem shared_prefix (u defect : Nat → Rat)
    (h : ∀ j, u j = u (j+1) + defect j) (n : Nat) :
    u 0 = u n + prefixSum defect n := by
  induction n with
  | zero => simp [prefixSum, Rat.add_zero]
  | succ n ih =>
    simp only [prefixSum]
    have hh := h n
    grind

/-- A strictly super-half clock is available if 0 < D < 2; no quantitative
lower bound on the width or endpoint claim follows. -/
theorem strict_superhalf (D : Rat) (hp : 0 < D) (hs : D < 2) :
    1/2 < 1/D := by
  apply (Rat.lt_div_iff hp).2
  grind

/-- Margin used to absorb a polynomially weighted early-stop contribution. -/
theorem cap_margin (x : Rat) (hx : x < 1) :
    ∃ μ : Rat, 0 < μ ∧ x/2 < 1/2-μ := by
  refine ⟨(1-x)/4, ?_, ?_⟩ <;> grind

/-- Mixed blocks cost (cap + stop) on each side, not a pure-cap product. -/
theorem cap_stop_product (a e b f : Rat) :
    (a+e)*(b+f)=a*b+a*f+e*b+e*f := by grind

/-- For d = 2r the exterior-product loss hits exactly half the indices. -/
theorem half_exterior_count (r d : Nat) (hd : d=2*r) :
    2*(d-r)=d := by omega

#print axioms shared_column_budget
#print axioms first_exit_scalar
#print axioms absorb_quarter
#print axioms shared_prefix
#print axioms strict_superhalf
#print axioms cap_margin
#print axioms cap_stop_product
#print axioms half_exterior_count
end Bgs.CappedPressureRankFinite
