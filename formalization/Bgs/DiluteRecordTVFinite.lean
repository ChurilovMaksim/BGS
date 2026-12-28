import Lean

/-! Exact finite accounting kernels for the physical dilute discrepancy record.
No approximation to a native large-N analytic assertion is claimed. -/
namespace Bgs.DiluteRecordTV

/-- Left and right hidden buffers meet at a common fixed endpoint at worst. -/
theorem haloSeam (h u : Nat) (hu : 2*u ≤ h-2) (hh : 4 ≤ h) :
    2*u+(h-2*u-2)+2=h := by omega

/-- Charged short gaps have total length bounded uniformly by three per gap. -/
theorem shortSum : (hs : List Nat) → (∀ h ∈ hs, h≤3) →
  hs.sum ≤ 3*hs.length
| [],_ => by simp
| h::t,H => by
  have hh := H h (by simp)
  have ht := shortSum t (by intro x hx; exact H x (by simp [hx]))
  simp only [List.sum_cons, List.length_cons]
  omega

/-- Summing a fixed-rational buffer-loss bound over all gaps, retaining both
the time and gap count rather than multiplying independent maxima. -/
theorem sumBudget (a b k : Nat) :
    (pairs : List (Nat × Nat)) →
    (∀ p ∈ pairs, k*p.2 ≤ a*p.1+b) →
    k*(pairs.map Prod.snd).sum ≤ a*(pairs.map Prod.fst).sum+b*pairs.length
  | [],_ => by simp
  | p::xs,H => by
    have hh := H p (by simp)
    have ht := sumBudget a b k xs (by intro x hx; exact H x (by simp [hx]))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.mul_add, Nat.mul_succ]
    omega

/-- The nonuniform hard-shell contact charge: an adjacent gap costs an
entire dimension power, a one-intermediate gap only half a dimension power. -/
theorem weightedContacts (q₁ q₂ B : Nat) (h : 2*q₁+q₂≤2*B) :
    2*q₁+q₂≤2*(q₁+q₂) ∧ q₁≤B := by omega

/-- An empty discrepancy support indexes only equal words. -/
theorem noMismatch {ι α : Type} (x y : ι → α) (h : ∀ i, ¬x i ≠ y i) : x=y := by
  funext i; exact Classical.byContradiction (h i)
end Bgs.DiluteRecordTV
