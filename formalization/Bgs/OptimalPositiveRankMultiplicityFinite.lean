import Lean

/-! BGS-TRACE-2014. Scope: the abstract terminal-anchor inequalities, the
all-length suffix-price identity, finite cyclic packing countercontrols,
and exact scalar coefficient/algebra checks. Neither unitary spectral
interlacing nor any limiting point process is formalized in this file. -/
namespace Bgs.OptimalPositiveRankMultiplicityFinite

/-- Coincident outer output labels pin a maximal tie to the last input. -/
theorem terminalAnchor (first last terminal : Int)
    (hu : first ≤ terminal) (hl : terminal ≤ last) (h : first = last) :
    first = terminal := by omega

/-- One further repeated point contradicts strict ordering of the input. -/
theorem noLongerTie (first last terminal following : Int)
    (hu : first ≤ terminal) (hl : following ≤ last)
    (hi : terminal < following) : first ≠ last := by omega

def weighted (q : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => q*x + weighted (q+1) xs

def suffixSum : List Nat → Nat
  | [] => 0
  | x :: xs => (x+xs.sum) + suffixSum xs

theorem weightedShift (xs : List Nat) (q : Nat) :
    weighted (q+1) xs = weighted q xs + xs.sum := by
  induction xs generalizing q with
  | nil => simp [weighted]
  | cons h t ih =>
    simp only [weighted, List.sum_cons]
    have w := ih (q+1)
    rw [w, Nat.add_mul]
    omega

/-- Total separate motion to the block terminal uses gap weights 1,...,r. -/
theorem suffixEqualsWeighted (xs : List Nat) : suffixSum xs = weighted 1 xs := by
  induction xs with
  | nil => rfl
  | cons h t ih =>
    simp only [suffixSum, weighted, Nat.one_mul]
    rw [ih, weightedShift t 1]
    omega

theorem sineClusterPower (r : Nat) : (r+1)*r+r+1 = (r+1)^2 := by grind

theorem priceSecondCoefficientNumerator (nu e : Rat) :
    (nu+3)*e-(nu+2)*e=e := by grind

/-- The d=3 leading sine coefficient after dividing by π⁶: rational Fourier
moment determinant times the gap-simplex integral of Vandermonde squared. -/
theorem triplePalmLeading :
    (16:Rat)*(1/12)*(1/80-1/144)*(1/2)
      *((1/4)*(1/840)+(1/4)*(1/1120)+(1/16)*(1/840)) = 1/453600 := by grind

def selected (n mask : Nat) : List Nat := (List.range n).filter (mask.testBit ·)

def compatible (n d : Nat) (starts : List Nat) : Bool :=
  starts.all fun i => starts.all fun j =>
    i == j || decide (d ≤ (j+n-i)%n)

def price (hs : List Nat) (d j : Nat) : Nat :=
  ((List.range (d-1)).map fun k => (k+1)*hs[(j+k)%hs.length]!).sum

def capacity (hs : List Nat) (d budget : Nat) : Nat :=
  ((List.range (2^hs.length)).map (fun mask =>
    let js := selected hs.length mask
    if compatible hs.length d js && decide ((js.map (price hs d)).sum ≤ budget)
    then js.length else 0)).foldl max 0

set_option maxRecDepth 8192 in
theorem tripleDirectionAdverse :
    capacity [1,2,3] 3 4 = 0 ∧ capacity [3,2,1] 3 4 = 1 := by decide

theorem cyclicVertexOverlap :
    compatible 8 3 [7,0] = false ∧ compatible 8 3 [7,2] = true := by decide

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem quadrupleClock :
    capacity [1,1,1,1,1,1,1,1] 4 11 = 1 ∧
    capacity [1,1,1,1,1,1,1,1] 4 12 = 2 := by decide

end Bgs.OptimalPositiveRankMultiplicityFinite
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.terminalAnchor
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.noLongerTie
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.weightedShift
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.suffixEqualsWeighted
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.sineClusterPower
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.priceSecondCoefficientNumerator
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.triplePalmLeading
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.tripleDirectionAdverse
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.cyclicVertexOverlap
#print axioms Bgs.OptimalPositiveRankMultiplicityFinite.quadrupleClock
