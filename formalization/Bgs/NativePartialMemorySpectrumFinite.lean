import Lean
/-! Exact real-valued finite fiber algebra by rational specialization:
the squared fiber operator, local contraction, and its equality defect.
No stochastic, direct-integral or native asymptotic result is formalized. -/
namespace Bgs.NativePartialMemorySpectrumFinite

def n : List Rat → Rat | [] => 0 | _::s => 1+n s
def a : List Rat → Rat | [] => 0 | x::s => x+a s
def e : List Rat → Rat | [] => 0 | x::s => x*x+e s
def centered (t : Rat) : List Rat → Rat | [] => 0 | x::s => (x-t)*(x-t)+centered t s

theorem sq_nonneg (x : Rat) : 0 ≤ x*x := by
  by_cases hx : 0 ≤ x
  · exact Rat.mul_nonneg hx hx
  · have hh : 0 ≤ -x := by grind
    have := Rat.mul_nonneg hh hh
    grind

theorem center_nonneg (t : Rat) (s : List Rat) : 0 ≤ centered t s := by
  induction s with
  | nil => simp [centered]
  | cons x s ih =>
    have := sq_nonneg (x-t)
    simp only [centered]; grind

theorem center_identity (t : Rat) (s : List Rat) :
    centered t s=e s-2*t*a s+t*t*n s := by
  induction s with
  | nil => simp [centered,e,a,n]; grind
  | cons x s ih => simp only [centered,e,a,n,ih]; grind

theorem fiber_contraction (s : List Rat) (cap mu : Rat) (hmean : a s=mu*n s)
    (hcap : n s≤cap) (hn : 0≤n s) : (a s)*(a s) ≤ cap * e s := by
  have hc := center_nonneg mu s
  rw [center_identity] at hc
  have he := center_nonneg 0 s
  rw [center_identity] at he
  have h1 : 0 ≤ (cap-n s)*e s := by apply Rat.mul_nonneg <;> grind
  have h2: 0 ≤ (e s-2*mu*a s+mu*mu*n s)*n s := Rat.mul_nonneg hc hn
  rw [hmean] at h2 ⊢
  grind

theorem constant_rows (f : Rat) (s : List Rat) :
    a (s.map (fun _ => f))=f*n s := by
  induction s with
  | nil => simp [a,n] <;> grind
  | cons x s ih => simp only [List.map_cons,a,n,ih];grind

/-- On one fiber the multiplier of the second application is its volume. -/
theorem rank_one_square (s : List Rat) (scale : Rat) :
    scale*a (s.map (fun _ => scale*a s))=(scale*n s)*(scale*a s) := by
  rw [constant_rows]
  grind

end Bgs.NativePartialMemorySpectrumFinite
#print axioms Bgs.NativePartialMemorySpectrumFinite.center_identity
#print axioms Bgs.NativePartialMemorySpectrumFinite.fiber_contraction
#print axioms Bgs.NativePartialMemorySpectrumFinite.rank_one_square
