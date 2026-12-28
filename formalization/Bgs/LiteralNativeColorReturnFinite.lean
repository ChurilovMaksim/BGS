import Lean

/-! Scoped finite Boolean overlap identities, Slater-principal-angle bound and exact
endpoint numerical guards. These do not assert formalization of the spectral barriers,
the continuum sine or the entire native theorem. -/
namespace Bgs.LiteralNativeColorReturnFinite

structure Bits where
  x : Bool
  y : Bool

def countIf (f : Bits → Bool) : List Bits → Nat
 | [] => 0
 | z :: zs => (if f z then 1 else 0)+countIf f zs

theorem binaryOverlap (ts : List Bits) :
  2*countIf (fun p=>p.x && p.y) ts + countIf (fun p=> Bool.xor p.x p.y) ts =
  countIf (fun p=>p.x) ts + countIf (fun p=>p.y) ts := by
  induction ts with
  | nil => simp [countIf]
  | cons p ps ih =>
    cases p with | mk x y => cases x <;> cases y <;> simp [countIf] <;> omega

/-- The fair autocorrelation costs one normalized comparison distance when a
reference is invariant under the lag, not two. -/
theorem fairPeriodicReturn (p d q : Rat) (hpair : 2*p+q=1) (htri : q≤d+d) :
  1/2-d≤p := by grind

def prodR : List Rat → Rat
 | [] => 1
 | x :: xs => x*prodR xs

def deficits : List Rat → Rat
 | [] => 0
 | x :: xs => (1-x)+deficits xs

private theorem deficitsNonnegative (xs : List Rat) (h : ∀ x ∈ xs, x≤1) : 0≤deficits xs := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy=> h y (by simp [hy]))
    simp [deficits]
    grind

/-- Squared sine-angle sum bounds one minus squared Slater product overlap. -/
theorem slaterAngleProduct (xs : List Rat) (h : ∀ x ∈ xs, 0≤x ∧ x≤1) :
  1-prodR xs≤deficits xs := by
  induction xs with
  | nil => simp [prodR,deficits]; grind
  | cons x xs ih =>
    have hx := h x (by simp)
    have hh : ∀ y ∈ xs, 0≤y ∧ y≤1 := fun y hy=>h y (by simp [hy])
    have ht := ih hh
    have hz := deficitsNonnegative xs (fun y hy=>(hh y hy).2)
    have hd := Rat.mul_nonneg hx.1 (show 0≤deficits xs-(1-prodR xs) by grind)
    have hq := Rat.mul_nonneg (show 0≤1-x by grind) hz
    simp [prodR,deficits]
    grind

/-- Fixed native numerical scales. 41^{93}/10^{160} is s²N for level 31. -/
theorem trueNativeBarrierScale : (41:Nat)^93*10^13 < 975*10^160 ∧
  (41:Nat)^90*10^17 < 142*10^160 := by decide

/-- Strict reference bound after the separately checked truncation and DPP estimates. -/
theorem sineEndpoint : (50553:Nat)^2+(2*553+2130)*100000 < 29*100000^2/100 := by decide

end Bgs.LiteralNativeColorReturnFinite
