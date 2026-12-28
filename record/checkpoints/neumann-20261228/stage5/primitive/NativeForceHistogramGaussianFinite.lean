/- Kernel-only finite inputs to the true high-lag force-histogram Gaussian
proof. These verify the three, not one, dependence lags and readout-to-
far-occupation conversion. They do not purport to formalize an infinite-
dimensional probabilistic limit in core Lean. -/
import Std

namespace Bgs.NativeForceHistogramGaussianFinite

/-- The summand at time t exposes its ordinary block and/or the d-shifted block. -/
def copyOffset (b : Bool) (d : Int) : Int := if b then d else 0

/-- A common raw seed in the two physical observables forces a lag of
0, +d or -d, up to the two offsets and the cyclic seam multiple. -/
theorem threeContactChannels (t v a b d m k : Int) (i j : Bool)
    (witness : t+copyOffset i d+a = v+copyOffset j d+b+k*m) :
    v-t = a-b-k*m ∨ v-t = d+a-b-k*m ∨ v-t = -d+a-b-k*m := by
  cases i <;> cases j <;> simp [copyOffset] at witness <;> omega

/-- This verifies both signs of the shared-middle-copy resonances, not just
independence of the pairs off the primary lag. -/
theorem witnessesAtAllThree (d t : Int) :
    (t+copyOffset true d=(t+d)+copyOffset false d) ∧
    (t+copyOffset false d=(t-d)+copyOffset true d) ∧
    (t+copyOffset true d=t+copyOffset true d) := by
  simp [copyOffset]

def occupied : List Nat → Nat
  | [] => 0
  | v::xs => (if v=0 then 0 else 1)+occupied xs

def inCap (B : Nat) (xs : List Nat) : Prop := ∀ v ∈ xs, v ≤ B

/-- True for all detector words, including those neither primitive nor
preselected. A positive empirical output cannot be supported on a small
number of positive (physical far) dates. -/
theorem measuredMassBound (B : Nat) (xs : List Nat) (h : inCap B xs) :
    xs.sum ≤ B*occupied xs := by
  induction xs with
  | nil => simp [occupied]
  | cons v xs ih =>
    have hv : v≤B := h v (by simp)
    have ht : inCap B xs := fun x hx => h x (by simp [hx])
    have hs := ih ht
    by_cases hz : v=0
    · simp [hz,occupied,hs]
    · simpa [occupied,hz,Nat.mul_add] using Nat.add_le_add hv hs

theorem thresholdForcesHighDefect (B J : Nat) (xs : List Nat) (h : inCap B xs)
    (signal : B*J < xs.sum) : J < occupied xs := by
  have hsum := measuredMassBound B xs h
  apply Nat.lt_of_not_ge
  intro hlow
  have hcap := Nat.mul_le_mul_left B hlow
  omega

end Bgs.NativeForceHistogramGaussianFinite
