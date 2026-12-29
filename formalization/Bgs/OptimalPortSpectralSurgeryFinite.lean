import Lean

/-! Exact finite arithmetic of the Hermitian frame readout, dimension
    count, Riesz contraction constants and literal 41 corollary.
    Analytic local inversion, perturbation theory and Lie dimension are
    proved separately in the manuscript, not inferred from these lemmas. -/
namespace Bgs.OptimalPortSpectralSurgeryFinite

def realDyad (a b x : Rat) : Rat := a+b+2*x
def imagDyad (a b y : Rat) : Rat := a+b-2*y

/-- The intensionally different signs come from v*Dv for v=e_a+ie_b. -/
theorem inverseDyads (a b u v : Rat) :
 realDyad a b ((u-a-b)/2) = u ∧ imagDyad a b ((a+b-v)/2) = v := by
   unfold realDyad imagDyad
   constructor <;> grind

/-- Given the two targets, the real and imaginary generator entries
    are individually unique regardless of the other directions. -/
theorem uniqueDyads (a b x y x' y' : Rat)
 (hr : realDyad a b x = realDyad a b x')
 (hi : imagDyad a b y = imagDyad a b y') : x=x' ∧ y=y' := by
 unfold realDyad at hr
 unfold imagDyad at hi
 constructor <;> grind

/-- Parameter count: r diagonals plus two real channels per pair. -/
theorem hermitianDimension (r : Nat) (hr : 1≤r) :
 r+r*(r-1)=r*r := by
 cases r with
 | zero => omega
 | succ n => simp [Nat.succ_mul, Nat.mul_succ]; omega

/-- The rank below the ceiling cannot supply k independent real
    coordinates. The Hausdorff-volume lower bound using this dimension
    is in the analytic source. -/
theorem strictDimension (q r k : Nat) (hq : q<r)
 (hk : (r-1)*(r-1)<k) : q*q<k := by
 have hs : q≤r-1 := by omega
 exact Nat.lt_of_le_of_lt (Nat.mul_le_mul hs hs) hk

/-- Differential estimate after normalizing the gap and sup-norm
    radius. -/
theorem scaledDifferential (t : Rat) (h : 0≤t ∧ 32*t≤1) :
 0≤9*t ∧ 9*t≤9/32 ∧ 9*t<1/2 := by grind

/-- A ball of radius 2d is stable under x ↦ d+contraction(x) for
    the proven Lipschitz bound, and the factor is strictly below one. -/
theorem selfMapSlack (d z t : Rat) (hd : 0≤d) (hz : 0≤z ∧ z≤2*d)
 (ht : 0≤t ∧ t≤9/32) : d+t*z≤2*d ∧ t<1 := by
 have hprod := Rat.mul_le_mul_of_nonneg_right ht.2 hz.1
 constructor <;> grind

/-- If the perturbation radius eps is 1/12 and bare centers >7/6
    apart, two actual selected eigenvalues are still >1 apart. -/
theorem literalClusterSeparation (e c : Rat) (he : e<1/12) (hc : 7/6<c) :
 1<c-2*e := by grind

theorem literalRadii :
 64*(16*2^2)^2=262144 ∧ 64*(16*3^2)^2=1327104 ∧
 41-4=37 ∧ 41-5=36 := by decide

end Bgs.OptimalPortSpectralSurgeryFinite
