import Std

/-! Finite algebraic interface for the common-calendar Plancherel estimates.
The actual spectral/torus projection and analytic norms are not formalized
by these combinatorial statements. -/

namespace Bgs.CommonCalendarPlancherelFinite

def energy : List (Nat × Nat) → Nat
 | [] => 0
 | x :: xs => x.1 + energy xs

def budget : List (Nat × Nat) → Nat
 | [] => 0
 | x :: xs => x.2 + budget xs

/-- After a disjoint certificate assignment, squared-energy budgets add.
The numerical inputs can be scaled rational energies with a common denominator. -/
theorem sum_disjoint_energy_bound (xs : List (Nat × Nat))
    (h : ∀ x ∈ xs, x.1 ≤ x.2) : energy xs ≤ budget xs := by
  induction xs with
  | nil => simp [energy, budget]
  | cons p tail ih =>
    have hp : p.1 ≤ p.2 := h p (by simp)
    have ht : ∀ z ∈ tail, z.1 ≤ z.2 := by
      intro z hz
      exact h z (by simp [hz])
    have he := ih ht
    simp only [energy, budget]
    omega

def mobius (f : List Nat → Int) : List Nat → Int
 | [] => f []
 | x :: xs =>
    mobius (fun ys => f (x :: ys)) xs -
    mobius (fun ys => f (0 :: ys)) xs

/-- New length trigger: if the total of the selected coordinates is below
T, every submask too has total below T, hence the whole Möbius coefficient
vanishes, with no bound on the function elsewhere. -/
theorem mobius_under_total (xs : List Nat) (f : List Nat → Int)
    (T : Nat) (h : ∀ ys, ys.sum < T → f ys = 0)
    (hxs : xs.sum < T) : mobius f xs = 0 := by
  induction xs generalizing f T with
  | nil =>
    simp only [mobius]
    exact h [] hxs
  | cons x tail ih =>
    simp only [List.sum_cons] at hxs
    have hp : ∀ ys : List Nat, ys.sum < T-x → f (x::ys)=0 := by
      intro ys hy
      apply h
      simp only [List.sum_cons]
      omega
    have hz : ∀ ys : List Nat, ys.sum < T → f (0::ys)=0 := by
      intro ys hy
      apply h
      simp [hy]
    have hpt : tail.sum < T-x := by omega
    have hzt : tail.sum < T := by omega
    simp only [mobius, ih _ _ hp hpt, ih _ _ hz hzt, Int.sub_zero]

/-- At a zero coordinate, the two subset selections coincide and cancel. -/
theorem mobius_head_zero (f : List Nat → Int) (xs : List Nat) :
    mobius f (0::xs) = 0 := by
  simp [mobius]

/-- Each selected positive exact run has at least L edges, so a separate
nonnegative mask-length budget is lower bounded by qL. -/
theorem total_at_least_run_min (xs : List Nat) (L : Nat)
    (h : ∀ x ∈ xs, L≤x) :
    xs.length * L ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x tail ih =>
    have hx : L≤x := h x (by simp)
    have ht : ∀ z ∈ tail, L≤z := by
      intro z hz
      exact h z (by simp [hz])
    have hs := ih ht
    simp only [List.length_cons, Nat.add_mul, Nat.one_mul, List.sum_cons]
    omega

/-- Integer-cleared exact margins with H<1.763 and b>29.9,
e=97/100, D=15/4, rho=1/2000. -/
theorem full_alphabet_strict_margins :
    (970*1763:Nat) < 2*30*29900 ∧
    970*1763 + 46000 < 2*30*29900 ∧
    15*970*1763 < 4*2*1000*3225 := by
  decide

/-- All-root length-trigger choice C0=100: the length split dominates
the per-run polynomial budget and the summed cutoff still saves >2N. -/
theorem length_trigger_margins :
    (299*100:Nat) > 20*71 ∧
    3225*100 > 2000*100 + 21*5*1000 := by decide

end Bgs.CommonCalendarPlancherelFinite

#print axioms Bgs.CommonCalendarPlancherelFinite.sum_disjoint_energy_bound
#print axioms Bgs.CommonCalendarPlancherelFinite.mobius_under_total
#print axioms Bgs.CommonCalendarPlancherelFinite.mobius_head_zero
#print axioms Bgs.CommonCalendarPlancherelFinite.total_at_least_run_min
#print axioms Bgs.CommonCalendarPlancherelFinite.full_alphabet_strict_margins
#print axioms Bgs.CommonCalendarPlancherelFinite.length_trigger_margins
