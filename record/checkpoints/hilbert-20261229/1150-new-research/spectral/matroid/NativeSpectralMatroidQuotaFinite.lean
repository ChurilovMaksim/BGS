import Lean
/-! Finite rank bookkeeping and integer grade controls. Does not formalize Galois/LW, analytic gluing or the full algebraic representative theorem. -/
namespace Bgs.SpectralMatroidQuota

def maxSeed (s : Int) : List Int → Int
 | [] => s
 | a :: xs => maxSeed (max s a) xs

def minSeed (s : Int) : List Int → Int
 | [] => s
 | a :: xs => minSeed (min s a) xs

theorem dualRankDeficiency (C z : Int) (xs : List Int) :
  minSeed (C-z) (xs.map (fun a => C-a)) = C - maxSeed z xs := by
  induction xs generalizing z with
  | nil => rfl
  | cons a xs ih =>
    simp only [List.map_cons, minSeed, maxSeed]
    have h : min (C-z) (C-a) = C - max z a := by omega
    rw [h]; exact ih (max z a)

theorem tightContraction (r j h : Nat) (u : j+h ≤ r) : h ≤ r-j := by omega

theorem deletionWithSlack (r j : Nat) (u : j<r) : j≤r-1 := by omega

theorem actualRepresentatives (K dummy real : Nat) (h : K≤dummy+real) : K-dummy≤real := by omega

theorem outsideUpperBound (K k f : Int) : f + (K-k) = K - (k-f) := by omega

theorem weightedRawUnit : 180 % 41 ≠ 0 ∧ 200 % 41 ≠ 0 ∧ 49 % 41 ≠ 0 := by decide

theorem firstBeforeSecond (A m s : Int) (a : 41≤A) (b : m≤15) (c : s≤7) : A+m+1<2*A-s := by omega

theorem separatedDepths (A : Int) (a : 41≤A) : 2*A-1<41*A+9 := by omega

theorem oneCommonSlotOnly (n : Int) : 1 + (12 + 23*(n-1)) = 23*n-10 := by omega

theorem toricChargeHom (a b u v x y : Int) : (a*u+b*v)*x+(a*v-b*u)*y = a*(u*x+v*y)+b*(v*x-u*y) := by grind

#print axioms dualRankDeficiency
#print axioms tightContraction
#print axioms deletionWithSlack
#print axioms actualRepresentatives
#print axioms outsideUpperBound
#print axioms weightedRawUnit
#print axioms firstBeforeSecond
#print axioms separatedDepths
#print axioms oneCommonSlotOnly
#print axioms toricChargeHom
end Bgs.SpectralMatroidQuota
