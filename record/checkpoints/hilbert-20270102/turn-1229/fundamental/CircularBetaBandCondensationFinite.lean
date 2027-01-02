import Lean

/-! Exact finite proof kernels for the moving-beta variational, packet and concentration laws.
No formal claim about continuous log gas, integration, or a full asymptotic LDP in Lean. -/
namespace Bgs.CircularBetaBandCondensationFinite

theorem orderedDistinct (k : Nat) : k*(k-1)+k=k*k := by
  cases k with
  | zero => rfl
  | succ k => simp; grind

theorem complementaryLabels (L k R : Nat) (N:Nat) (hn:N=L*k+R) :
    N*N = L*L*k*k+2*L*k*R+R*R := by grind

theorem partialTrackExponentGap (L k R : Nat) :
    (L*k+R)^2=L*(L*k*k+2*k*R)+R^2 := by grind

theorem multiplicityExponentBound (L k R : Nat) :
    L*(L*k*(k-1)+2*k*R) ≤ (L*k+R)^2 := by
  have hc:=orderedDistinct k
  cases k with
  | zero => simp
  | succ k => simp; grind

theorem omissionAtFixedDegree (q r N : Nat) : q*(N-r)≤q*N := by
  exact Nat.mul_le_mul_left q (Nat.sub_le _ _)

theorem conditionedNonnegativeExcess (a h q off extra : Rat)
    (x : h*q+off+extra≤a) (k : 0≤extra) : off ≤ a-h*q := by grind

theorem cutoffCost (q x df e : Rat) (h:x≤q-df+e) (hx:x≥q-e) :
    df≤2*e := by grind

theorem nearPairSandwich (q d v e : Rat) (a:v≤q-d+e) (b:q≤v+e) :
    d≤2*e := by grind

theorem coarseAverageDominates (a c m : Rat) (ha:a≤c) (hb:c≤m) :
    m-a≥0 := by grind

theorem jitterExpectation (f d h v : Rat) :
    (f+h*d-v)+(f-h*d-v)=2*(f-v) := by grind

theorem twoScaleTiltSubcritical (s t x : Rat) (ht:t≤s) (hx:0≤x) :
    (t-s)*x ≤ 0 := by
  have h:=Rat.mul_nonneg (show 0≤s-t by grind) hx
  grind

theorem twoScaleTiltSupercritical (s t x : Rat) (ht:t≥s) (hx:x≤1) :
    (t-s)*x ≤ t-s := by
  have h:=Rat.mul_nonneg (show 0≤t-s by grind) (show 0≤1-x by grind)
  grind

theorem criticalAllLevels (s x : Rat) : (s-s)*x=0 := by grind

theorem oneClusterFraction (k n a : Rat) (h : k=a*n) : k*k=a*a*n*n := by grind

theorem twoDifferentClustersSamePairCost : (3:Rat)^2+(4:Rat)^2=(5:Rat)^2 := by grind

theorem determinantBlockSavings (a b k s : Rat) (ha : a≤ b-s*k) : b-a≥s*k := by grind

theorem capsuleHighMass (total near far cap subtract : Rat)
    (h : total≤cap*near+far-subtract) (h2 : subtract≥0) : total-far≤cap*near := by grind

theorem lowerOccSquareTail (xs : List Nat) (q : Nat) (h : ∀ a ∈ xs, a≤q) :
    (xs.map (fun x => x*x)).sum ≤ q*xs.sum := by
  induction xs with
  | nil => simp
  | cons x r ih =>
    have h0 := h x (by simp)
    have h1 := ih (by intro a ha; exact h a (by simp [ha]))
    have h2 := Nat.mul_le_mul_right x h0
    simp [Nat.mul_add]; omega

#print axioms orderedDistinct
#print axioms complementaryLabels
#print axioms partialTrackExponentGap
#print axioms multiplicityExponentBound
#print axioms omissionAtFixedDegree
#print axioms conditionedNonnegativeExcess
#print axioms cutoffCost
#print axioms nearPairSandwich
#print axioms coarseAverageDominates
#print axioms jitterExpectation
#print axioms twoScaleTiltSubcritical
#print axioms twoScaleTiltSupercritical
#print axioms criticalAllLevels
#print axioms oneClusterFraction
#print axioms twoDifferentClustersSamePairCost
#print axioms determinantBlockSavings
#print axioms capsuleHighMass
#print axioms lowerOccSquareTail
end Bgs.CircularBetaBandCondensationFinite
