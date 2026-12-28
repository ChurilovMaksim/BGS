import Lean

/-! Scoped finite recurrence/counting and Gaussian covariance algebra. The analytic
operator estimates, probability limits and zero-process law are not Lean declarations. -/
namespace Bgs.NativeClosedGaugeParameterFieldFinite

theorem recurrenceForward (a b c : Int) (h : c=6*b-a) (ha : a=0) (hb : b=0) : c=0 := by omega

theorem recurrenceBackward (a b c : Int) (h : c=6*b-a) (hb : b=0) (hc : c=0) : a=0 := by omega

theorem triangularRecover (eta lambda next transport : Int) (h : lambda=eta+transport*next) :
    eta=lambda-transport*next := by omega

def support : List (Bool × Bool) → Nat
  | [] => 0
  | (a,b)::xs => (if a then 1 else 0)+(if b then 1 else 0)+support xs

theorem nonzeroDisjointPairs (xs : List (Bool × Bool))
    (h : ∀ a ∈ xs, a.1=true ∨ a.2=true) : xs.length ≤ support xs := by
  induction xs with
  | nil => simp [support]
  | cons a xs ih =>
    have ha := h a (by simp)
    have hh := ih (fun z hz => h z (by simp [hz]))
    rcases a with ⟨a,b⟩
    cases a <;> cases b <;> simp_all [support] <;> omega

/-- The holomorphic covariance factorization uses an algebraic square, not modulus. -/
theorem gaussianCovarianceExponent (a z w : Rat) :
    -a*(z-w)*(z-w)= -a*z*z-a*w*w+2*a*z*w := by grind

/-- Boundary intensity factor after applying the planar Laplacian. -/
theorem intensityFactor (a : Rat) : (4*a)/2=2*a := by grind

end Bgs.NativeClosedGaugeParameterFieldFinite
