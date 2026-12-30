import Lean

/-! Finite algebraic constituents for deterministic CMV block quadrature and terminal crossing.
The real analytic remainders, OPUC, stochastic martingale-limit theorem, and native hypotheses
are NOT asserted to be formalized. -/
namespace Bgs.DeterministicCMVBlockAreaFinite

def sx : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.1 + sx as

def sy : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.2 + sy as

def wre : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.1*a.1-a.2*a.2 + wre as

def wim : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => 2*a.1*a.2 + wim as

def qsum : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.1*a.1+a.2*a.2 + qsum as

def dre : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.1*sx as-a.2*sy as + dre as

def dim : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.1*sy as+a.2*sx as + dim as

def ere : List (Rat × Rat) → Rat
  | [] => 0
  | a :: as => a.1*sx as+a.2*sy as + ere as

theorem orderedReal (l : List (Rat × Rat)) :
    2*dre l = sx l*sx l - sy l*sy l - wre l := by
  induction l with
  | nil => simp [dre,sx,sy,wre]; grind
  | cons a l ih => simp only [dre,sx,sy,wre]; grind

theorem orderedImag (l : List (Rat × Rat)) :
    2*dim l = 2*sx l*sy l - wim l := by
  induction l with
  | nil => simp [dim,sx,sy,wim]; grind
  | cons a l ih => simp only [dim,sx,sy,wim]; grind

theorem orderedConjugateReal (l : List (Rat × Rat)) :
    2*ere l = sx l*sx l + sy l*sy l - qsum l := by
  induction l with
  | nil => simp [ere,sx,sy,qsum]; grind
  | cons a l ih => simp only [ere,sx,sy,qsum]; grind

/-- 4 Re X Im Y = 2 Im(XY + conjugate(X)Y). -/
theorem areaProduct (xr xi yr yi : Rat) :
    4*xr*yi = 2*((xr*yi+xi*yr)+(xr*yi-xi*yr)) := by grind

/-- Elimination of the real quadrature deviations at a fixed state. -/
theorem bracketSplit (a b c d x y q : Rat) :
    2*(a*x+b*y)*(c*x+d*y) =
      (a*c+b*d)*q + (a*c-b*d)*(x*x-y*y) +
      (a*d+b*c)*(2*x*y) + (a*c+b*d)*(x*x+y*y-q) := by grind

/-- Lattice lower bound under a monotone block lift preserving that lattice. -/
theorem latticePreserved (T : Rat → Rat) (v m d : Rat)
    (hmon : ∀ u w, u ≤ w → T u ≤ T w)
    (hfix : T m = m) (hm : m ≤ v) (hd : 0 ≤ d) :
    m ≤ d+T v := by
  have h := hmon m v hm
  rw [hfix] at h
  grind

/-- If the remaining phase is at most eta and the starting phase avoids the terminal
arc of length eta, the terminal crossing lies in the same integer unit interval. -/
theorem terminalPin (m y start eta : Rat)
    (hm : m ≤ y) (hd : y-m ≤ eta) (hs : 0 ≤ start)
    (ht : start < 1-eta) : m ≤ start+y ∧ start+y < m+1 := by
  constructor <;> grind

/-- Elementary positive threshold bound underlying the terminal mean-deficit argument. -/
theorem thresholdBound (gap eta : Rat) (_hη : 0 < eta)
    (hg : 0 ≤ gap) : (if eta < gap then (1:Rat) else 0)*eta ≤ gap := by
  split <;> grind

#print axioms orderedReal
#print axioms orderedImag
#print axioms orderedConjugateReal
#print axioms areaProduct
#print axioms bracketSplit
#print axioms latticePreserved
#print axioms terminalPin
#print axioms thresholdBound
end Bgs.DeterministicCMVBlockAreaFinite
