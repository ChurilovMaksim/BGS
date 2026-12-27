import Lean

/-! Exact finite ingredients: completing the missing cyclic charge,
factorized phase-fibre count, an algebraic phase-orthogonality kernel,
and the trace/positive-form cutoff that controls a whole subspace.
No native semiclassical or joint spectral rate is formalized. -/
namespace Bgs.AllPhaseCommutingProductsFinite

theorem charge_completion (s t h : Int) :
    (s+(t-s)%h)%h=t%h := by
  rw [Int.add_emod_emod]
  have hh : s+(t-s)=t := by omega
  rw [hh]

theorem pow_mul_int (j h : Int) (k : Nat) :
    (j*h)^k=j^k*h^k := by
  induction k with
  | zero => simp
  | succ k ih => simp only [Int.pow_succ, ih]; grind

/-- Count at degree k+1: last temporal residue fixed, the all-zero
column character forbidden. Denominator-free identity for every k. -/
theorem fibre_count (h j : Int) (k : Nat) :
    h^k*(j^(k+1)-j^k)=(j*h)^k*(j-1) := by
  rw [pow_mul_int]
  simp only [Int.pow_succ]
  grind

/-- Nontrivial complex phase cannot fix a nonzero scalar overlap.
The two real coordinates are rational here; the proved polynomial
elimination is the one used over real coordinates in the argument. -/
theorem phase_orthogonality (a b x y : Rat)
    (hn : (a-1)*(a-1)+b*b≠0)
    (hr : a*x-b*y=x) (hi : b*x+a*y=y) : x=0 ∧ y=0 := by
  have er : a*x-b*y-x=0 := by grind
  have ei : b*x+a*y-y=0 := by grind
  have hx : ((a-1)*(a-1)+b*b)*x=0 := by
    calc
      _ = (a-1)*(a*x-b*y-x)+b*(b*x+a*y-y) := by grind
      _ = 0 := by rw [er,ei]; grind
  have hy : ((a-1)*(a-1)+b*b)*y=0 := by
    calc
      _ = (a-1)*(b*x+a*y-y)-b*(a*x-b*y-x) := by grind
      _ = 0 := by rw [er,ei]; grind
  exact ⟨(Rat.mul_eq_zero.mp hx).resolve_left hn,(Rat.mul_eq_zero.mp hy).resolve_left hn⟩

def above (u : Rat) : List Rat → Rat
  | [] => 0
  | x::xs => (if u<x then 1 else 0)+above u xs

/-- Spectral Markov inequality on the entire finite list of nonnegative
eigenvalues, not a rowwise basis-error argument. -/
theorem trace_cutoff (xs : List Rat) (u : Rat) (hx : ∀x∈xs, 0≤x) :
    above u xs*u≤xs.sum := by
  induction xs with
  | nil => simp [above]
  | cons x xs ih =>
    have hz : 0≤x := hx x (by simp)
    have ht : ∀y∈xs,0≤y := by
      intro y hy
      exact hx y (by simp [hy])
    have hh := ih ht
    by_cases h : u<x
    · simp [above,h]; grind
    · simp [above,h]; grind

/-- A sharp projection with uniformly small squared loss is injective
on the selected positive-form subspace; here n is the squared input norm. -/
theorem near_projection (n loss p u : Rat) (hn : 0<n) (hu : u<1)
    (hl : loss≤u*n) (hs : p+loss=n) : 0<p := by
  have hpos : 0<1-u := by grind
  have hp := Rat.mul_pos hpos hn
  grind

#print axioms charge_completion
#print axioms fibre_count
#print axioms phase_orthogonality
#print axioms trace_cutoff
#print axioms near_projection
end Bgs.AllPhaseCommutingProductsFinite
