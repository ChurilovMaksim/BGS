import Lean

/-! Exact finite ingredients of TRACE-2052: native Fourier phase triangle,
signed-mode projection and bracket orientations, and scalar removal of
two opposite endpoint charges on the same shoreline. The smooth Lie
closure, positive Husimi limits, and quantum spectral gap are not
formalized by this file. -/
namespace Bgs.NativeMixedTapeCharacterGapFinite

def gmul (z w : Rat × Rat) : Rat × Rat :=
  (z.1*w.1-z.2*w.2,z.1*w.2+z.2*w.1)
def gconj (z : Rat × Rat) : Rat × Rat := (z.1,-z.2)
def gdif (z w : Rat × Rat) : Rat × Rat := (z.1-w.1,z.2-w.2)
def gnorm2 (z : Rat × Rat) : Rat := z.1*z.1+z.2*z.2
def gb : Rat × Rat := (-3/1000,-4/1000)
def gc : Rat × Rat := (200/4000,-20/4000)
def gd : Rat × Rat := (3/2000,4/2000)
def sb : Rat × Rat := (-7/25,-24/25)
def sc : Rat × Rat := (99/101,20/101)
def sd : Rat × Rat := sb

theorem leadingPhaseIdentities :
    gmul gb sb = gconj gb ∧ gmul gc sc = gconj gc ∧
    gmul gd sd = gconj gd ∧
    gnorm2 sb = 1 ∧ gnorm2 sc = 1 := by native_decide

theorem leadingPhaseMismatch :
    gnorm2 (gdif (gmul sb sc) sd) = 4/101 ∧
    gnorm2 (gdif (gmul sb sc) sd) > 1/100 := by native_decide

theorem leadingRealHorizontalNegativeControl :
    gdif (gmul sb (1,0)) sd = (0,0) := by native_decide

-- The conservative uniform error budget uses pi>3, |g_a|≥1/1000.
theorem literalErrorBudget :
    (2*10^10 : Rat) / 10^80 / (6/1000) < 1/10^60 ∧
    (20/101 : Rat) - 3/10^59 > 1/10 := by native_decide

def det (a b : Int × Int) : Int := a.1*b.2-a.2*b.1
def vneg (a : Int × Int) : Int × Int := (-a.1,-a.2)
def vadd (a b : Int × Int) : Int × Int := (a.1+b.1,a.2+b.2)
def rot (a : Int × Int) : Int × Int := (a.2,-a.1)
def dot (a b : Int × Int) : Int := a.1*b.1+a.2*b.2
def vmul (x : Int) (a : Int × Int) : Int × Int := (x*a.1,x*a.2)
def vsub (a b : Int × Int) : Int × Int := (a.1-b.1,a.2-b.2)

-- The two shores' bracket factors agree at opposite labels.
theorem pairedDet (a b : Int × Int) :
    det (vneg a) (vneg b) = det a b := by
  unfold det vneg
  grind

theorem rotDot (a b : Int × Int) : dot (rot a) b = -det a b := by
  unfold dot rot det
  grind

theorem vectorBracket (a b : Int × Int) :
    vsub (vmul (dot (rot a) b) (rot b))
      (vmul (dot (rot b) a) (rot a)) =
    vmul (-det a b) (rot (vadd a b)) := by
  unfold vsub vmul dot rot det vadd
  apply Prod.ext <;> grind

-- Ordinary and sign-reversed translation Fourier modes match exactly
-- when the exponent labels are respectively a and -a modulo N.
theorem oppositeProjection (N a m : Int) :
    (a+m)%N=0 ↔ (a-(-m))%N=0 := by
  simp [Int.sub_neg]

theorem unitTriangle :
    det (0,1) (1,0) = -1 ∧ det (1,1) (0,-1) = -1 ∧
    det (1,1) (-1,0)=1 := by decide

-- Removing one same-shore outgoing and incoming label removes no net
-- charge, regardless of the charge carried by that shore.
theorem removeBalancedPair (charge epsilon : Int) :
    charge + epsilon - epsilon = charge := by omega

end Bgs.NativeMixedTapeCharacterGapFinite
