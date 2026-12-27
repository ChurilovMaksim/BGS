import Lean

/-!
Finite algebraic control for the hard-to-smooth/capped pressure plateau:
small congruences, endpoint recursion (without a forward invariant
assumption on both coordinates), positive spectral cutoff budgets and
the finite positive-moment rank split. This does not formalize the genuine
wave propagation, Gibbs pressures, Schatten calculus or Rényi limits.
-/
namespace Bgs.PolynomialSingularPlateauFinite

/-- Coordinatewise alias exclusion in a strictly small ordinary lift. -/
theorem small_lift (a b n : Int) (hdiv : n ∣ a-b)
    (hsmall : (a-b).natAbs < n.natAbs) : a=b := by
  have hh := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hdiv hsmall
  omega

/-- Forward control of one coordinate from the left endpoint and backward
control of the other from the right endpoint confines the entire path. -/
theorem two_ended_path (s u : Nat → Rat) (a : Rat) (n : Nat)
    (hs : s 0 ≤ a) (hu : u n ≤ a)
    (forward : ∀ j, j<n → s j≤a → s (j+1)≤a)
    (backward : ∀ j, j<n → u (j+1)≤a → u j≤a) :
    ∀ j, j≤n → s j≤a ∧ u j≤a := by
  have left : ∀ k, k≤n → s k≤a := by
    intro k
    induction k with
    | zero => intro _; exact hs
    | succ k ih =>
      intro hk
      exact forward k (by omega) (ih (by omega))
  have right : ∀ k, k≤n → u (n-k)≤a := by
    intro k
    induction k with
    | zero => intro _; simpa using hu
    | succ k ih =>
      intro hk
      apply backward (n-(k+1)) (by omega)
      have eq : n-(k+1)+1=n-k := by omega
      rw [eq]
      exact ih (by omega)
  intro j hj
  refine ⟨left j hj, ?_⟩
  have hh := right (n-j) (by omega)
  have eq : n-(n-j)=j := by omega
  rwa [eq] at hh

/-- Leading and missed spectral components of a positive [0,1] effect. -/
theorem cutoff_miss (t w : Rat) (h : t ≤ 1/2) (hw : 0 ≤ w) :
    w ≤ 2*(1-t)*w := by
  have h' : (1:Rat) ≤ 2*(1-t) := by grind
  have hh := Rat.mul_le_mul_of_nonneg_right h' hw
  grind

/-- Uniform lower bound summed over arbitrary rational spectral weights. -/
theorem sum_floor (xs : List Rat) (a : Rat) (h : ∀ x∈xs, a≤x) :
    (xs.length:Rat)*a ≤ xs.sum := by
  induction xs with
  | nil => change (0:Rat)*a≤0; grind
  | cons x xs ih =>
    have hx : a≤x := h x (by simp)
    have ht : ∀ y∈xs, a≤y := fun y hy => h y (by simp [hy])
    have hh := ih ht
    rw [List.sum_cons, List.length_cons, Rat.natCast_add]
    grind

theorem sum_ceiling (xs : List Rat) (a : Rat) (h : ∀ x∈xs, x≤a) :
    xs.sum ≤ (xs.length:Rat)*a := by
  induction xs with
  | nil => change (0:Rat)≤0*a; grind
  | cons x xs ih =>
    have hx : x≤a := h x (by simp)
    have ht : ∀ y∈xs, y≤a := fun y hy => h y (by simp [hy])
    have hh := ih ht
    rw [List.sum_cons, List.length_cons, Rat.natCast_add]
    grind

/-- Arithmetic core of rank(J) ≤ 2 Tr(M), where J uses cutoff 1/2. -/
theorem rank_trace_cutoff (on off : List Rat)
    (hon : ∀ x∈on, 1/2≤x) (hoff : ∀ x∈off, 0≤x) :
    (on.length:Rat) ≤ 2*(on.sum+off.sum) := by
  have a := sum_floor on (1/2) hon
  have b := sum_floor off 0 hoff
  grind

/-- A rank-filtered positive moment has a bulk lower bound and a
dimension-times-uniform-remainder upper bound. Entries represent the
already powered squared singular values (no functional calculus assumed). -/
theorem positive_moment_split (on off : List Rat) (floor tail : Rat)
    (hlo : ∀ x∈on, floor≤x) (hhi : ∀ x∈on, x≤1)
    (ht0 : ∀ x∈off, 0≤x) (ht : ∀ x∈off, x≤tail) :
    (on.length:Rat)*floor ≤ on.sum+off.sum ∧
     on.sum+off.sum ≤ (on.length:Rat)+(off.length:Rat)*tail := by
  have a := sum_floor on floor hlo
  have b := sum_ceiling on 1 hhi
  have c := sum_floor off 0 ht0
  have d := sum_ceiling off tail ht
  constructor <;> grind

#print axioms small_lift
#print axioms two_ended_path
#print axioms cutoff_miss
#print axioms rank_trace_cutoff
#print axioms positive_moment_split
end Bgs.PolynomialSingularPlateauFinite
