import Lean

/-! Finite algebra in the Gaussian collision and conjugate-root flux tests.
    Starting at k=0 with E=D=1 and q=1, E is the even Gaussian moment
    E(x+G)^(2k) and x*D is the next odd moment. The integration-by-parts
    recurrence updates (E,D) to (x²D+qE,x²D+qE+(q+1)D), q ↦ q+2.
    Also checks reciprocal quadratic roots and all-cardinality reciprocal
    Cauchy bound used in the Mahler flux. No infinite process or native
    limit is asserted in Lean. -/
namespace Bgs.NativeMeanRootSineExclusionFinite

def moments (x : Rat) : Nat → Rat → Rat × Rat → Rat × Rat
 | 0, _, z => z
 | n+1, q, z =>
   let v := x*x*z.2+q*z.1
   moments x n (q+2) (v,v+(q+1)*z.2)

theorem momentPos (x : Rat) (n : Nat) (q : Rat) (z : Rat × Rat)
 (hq : 0 < q) (he : 0 < z.1) (hd : 0 < z.2) :
 0 < (moments x n q z).1 ∧ 0 < (moments x n q z).2 := by
 induction n generalizing q z with
 | zero => exact ⟨he,hd⟩
 | succ n ih =>
   simp only [moments]
   apply ih
   · grind
   · have hsq : 0 ≤ x^2 := Lean.Grind.OrderedRing.sq_nonneg
     have hn : 0 ≤ x^2*z.2 := Lean.Grind.OrderedRing.mul_nonneg hsq (by grind)
     have hp : 0 < q*z.1 := Lean.Grind.OrderedRing.mul_pos hq he
     grind
   · have hsq : 0 ≤ x^2 := Lean.Grind.OrderedRing.sq_nonneg
     have hn : 0 ≤ x^2*z.2 := Lean.Grind.OrderedRing.mul_nonneg hsq (by grind)
     have hp : 0 < q*z.1 := Lean.Grind.OrderedRing.mul_pos hq he
     have hp' : 0 < (q+1)*z.2 := Lean.Grind.OrderedRing.mul_pos (by grind) hd
     grind

theorem evenMomentStrict (x : Rat) (n : Nat) : 0 < (moments x n 1 (1,1)).1 :=
 (momentPos x n 1 (1,1) (by decide) (by decide) (by decide)).1

theorem oddMomentUniqueReal (x : Rat) (n : Nat) : x*(moments x n 1 (1,1)).2 = 0 ↔ x=0 := by
 have h := (momentPos x n 1 (1,1) (by decide) (by decide) (by decide)).2
 grind

theorem radialReciprocal (z r : Rat) (hr : r ≠ 0) :
 (z-r)*(z-1/r)=z^2-(r+1/r)*z+1 := by grind

theorem reciprocalPair (x y : Rat) (hx : 0 < x) (hy : 0 < y) :
 2 ≤ x/y+y/x := by
 have hsq : 0 ≤ (x-y)^2 := Lean.Grind.OrderedRing.sq_nonneg
 have hxy : 0 < x*y := Lean.Grind.OrderedRing.mul_pos hx hy
 have e : (x/y+y/x-2)*(x*y)=(x-y)^2 := by grind
 by_cases h : 2 ≤ x/y+y/x
 · exact h
 · have hn : (x/y+y/x-2)*(x*y)<0 := by
      have hp : 0 < (2-x/y-y/x)*(x*y) := Lean.Grind.OrderedRing.mul_pos (by grind) hxy
      grind
   rw [e] at hn
   grind

def count : List Rat → Rat | [] => 0 | _::xs => 1+count xs
def mass : List Rat → Rat | [] => 0 | x::xs => x+mass xs
def reciprocalMass : List Rat → Rat | [] => 0 | x::xs => 1/x+reciprocalMass xs

theorem reciprocalRow (u : Rat) (hu : 0 < u) (xs : List Rat) (h : ∀ a ∈ xs, 0<a) :
 2*count xs ≤ u*reciprocalMass xs+mass xs/u := by
 induction xs with
 | nil => simp [count,mass,reciprocalMass]; grind
 | cons x xs ih =>
   have hx : 0<x := h x (by simp)
   have ht : ∀ a ∈ xs, 0<a := by intro a ha; exact h a (by simp [ha])
   have hp := reciprocalPair u x hu hx
   have hi := ih ht
   simp only [count,mass,reciprocalMass]
   grind

theorem reciprocalCauchy (xs : List Rat) (h : ∀ a ∈ xs, 0<a) :
 (count xs)^2 ≤ mass xs * reciprocalMass xs := by
 induction xs with
 | nil => simp [count,mass,reciprocalMass]; grind
 | cons x xs ih =>
   have hx : 0<x := h x (by simp)
   have ht : ∀ a ∈ xs, 0<a := by intro a ha; exact h a (by simp [ha])
   have hp := reciprocalRow x hx xs ht
   have hi := ih ht
   simp only [count,mass,reciprocalMass]
   grind

end Bgs.NativeMeanRootSineExclusionFinite
