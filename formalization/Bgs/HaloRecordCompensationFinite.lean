import Lean
/-! Finite algebra kernels only: true halo cancellation and projected-mass comparison. -/
namespace Bgs.HaloRecordCompensation

/-- Exact centering of a zero-sum leg before estimating its positive mass. -/
theorem centerSum (w a : List Rat) (j : Rat) (f : Rat → Rat)
    (orth : (a.map f).sum=0) :
    ((w.map id).sum) + j*(a.map f).sum = w.sum := by simp [orth, Rat.add_zero]

/-- Every gap supplies one factor N in the unconditioned sum of its endpoints,
so two flat attachments per center give exactly one net inverse normalization. -/
theorem allocation (n j : Rat) (h : n*j=1) : n*(j*j)=j := by
  rw [← Rat.mul_assoc, h, Rat.one_mul]

theorem projectedOverlap (a b e : Int) (h : a-e≤b) (he : 0≤e) :
    a-e≤min a b := by omega

theorem twoHalos (s h : Nat) (g : Nat) (hg : 2*g*s≤h) :
    g*s+g*s≤h := by
  rw [Nat.mul_assoc] at hg
  omega
end Bgs.HaloRecordCompensation
