import Std
/-! Finite kernels of ordinal orbit coloring; no analytic asymptotic or W6 estimate is asserted. -/
namespace Bgs.W6Ordinal

/-- Genuine orbits can have at most one owner (primitive or double) in the whole open band. -/
theorem uniqueOwner {N d m n : Nat} (hm₁ : N<m) (hm₂ : m<2*N)
    (hn₁ : N<n) (hn₂ : n<2*N) (om : d=m ∨ 2*d=m) (on' : d=n ∨ 2*d=n) : m=n := by
  omega

theorem smallUnowned {d m : Nat} (hm : 0 < m) (hdiv : d ∣ m)
    (one : d≠m) (two : 2*d≠m) : 3*d ≤ m := by
  obtain ⟨k,hk⟩:=hdiv
  have h : 3 ≤ k := by
    by_cases hn : 3 ≤ k
    · exact hn
    · have hor : k=0 ∨ k=1 ∨ k=2 := by omega
      rcases hor with hh|hh|hh
      · simp [hh] at hk; omega
      · simp [hh] at hk; omega
      · simp [hh] at hk; omega
  have hm' := Nat.mul_le_mul_right d h
  simpa [hk,Nat.mul_comm] using hm'

/-- Add an indivisible bounded atom to a least-loaded color; every prefix stays balanced. -/
def load {k : Nat} (x : Fin k → Nat) (i : Fin k) (v : Nat) (j : Fin k) : Nat :=
  if j=i then x j + v else x j

theorem greedyPrefix {k t v : Nat} {x : Fin k → Nat} {i : Fin k}
    (balanced : ∀ a b, x a ≤ x b+t) (least : ∀ a, x i ≤ x a)
    (hv : v ≤ t) (a b : Fin k) : load x i v a ≤ load x i v b+t := by
  by_cases ha : a=i <;> by_cases hb : b=i
  · simp [load,ha,hb]
  · have := least b; simp [load,ha,hb]; omega
  · have := balanced a i; simp [load,ha,hb]; omega
  · simpa [load,ha,hb] using balanced a b

/-- Exact summation by parts for an ordered sequence of prefix discrepancies and test values. -/
def firstValue : List (Int × Int) → Int
  | [] => 0
  | x :: _ => x.2

def applied (prev : Int) : List (Int × Int) → Int
  | [] => 0
  | x :: xs => (x.1-prev)*x.2+applied x.1 xs

def variationForm : List (Int × Int) → Int
  | [] => 0
  | x :: xs => x.1*(x.2-firstValue xs)+variationForm xs

theorem angularAbel (xs : List (Int×Int)) (prev : Int) :
    applied prev xs = variationForm xs - prev * firstValue xs := by
  induction xs generalizing prev with
  | nil => simp [applied,variationForm,firstValue]
  | cons x xs ih =>
    rw [applied, variationForm, firstValue, ih]
    simp only [Int.sub_mul, Int.mul_sub]
    omega

/-- An exponential bound at each occupied slot tensorizes at the full profile order. -/
theorem slotDominance (xs : List (Nat×Nat)) (D : Nat)
    (h : ∀ x ∈ xs, D*x.1≤x.2) :
    D^xs.length*(xs.map Prod.fst).prod ≤ (xs.map Prod.snd).prod := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx:=h x (by simp)
    have ht:=ih (fun u hu => h u (by simp [hu]))
    have hp:=Nat.mul_le_mul hx ht
    simpa [Nat.pow_succ,Nat.mul_comm,Nat.mul_left_comm,Nat.mul_assoc] using hp

end Bgs.W6Ordinal
#print axioms Bgs.W6Ordinal.uniqueOwner
#print axioms Bgs.W6Ordinal.smallUnowned
#print axioms Bgs.W6Ordinal.greedyPrefix
#print axioms Bgs.W6Ordinal.angularAbel
#print axioms Bgs.W6Ordinal.slotDominance
