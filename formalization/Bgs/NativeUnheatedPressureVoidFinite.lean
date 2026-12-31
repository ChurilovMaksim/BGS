import Lean

/-! Finite real-algebra and arbitrary-list counting cores only; no formalization
of the analytic Schwarz lemma, the physical pressure prefix, or the limit law. -/
namespace Bgs.UnheatedPressureVoid

def n : List Int → Int
 | [] => 0
 | _::xs => 1+n xs
def s : List Int → Int
 | [] => 0
 | x::xs => x+s xs
def sq : List Int → Int
 | [] => 0
 | x::xs => x^2+sq xs
def dev (a : Int) : List Int → Int
 | [] => 0
 | x::xs => (x-a)^2+dev a xs
def pv : List Int → Int
 | [] => 0
 | x::xs => dev x xs+pv xs
def ordp : List Int → Int
 | [] => 0
 | x::xs => x*(x-1)+ordp xs

theorem dev_formula (a : Int) (xs : List Int) :
    dev a xs = sq xs-2*a*s xs+n xs*a^2 := by
  induction xs with
  | nil => simp [dev,sq,s,n]
  | cons x xs ih => simp only [dev,sq,s,n,ih]; grind

theorem dev_nonnegative (a : Int) (xs : List Int) : 0≤dev a xs := by
  induction xs with
  | nil => simp [dev]
  | cons x xs ih => simp only [dev]; exact Int.add_nonneg (Int.sq_nonneg _) ih

theorem pair_variance_exact (xs : List Int) : n xs*sq xs-(s xs)^2=pv xs := by
  induction xs with
  | nil => simp [n,sq,s,pv]
  | cons x xs ih => simp only [n,sq,s,pv,dev_formula]; grind

theorem pair_variance_nonnegative (xs : List Int) : 0≤pv xs := by
  induction xs with
  | nil => simp [pv]
  | cons x xs ih => exact Int.add_nonneg (dev_nonnegative x xs) ih

theorem exact_cauchy_cells (xs : List Int) : (s xs)^2≤n xs*sq xs := by
  have ha:=pair_variance_exact xs
  have hb:=pair_variance_nonnegative xs
  omega

theorem ordered_distinct_room_formula (xs : List Int) : ordp xs=sq xs-s xs := by
  induction xs with
  | nil => simp [ordp,sq,s]
  | cons x xs ih => simp only [ordp,sq,s,ih]; grind

/-- Arbitrary-cell (not fixed-dimensional) true ordered distinct label bound. -/
theorem ordered_distinct_crowding (xs : List Int) :
    (s xs)^2 ≤ n xs*(ordp xs+s xs) := by
  have hh : ordp xs+s xs=sq xs := by rw [ordered_distinct_room_formula]; omega
  rw [hh]; exact exact_cauchy_cells xs

theorem consecutive_boundary_phase (len residual full err : Int)
    (hr : 0≤residual) (hh : len+residual≤full+err) :
    len≤full+err ∧ residual≤max (full-len) 0 + err := by omega

theorem two_sign_clamp_identity (pos neg : Int) :
    min pos neg = pos-max (pos-neg) 0 ∧ min pos neg=neg-max (neg-pos) 0 := by omega

theorem harmonic_minimum_transport (pos neg floor : Int)
    (hp : floor≤pos) (hn : floor≤neg) : floor≤min pos neg := by omega

theorem boundary_schwarz_absorption (x d b : Int) (hx : 0≤x)
    (hd : 0≤d) (h1 : x^2≤d*b) (h2 : b≤2*x) : x≤2*d := by
  by_cases h : x≤2*d
  · exact h
  · exfalso
    have hp : 0<x*(x-2*d) := Int.mul_pos (by omega) (by omega)
    have hc := Int.mul_le_mul_of_nonneg_left h2 hd
    grind

theorem two_scale_smoothing_common_denominator (y error delta : Int)
    (h : y*error≤delta) : y^3*error ≤ y^2*delta := by
  have hh := Int.mul_le_mul_of_nonneg_left h (Int.sq_nonneg y)
  grind

theorem one_particle_offset_union (length hit teeth off A : Nat)
    (hh : hit≤teeth+A*off) (ht : teeth≤length) : hit≤length+A*off := by omega

theorem independent_resample_not_a_fixed_tooth : (1:Nat)<100 ∧ ¬(100:Nat)≤1 := by decide

#print axioms dev_formula
#print axioms dev_nonnegative
#print axioms pair_variance_exact
#print axioms pair_variance_nonnegative
#print axioms exact_cauchy_cells
#print axioms ordered_distinct_room_formula
#print axioms ordered_distinct_crowding
#print axioms consecutive_boundary_phase
#print axioms two_sign_clamp_identity
#print axioms harmonic_minimum_transport
#print axioms boundary_schwarz_absorption
#print axioms two_scale_smoothing_common_denominator
#print axioms one_particle_offset_union
#print axioms independent_resample_not_a_fixed_tooth
end Bgs.UnheatedPressureVoid
