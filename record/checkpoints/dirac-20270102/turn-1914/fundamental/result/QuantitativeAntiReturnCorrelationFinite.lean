import Std
/-! Finite kernels only: good/bad integration with integer weights,
barycentre domination, the actual small-tower cost and an information countercontrol.
The Gibbs/exotic semiclassical arguments and the full theorem are not formalized. -/
namespace BGS.QuantitativeAntiReturnCorrelationFinite

structure Row where
  mass : Nat
  nearMass : Nat
  good : Bool

def corr : List Row → Nat
 | [] => 0
 | q :: qs => q.mass * q.nearMass + corr qs
def total : List Row → Nat
 | [] => 0
 | q :: qs => q.mass + total qs
def bad : List Row → Nat
 | [] => 0
 | q :: qs => (if q.good then 0 else q.mass) + bad qs

/-- Finite correlation inequality without independence of conditional samples. -/
theorem combine (g b : Nat) (qs : List Row)
    (h : ∀ q ∈ qs, q.nearMass ≤ (if q.good then g else b)) :
    corr qs ≤ g * total qs + b * bad qs := by
  induction qs with
  | nil => simp [corr,total,bad]
  | cons q qs ih =>
    have hq := h q (by simp)
    have ht := ih (fun x hx => h x (by simp [hx]))
    cases e : q.good with
    | true =>
      simp [e] at hq
      have hh := Nat.mul_le_mul_left q.mass hq
      simp only [corr,total,bad,e,ite_true,Nat.zero_add,Nat.mul_add]
      rw [Nat.mul_comm q.mass g] at hh
      omega
    | false =>
      simp [e] at hq
      have hh := Nat.mul_le_mul_left q.mass hq
      simp only [corr,total,bad,e,Bool.false_eq_true,ite_false,Nat.mul_add]
      rw [Nat.mul_comm q.mass b] at hh
      omega

/-- A raw averaged quantum-memory table receives its dimension cost just once. -/
theorem dominatedSum {D : Nat} (xs : List (Nat × Nat))
    (h : ∀ x ∈ xs, x.1 ≤ D * x.2) :
    (xs.map Prod.fst).sum ≤ D * (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun u hu => h u (by simp [hu]))
    simpa [List.map_cons, List.sum_cons, Nat.mul_add] using Nat.add_le_add hx ht

/-- Cyclic gap pigeonhole kernel; also handles repeated probe dates after folding. -/
theorem freeLength (xs : List Nat) (cap : Nat)
    (h : xs.sum > xs.length * cap) : ∃ t ∈ xs, t > cap := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    by_cases ha : a > cap
    · exact ⟨a,by simp,ha⟩
    · have ht : xs.sum > xs.length * cap := by
        simp only [List.sum_cons, List.length_cons, Nat.add_mul, Nat.one_mul] at h
        omega
      obtain ⟨t, hm, hv⟩ := ih ht
      exact ⟨t,by simp [hm],hv⟩

/-- At the 24th literal tower level the elementary telescoping estimate still has cost less than .01. -/
theorem actual24 : 100 * 4 * (5*41^23) * 41^24 < 10^80 := by decide
/-- The same bound above is NOT less than .001: guards against a too-early numerical rate. -/
theorem actual24Adverse : ¬ (1000 * 4 * (5*41^23) * 41^24 < 10^80) := by decide

end BGS.QuantitativeAntiReturnCorrelationFinite
