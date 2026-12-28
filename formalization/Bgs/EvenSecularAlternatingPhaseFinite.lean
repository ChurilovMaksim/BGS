import Lean

/-! Scoped finite kernels for the augmented even reciprocal-secular inverse.

The odd-block endpoint formula below holds for arbitrary finite paths of adjacent edge
masses. The parity-cuts theorem treats an arbitrary list of positive or zero even cluster
sizes. These are precisely the obstruction used in the compactness argument. Additional
rational lemmas implement the Christoffel constant-mode recovery and the two-dimensional
kernel determinants. Real analytic inversion, positivity of the Toeplitz matrix and
global covering theory are not asserted by this file. -/
namespace Bgs.EvenSecularAlternatingPhaseFinite

def alt : List Rat → Rat
  | [] => 0
  | x :: xs => x - alt xs

def pairSums (b : Rat) : List (Rat × Rat) → List Rat
  | [] => []
  | (c,d)::xs => (b+c) :: (c+d) :: pairSums d xs

def endpoint (b : Rat) : List (Rat × Rat) → Rat
  | [] => b
  | (_,d)::xs => endpoint d xs

/-- Two consecutive adjacent-edge sums cancel the intermediate edge exactly. -/
theorem alternatingPairPath (edges : List (Rat × Rat)) (b : Rat) :
    alt (pairSums b edges) = b - endpoint b edges := by
  induction edges generalizing b with
  | nil => simp only [pairSums, alt, endpoint]; grind
  | cons cd xs ih =>
    rcases cd with ⟨c,d⟩
    simp only [pairSums, endpoint, alt, ih]
    grind

/-- The signed mass of a contiguous odd block equals the two boundary edge masses. -/
theorem oddBlockBoundary (edges : List (Rat × Rat)) (a b : Rat) :
    alt ((a+b)::pairSums b edges) = a + endpoint b edges := by
  simp only [alt, alternatingPairPath]
  grind

theorem positiveOddCluster (edges : List (Rat × Rat)) (a b : Rat)
    (ha : 0 < a) (hh : 0 < endpoint b edges) :
    0 < alt ((a+b)::pairSums b edges) := by
  rw [oddBlockBoundary]
  grind

def survivingCuts (k : Nat) : List Nat → List Nat
  | [] => [k]
  | s::ss => k :: survivingCuts (k+s) ss

/-- Between surviving cyclic gaps all collisions occur in blocks. Even blocks cannot
change the parity of the surviving gap index, including a cut at a nonzero anchor. -/
theorem evenBlockCutParity (ss : List Nat) (k j : Nat)
    (he : ∀ s ∈ ss, s % 2 = 0) (hj : j ∈ survivingCuts k ss) : j % 2 = k % 2 := by
  induction ss generalizing k with
  | nil =>
    simp [survivingCuts] at hj
    omega
  | cons s ss ih =>
    simp only [survivingCuts, List.mem_cons] at hj
    rcases hj with hj | hj
    · omega
    · have hp : s % 2 = 0 := he s (by simp)
      have hr : ∀ x ∈ ss, x % 2 = 0 := fun x hx => he x (by simp [hx])
      have h := ih (k+s) hr hj
      omega

/-- A positive Christoffel average detects the missing zeroth component. -/
theorem recoveredZeroMode (mean mass sigma : Rat)
    (hm : 0 < mean) (hc : sigma = 2*mean*mass) (hz : sigma = 0) : mass = 0 := by
  by_cases hp : 0 < mass
  · have h := Rat.mul_pos hm hp
    grind
  · by_cases hn : mass < 0
    · have hneg : 0 < -mass := by grind
      have h := Rat.mul_pos hm hneg
      grind
    · grind

/-- The parity mean rows distinguish the second kernel direction. -/
theorem parityChartDet (ue uo rho : Rat) (h : ue-uo=2*rho) (hr : rho=1) :
    1*ue-1*uo=2 := by grind

/-- Independent determinant of the anchoring and alternating rows on that direction. -/
theorem anchoredChartDet (s t k : Rat) (h : s=2*k) : 1*s-0*t=2*k := by grind

/-- Any target collision with no surviving odd gaps has phase zero; the opposite
case gives the total period. This statement does not postulate strict nodal spacing. -/
theorem phaseBoundaryAlternative (odd even period : Rat) (ht : odd+even=period)
    (h : odd=0 ∨ even=0) : odd=0 ∨ odd=period := by grind

end Bgs.EvenSecularAlternatingPhaseFinite
