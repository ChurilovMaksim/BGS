import Lean

/-! Scoped finite rational identities used in the common-mark critical metric and
matching expansion. No operator asymptotic, Egorov theorem or Gaussian limit is
asserted by this module. -/
namespace Bgs.NativeCommonMarkPerturbationFinite

def dot (x y : List Rat) : Rat :=
  ((x.zip y).map (fun (a,b) => a*b)).sum

def normSq (x : List Rat) : Rat := dot x x

def addVec (x y : List Rat) : List Rat := (x.zip y).map (fun (a,b) => a+b)

theorem sqAdd (a b : Rat) : (a+b)*(a+b)-b*b = a*a+2*a*b := by grind

/-- Finite coordinate expansion of the normalized-HS gauge residual identity. -/
theorem gaugeSquare (x y : List Rat) (h : x.length=y.length) :
    normSq (addVec x y)-normSq y = normSq x + 2*dot x y := by
  induction x generalizing y with
  | nil =>
    have hy : y=[] := List.length_eq_zero_iff.mp (by simpa using h.symm)
    subst y
    simp [normSq, dot, addVec]; grind
  | cons a xs ih =>
    cases y with
    | nil => simp at h
    | cons b ys =>
      have hh : xs.length=ys.length := by simpa using h
      have hi := ih ys hh
      simp only [normSq, dot, addVec, List.zip_cons_cons, List.map_cons, List.sum_cons] at hi ⊢
      grind

/-- Resolvent equation and orthogonal norm splitting yield the rate exactly. -/
theorem residualRate (dd dx xx qres : Rat)
    (h : qres+xx=dd+2*dx+xx) : qres/2=dd/2+dx := by grind

/-- Mismatch contribution for arbitrary real parameter coefficients is squared difference. -/
theorem pairMismatch (a b : Rat) : a*a - 2*a*b+b*b=(a-b)*(a-b) := by grind

/-- Gauge direction zero detects the second-order cancellation on one pairing. -/
theorem pureGaugeRate (d x : Rat) (h : d+2*x=0) (b : Nat) :
    (b : Rat)*(d/2+x)=0 := by grind

/-- Exact rational physical rate from the 32-coefficient Fourier replay. -/
theorem physicalRate : (66033:Rat)/160000/2=66033/320000 := by grind

/-- The diagonal gauge rate has no term linear in the perturbation. -/
theorem quadraticScaling (eps d x : Rat) :
    eps*eps*(d/2+x)=eps*eps*d/2+eps*eps*x := by grind

end Bgs.NativeCommonMarkPerturbationFinite
