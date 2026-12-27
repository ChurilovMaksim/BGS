import Lean

/-!
Finite constituents of the time-tapered, two-sided singular-frame proof.
This module controls the exact tent norm, temporal product difference,
overlap count via an injective interval code, and scalar norm budgets.
Matrix wave propagation and the asymptotic singular-rank theorem are not
formalized by this file.
-/
namespace Bgs.TimeTaperedSingularRankFinite

/-- 0²+...+(n−1)². -/
def sqPrefix : Nat → Nat
  | 0 => 0
  | n+1 => sqPrefix n+n*n

/-- Squared unnormalized norm of the symmetric integer tent. -/
theorem tent_norm (l : Nat) :
    3*(l*l+2*sqPrefix l)=2*l*l*l+l := by
  induction l with
  | zero => rfl
  | succ l ih =>
    simp only [sqPrefix]
    grind

/-- An eligible weighted date for a fixed energy index is encoded into
fewer than 2h slots. Here k in [t-h,t+h) and the original date has h room. -/
theorem overlap_range (t k h : Nat) (h1 : t-h≤k) (h2 : k<t+h) :
    t+h-(k+1)<2*h := by omega

/-- Distinct eligible dates give distinct slots, even at h=0 (vacuous). -/
theorem overlap_injective (t1 t2 k h : Nat)
    (h1 : k<t1+h) (h2 : k<t2+h)
    (e : t1+h-(k+1)=t2+h-(k+1)) : t1=t2 := by omega

/-- Actual purification shift: a QV_t − b V_{t+1}, with x = QV_t and
y = V_{t+1} in a fixed scalar coordinate. -/
theorem time_product (a b x y : Rat) :
    a*x-b*y=a*(x-y)+(a-b)*y := by grind

theorem square_nonnegative (x : Rat) : 0≤x*x := by
  by_cases hx : 0≤x
  · exact Rat.mul_nonneg hx hx
  · have hh : 0≤(-x)*(-x) := Rat.mul_nonneg (by grind) (by grind)
    grind

/-- Scalar triangle-square budget used after isolating actual one-step
losses from the discrete time-taper gradient. -/
theorem time_energy_split (a b x y : Rat) :
    (a*x-b*y)*(a*x-b*y) ≤
    2*(a*(x-y))*(a*(x-y))+2*((a-b)*y)*((a-b)*y) := by
  have hh := square_nonnegative (a*(x-y)-(a-b)*y)
  grind

/-- An abstract mass range for the normalized time-averaged covariance.
Each energy term here already includes its own nonnegative taper weight. -/
def total (xs : List ι) (f : ι → Rat) : Rat := (xs.map f).sum
@[simp] theorem tnil (f : ι → Rat) : total [] f=0 := rfl
@[simp] theorem tcons (i : ι) (xs : List ι) (f : ι → Rat) :
    total (i::xs) f=f i+total xs f := rfl

theorem average_mass (xs : List ι) (w r : ι → Rat) (s2 : Rat)
    (hw : ∀ i, 0≤w i) (hr : ∀ i, s2≤r i ∧ r i≤1) :
    s2*total xs w ≤ total xs (fun i => w i*r i) ∧
    total xs (fun i => w i*r i) ≤ total xs w := by
  induction xs with
  | nil => simp [Rat.mul_zero]
  | cons i xs ih =>
    simp only [tcons]
    have hlo := Rat.mul_le_mul_of_nonneg_left (hr i).1 (hw i)
    have hhi := Rat.mul_le_mul_of_nonneg_left (hr i).2 (hw i)
    obtain ⟨hl,hu⟩ := ih
    constructor <;> grind

#print axioms tent_norm
#print axioms overlap_range
#print axioms overlap_injective
#print axioms time_product
#print axioms time_energy_split
#print axioms average_mass
end Bgs.TimeTaperedSingularRankFinite
