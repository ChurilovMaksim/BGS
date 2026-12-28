import Std
namespace BGS.NativeCorrelatedTensorEntropyFinite
/-- Each tuple is (chosen overlap numerator, corresponding row maximum). -/
def choices : List (Nat × Nat) → Nat
| [] => 1
| (a,_)::xs => a * choices xs

def maxima : List (Nat × Nat) → Nat
| [] => 1
| (_,b)::xs => b * maxima xs

theorem productBound (xs : List (Nat × Nat)) (h : ∀p∈xs,p.1≤p.2) :
    choices xs ≤ maxima xs := by
  induction xs with
  | nil => simp [choices,maxima]
  | cons p xs ih =>
    rcases p with ⟨a,b⟩
    have hab := h (a,b) (by simp)
    exact Nat.mul_le_mul hab (ih (fun q hq => h q (by simp [hq])))

/-- Selecting one attained local maximum per copy attains the product maximum,
with no statistical independence hypothesis on the selected bases. -/
theorem productAttainment (xs : List (Nat × Nat)) (h : ∀p∈xs,p.1=p.2) :
    choices xs = maxima xs := by
  induction xs with
  | nil => simp [choices,maxima]
  | cons p xs ih =>
    rcases p with ⟨a,b⟩
    have hab : a=b := h (a,b) (by simp)
    have ht := ih (fun q hq => h q (by simp [hq]))
    simp [choices,maxima,hab,ht]

/-- Copies accumulate extensive entropy costs with each local lower bound k. -/
theorem sumFloor (xs : List Nat) (k : Nat) (h : ∀x∈xs,k≤x) :
    xs.length*k≤xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    simpa [Nat.add_mul,Nat.add_comm] using Nat.add_le_add hx ht

/-- Two proof draws of the *whole vector* have the same averaged observable. -/
theorem doubledMean (a b total : Int) (h : a=b) (sumBound : total≤a+b) :
    total≤2*a := by omega

/-- Bounded-memory mutual-information budget in cleared nats units. -/
theorem memorySubtraction (ent after memory floor : Int)
    (h : ent≤after+memory) (hFloor : floor≤ent) : floor-memory≤after := by omega

/-- State-output bound by trace of the POVM effect. -/
theorem likelihoodCeiling (signal trace dim den : Nat) (hs : signal≤trace)
    (href : trace*den=dim) : signal*den≤dim := href ▸ Nat.mul_le_mul_right den hs
end BGS.NativeCorrelatedTensorEntropyFinite
