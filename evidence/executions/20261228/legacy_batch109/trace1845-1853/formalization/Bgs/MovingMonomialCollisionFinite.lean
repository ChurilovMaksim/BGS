import Lean

/-! Exact finite bookkeeping for moving collision templates. All estimates
about the physical propagator, Haar twirl and semiclassical tower remain
in the mathematical text, not postulated project axioms here. -/
namespace Bgs.MovingMonomialCollisionFinite

def weighted (xs : List ι) (f : ι → Rat) : Rat := (xs.map f).sum
@[simp] theorem wnil (f : ι → Rat) : weighted [] f=0 := rfl
@[simp] theorem wcons (x : ι) (xs : List ι) (f : ι → Rat) :
  weighted (x::xs) f=f x+weighted xs f := rfl

/-- A telescope on a collision state only uses the diagonal row costs
against its own weights, never the operator norm of the one-body error. -/
theorem row_budget (xs : List ι) (w r : ι → Rat) (b : Rat)
    (hw : ∀ i, 0≤w i) (hr : ∀ i, r i≤b) :
    weighted xs (fun i => w i*r i) ≤ b*weighted xs w := by
  induction xs with
  | nil => simp
  | cons i xs ih =>
    rw [wcons,wcons]
    have h := Rat.mul_le_mul_of_nonneg_left (hr i) (hw i)
    grind

/-- Flat-in-time amplitudes contribute exactly one terminal unit per
column independently of how the amplitudes vary between columns. -/
theorem full_column_mass (xs : List ι) (w : ι → Rat) (h : Rat) :
    weighted xs (fun i => h*w i)=h*weighted xs w := by
  induction xs with
  | nil => simp
  | cons i xs ih => rw [wcons,wcons,ih]; grind

/-- t is the terminal fraction 1/h (or a larger nonnegative tail fraction). -/
theorem terminal_residual (x t e : Rat) (hx : 0≤x) (ht : 0≤t)
    (he : e≤x*(1-t)+4*t) : e≤x+4*t := by
  have hpn := Rat.mul_nonneg hx ht
  grind

/-- With d times the scalar Haar coefficient equal to n, the normalized
raw mass lost to the symmetric Haar projection is n/d. The identity is
cleared of denominators, and requires only meaningful scalar hypotheses. -/
theorem haar_mass_cleared (n d a : Rat) (ha : d*a=n) :
    (n-2*n*a+d*a*a)*d=n*d-n*n := by
  have hq : d*a*a=n*a := by rw [ha]
  rw [hq]
  calc
    _ = n*d-n*(d*a) := by grind
    _ = _ := by rw [ha]

/-- Every permutation trace contraction vanishes when the coefficient
sum over whole columns vanishes, with no restriction on phase signs. -/
theorem complement_trace (xs : List ι) (w : ι → Rat) (h : Rat)
    (hz : weighted xs w=0) :
    weighted xs (fun i => h*w i)=0 := by
  rw [full_column_mass,hz]; grind

theorem rank_after_one (cols h n : Nat) (hc : 1≤cols) (cover : n≤h*cols) :
    n≤h*((cols-1)+1) := by
  have hh : cols-1+1=cols := by omega
  rw [hh]; exact cover

#print axioms row_budget
#print axioms full_column_mass
#print axioms terminal_residual
#print axioms haar_mass_cleared
#print axioms complement_trace
#print axioms rank_after_one
end Bgs.MovingMonomialCollisionFinite
