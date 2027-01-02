import Lean

/-! Exact discrete constituents of the two critical clock law and the disjoint-duration
sieve. The limiting argument and transcendence specialization are not formalized here. -/
namespace Bgs.CriticalDurationLevelFinite

theorem independentCoordinateSigns (a b : Int) (ha : a<0) (hb : 0<b) :
    a≠b ∧ a≠0 ∧ b≠0 := by omega

theorem weightedParityUnequal (a b u v : Int) (ha : a<0) (hb : 0<b)
    (hu : 0<u) (hv : 0≤v) : a*u≠b*v := by
  have h1:=Int.mul_neg_of_neg_of_pos ha hu
  have h2:=Int.mul_nonneg (Int.le_of_lt hb) hv
  omega

theorem sieveDistinctSlots (d e p q r s : Int)
    (h : e-d≥5) (hx : -1≤q-(p-d)) (hx' : q-(p-d)≤1)
    (hy : -1≤r-(p-e)) (hy' : r-(p-e)≤1)
    (hq : 2*s=q-r) : 0<s := by omega

theorem adjacentPhysicalThreshold (m q ℓ : Int) (h : 2*ℓ=m+q) :
    2*(ℓ+1)=m+(q+2) := by omega

theorem oppositePolaritySurvives (a b c d t : Int) (ht : 0<t)
    (ha : a≤ -2*t) (hb : 2*t≤b)
    (hc : -t≤c ∧ c≤t) (hd : -t≤d ∧ d≤t) :
    a+c<0 ∧ b+d>0 := by omega

theorem sectorSieveDensity (good bad n : Nat)
    (ht : good+bad=n) (hb : 2*bad≤n) : n≤2*good := by omega

theorem coneTailBoundsScaled : 0< 25*33-4*6*16-8*33 ∧ 4*4<33 := by decide

theorem geometricLowerShiftBudget (L : Int) (h : 112≤L) :
    4*25*(L-1) - 25*25*9 - 9*(L+3+25) ≥ 8*225 := by omega

theorem exactCoprimeDoubling (a b q : Int) (h : (2*q+1)∣2*(a-b)) :
    (2*q+1)∣(a-b) := by
  obtain ⟨e,he⟩:=h
  refine ⟨(q+1)*e-(a-b), ?_⟩
  have h1 : (q+1)*(2*(a-b))=(q+1)*((2*q+1)*e) := congrArg (fun x:Int => (q+1)*x) he
  grind

theorem twoSlotsSameAddress (d u s ε : Int) :
    (d-2*u+ε-s)+s=d+ε-2*u := by omega

theorem actualFrontStepIsShell (s0 s1 s2 : Int) :
    (s0-s1)+(s1-s2)=s0-s2 := by omega

end Bgs.CriticalDurationLevelFinite
