import Std

/-! Finite algebraic kernels for arbitrary-offset monitoring. The actual
native quantum/classical norm loss and analytic W6 estimates are proved in
the companion mathematical note, not claimed formalized here. -/
namespace Bgs.PhaseRobustDifferenceFinite

/-- Exact cancellation of a shared projective twist in a numerator/anchor
ratio, using functions as operators and the scalar twist as a commuting map.
This does not assume the initial X commutes with the observation generator. -/
theorem ratio_twist_cancel {α : Type} (X B E Ei T : α→α)
    (hB : ∀ x, X (B x)=T (B (X x)))
    (hE : ∀ x, X (E x)=T (E (X x)))
    (hTB : ∀ x,T (B x)=B (T x))
    (hTE : ∀ x,T (E x)=E (T x))
    (hEi : ∀ x,E (Ei x)=x) (hIE : ∀ x,Ei (E x)=x)
    (x : α) : X (B (Ei x))=B (Ei (X x)) := by
  have h := hE (Ei x)
  rw [hEi, hTE] at h
  have hh : Ei (X x)=T (X (Ei x)) := by
    rw [h,hIE]
  rw [hB,hTB,← hh]

/-- Denominator-cleared two-step accumulated projection loss. -/
theorem loss_margin (a b : Int) : (2*(a+b))^2≤8*(a*a+b*b) := by
  have h := Int.sq_nonneg (a-b)
  grind

/-- Imaginary part of the square of the inverse native position phase r. -/
theorem native_phase_separation : 2*99*20*100>(38:Int)*101*101 := by decide

/-- Explicit native seventh power numerator, retaining Gaussian integer
arithmetic, controls the antipodal collision of the first two modes. -/
def cmul (a b : Int×Int) : Int×Int := (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def cpow (a : Int×Int) : Nat → Int×Int
  | 0 => (1,0)
  | n+1 => cmul a (cpow a n)
theorem seventh_phase : cpow (99,-20) 7=(18712692999099,-105567879836140) ∧
    2*(18712692999099:Int)<(101:Int)^7 := by decide

/-- Near-antipodal error of the seventh-mode comparison, numerator after
clearing the rho=1/1000 denominator. -/
theorem antipodal_margin : (2:Int)*1000-504>2 := by decide

theorem paired_transition_count (d : Nat) (hd : 1≤d) :
    2*((d-1)/2)≤d-1 ∧ d-1≤2*((d-1)/2)+1 := by omega

end Bgs.PhaseRobustDifferenceFinite
#print axioms Bgs.PhaseRobustDifferenceFinite.ratio_twist_cancel
#print axioms Bgs.PhaseRobustDifferenceFinite.loss_margin
#print axioms Bgs.PhaseRobustDifferenceFinite.native_phase_separation
#print axioms Bgs.PhaseRobustDifferenceFinite.seventh_phase
#print axioms Bgs.PhaseRobustDifferenceFinite.antipodal_margin
#print axioms Bgs.PhaseRobustDifferenceFinite.paired_transition_count
