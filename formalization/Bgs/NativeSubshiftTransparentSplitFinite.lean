import Std
/-! Exact chronological and combinatorial kernels for the subshift dichotomy.
The stopped FUP, infinite graph transforms, asymptotic near-unitarity, physical
W6 transfer and analytic bounds are not claimed as formalized. -/
namespace Bgs.NativeSubshiftTransparentSplit

/-- Chronological product of maps from date s through the following k steps. -/
def run {V : Type} (F : Nat → V → V) (s : Nat) : Nat → V → V
  | 0 => id
  | k+1 => fun x => F (s+k) (run F s k x)

/-- A time-varying exact invariant graph intertwines products without any
commutativity assumption; chronological endpoint is s+k. -/
theorem run_intertwines {U V : Type} (A : Nat → U → U) (B : Nat → V → V)
    (J : Nat → U → V) (hj : ∀ t x, B t (J t x) = J (t+1) (A t x))
    (s k : Nat) (x : U) : run B s k (J s x) = J (s+k) (run A s k x) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [run]
    rw [ih, hj]
    rfl

/-- Bounded-distance loss dates give a true discrete packing. We count all
sites, not only the located active witness. -/
def hits (f : Nat → Bool) (s : Nat) : Nat → Nat
 | 0 => 0
 | k+1 => hits f s k + (if f (s+k) then 1 else 0)

theorem hits_append (f : Nat → Bool) (s n k : Nat) :
    hits f s (n+k) = hits f s n + hits f (s+n) k := by
  induction k with
  | zero => simp [hits]
  | succ k ih =>
    change hits f s (n+k) + (if f (s+(n+k)) then 1 else 0) = hits f s n + (hits f (s+n) k + (if f ((s+n)+k) then 1 else 0))
    rw [ih, Nat.add_assoc s n k, Nat.add_assoc]

theorem syndetic_count_aligned (f : Nat → Bool) (s D k : Nat)
    (h : ∀ j, 1 ≤ hits f (s+j*D) D) : k ≤ hits f s (k*D) := by
  induction k with
  | zero => simp [hits]
  | succ k ih =>
    rw [Nat.succ_mul, hits_append]
    exact Nat.add_le_add ih (h k)

/-- Uninspected endpoints cannot reduce the number of completed periods. -/
theorem syndetic_count_remainder (f : Nat → Bool) (s D k r : Nat)
    (h : ∀ j, 1 ≤ hits f (s+j*D) D) : k ≤ hits f s (k*D+r) := by
  rw [hits_append]
  exact Nat.le_trans (syndetic_count_aligned f s D k h) (Nat.le_add_right _ _)

/-- Genuine scalar first shear at one date. -/
theorem center_shear (a b c d t u g x y : Int)
    (h₁ : g = a + b*t) (h₂ : u*g = c + d*t) :
    a*x+b*(t*x+y)=g*x+b*y ∧ c*x+d*(t*x+y)=u*(g*x+b*y)+(d-u*b)*y := by
  constructor <;> grind

/-- Genuine scalar second shear at one date. -/
theorem stable_shear (g b s x u v : Int) (h : g*x+b=u*s) :
   g*(x*v)+b*v=u*(s*v) := by grind

/-- Strict numerical graph transform margins in rational arithmetic after
clearing denominators: image .051, forward .40902, backward .40902. -/
theorem graph_transform_margins :
    51 < (100 : Nat) ∧ 401*102 < (42000 : Nat) ∧
    401*102 < (100000 : Nat) ∧ 1020*100 < (200 : Nat)*(1000-410) := by decide

/-- Different surviving output columns cannot coincide already modulo q:
the rephased Fourier exponent of column j is r*q*j+j. -/
theorem row_column_mod (q r j : Nat) (hj : j < q) :
    (r*q*j+j) % q=j := by
  have hh : r*q*j = q*(r*j) := by ac_rfl
  rw [hh, Nat.mul_add_mod, Nat.mod_eq_of_lt hj]

theorem distinct_rephased_columns (q r j k : Nat) (hj : j<q) (hk : k<q)
    (hjk : j ≠ k) : (r*q*j+j) % q ≠ (r*q*k+k) % q := by
  rw [row_column_mod q r j hj, row_column_mod q r k hk]
  exact hjk

/-- A polynomial prefactor in the joint-norm word bound does not multiply
at each composition; this scalar kernel only expresses exponential powers. -/
theorem powered_gain (a b m n : Nat) : (a*b)^(m+n) = (a*b)^m * (a*b)^n :=
    Nat.pow_add _ _ _

#print axioms run_intertwines
#print axioms hits_append
#print axioms syndetic_count_aligned
#print axioms syndetic_count_remainder
#print axioms center_shear
#print axioms stable_shear
#print axioms graph_transform_margins
#print axioms row_column_mod
#print axioms distinct_rephased_columns
#print axioms powered_gain
end Bgs.NativeSubshiftTransparentSplit
