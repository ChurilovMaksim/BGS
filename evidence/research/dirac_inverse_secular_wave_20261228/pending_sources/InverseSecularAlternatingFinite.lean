import Lean

/-! Finite rational algebra of TRACE-2071. We formalize the Heron identity,
its use in the purity surplus, the extension to arbitrary remaining weights,
the neighbor square cap and sharp configurations. The convex chord estimate,
Euler beta/divided-difference representation on the circle, real-exponent
Rényi extremization and the native Floquet simplicity input are analytical
parts of the accompanying proof, not asserted to be formalized in this file. -/
namespace Bgs.InverseSecularAlternatingFinite

/-- Cross-multiplied Heron identity for three squared amplitudes. -/
theorem triangleSurplusIdentity (a b c : Rat) :
  (a*a+b*b+c*c)*(a*a+b*b+c*c)-2*(a*a*a*a+b*b*b*b+c*c*c*c) =
  (a+b+c)*(-a+b+c)*(a-b+c)*(a+b-c) := by grind

/-- The nonnegative triangle factors give the square-purity bound. -/
theorem triangleSquareCap (a b c : Rat) (h0 : 0 ≤ a+b+c)
    (h1 : 0 ≤ -a+b+c) (h2 : 0 ≤ a-b+c) (h3 : 0 ≤ a+b-c) :
    2*(a*a*a*a+b*b*b*b+c*c*c*c) ≤ (a*a+b*b+c*c)*(a*a+b*b+c*c) := by
  have h := Rat.mul_nonneg (Rat.mul_nonneg (Rat.mul_nonneg h0 h1) h2) h3
  have i := triangleSurplusIdentity a b c
  grind

/-- A new squared mass no larger than twice the previous total cannot
    reduce the surplus. -/
theorem addMassCap (s t x : Rat) (hb : 2*t ≤ s*s) (hx : 0 ≤ x)
    (hxmax : 0 ≤ 2*s-x) : 2*(t+x*x) ≤ (s+x)*(s+x) := by
  have h := Rat.mul_nonneg hx hxmax
  grind

/-- Every further squared amplitude may be appended, retaining the cap. -/
def Admissible (s : Rat) : List Rat → Prop
  | [] => True
  | x :: xs => 0 ≤ x ∧ 0 ≤ 2*s-x ∧ Admissible (s+x) xs

def Final (s t : Rat) : List Rat → Rat × Rat
  | [] => (s,t)
  | x :: xs => Final (s+x) (t+x*x) xs

theorem listCap (xs : List Rat) (s t : Rat) (hb : 2*t ≤ s*s)
    (hc : Admissible s xs) :
    2*(Final s t xs).2 ≤ (Final s t xs).1*(Final s t xs).1 := by
  induction xs generalizing s t with
  | nil => exact hb
  | cons x xs ih =>
    change 0 ≤ x ∧ 0 ≤ 2*s-x ∧ Admissible (s+x) xs at hc
    exact ih (s+x) (t+x*x) (addMassCap s t x hb hc.1 hc.2.1) hc.2.2

/-- Counterpart of (b+c)^2 <= 2(b^2+c^2). -/
theorem adjacentSquares (b c : Rat) : (b+c)*(b+c) ≤ 2*(b*b+c*c) := by
  by_cases he : b ≤ c
  · have hn : 0 ≤ c-b := by grind
    have h := Rat.mul_nonneg hn hn
    grind
  · have hn : 0 ≤ b-c := by grind
    have h := Rat.mul_nonneg hn hn
    grind

/-- Strictly positive odd alternating sums solve the three-cycle edge
    equations through their three adjacent half-sums. -/
theorem threeCycleIdentity (a b c : Rat) :
  (a+b-c)+(c+a-b)=2*a ∧ (a+b-c)+(b+c-a)=2*b ∧
  (b+c-a)+(c+a-b)=2*c := by grind

/-- Alternating amplitude sum on a contiguous finite window. -/
def alt : List Rat → Rat
  | [] => 0
  | x :: xs => x - alt xs

def EvenTail : List Rat → Prop
  | [] => True
  | [_] => False
  | _ :: _ :: xs => EvenTail xs

/-- The append sign is positive for an even tail. -/
theorem altEvenAppend (a : Rat) : (xs : List Rat) → EvenTail xs →
    alt (xs ++ [a]) = alt xs + a
  | [], _ => by simp only [List.nil_append, alt]; grind
  | [_], h => False.elim h
  | x :: y :: xs, h => by
    change x - (y - alt (xs ++ [a])) = (x - (y - alt xs)) + a
    rw [altEvenAppend a xs h]
    grind

/-- For an odd cycle, the two full alternating sums at adjacent starting
nodes add to twice their common endpoint. Positivity is supplied by the
analytical divided-difference theorem, not assumed as a Lean axiom. -/
theorem oddCycleAdjacentSum (a : Rat) (xs : List Rat) (h : EvenTail xs) :
    alt (a :: xs) + alt (xs ++ [a]) = 2*a := by
  rw [altEvenAppend a xs h]
  change a - alt xs + (alt xs + a) = 2*a
  grind

/-- The selected cyclic independent-set squares use at most twice the
incident edge-square budget, counted once by the complementary nodes. -/
theorem independentSquareBudget (selected incident other : Rat)
    (hs : selected ≤ 2*incident) (hc : incident ≤ other) :
    3*selected ≤ 2*(selected+other) := by grind

/-- Sharp pair and triple limiting rational moments. -/
theorem sharpExamples :
  (1:Rat)/2*((1:Rat)/2)+(1:Rat)/2*((1:Rat)/2)=1/2 ∧
  (2:Rat)/3*((2:Rat)/3)+2*((1:Rat)/6)*((1:Rat)/6)=1/2 ∧
  ((2:Rat)/3)^3+2*((1:Rat)/6)^3=11/36 := by native_decide

end Bgs.InverseSecularAlternatingFinite
