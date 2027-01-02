import Std
/-! Unconditional finite algebra only. The integrals, Hölder estimates and native chart
theorems in the companion source are NOT claimed to be formalized. -/
namespace Bgs.IndependentLower
def prefixSum (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => prefixSum f n + f n
theorem prefix_diff (f g : Nat → Int) (n : Nat) :
    prefixSum (fun i => f i - g i) n = prefixSum f n - prefixSum g n := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih => simp only [prefixSum, ih]; omega
theorem two_faces (f : Nat → Int) (a n : Nat) :
    prefixSum (fun i => f (a+i+1) - f (a+i)) n = f (a+n)-f a := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih => simp only [prefixSum, ih, Nat.add_succ, Nat.add_zero]; omega
theorem finite_strip_edge (rho : Nat → Nat → Int) (n b : Nat) :
    prefixSum (fun i => prefixSum (rho i) (b+1)) n - prefixSum (fun i => prefixSum (rho i) b) n =
    prefixSum (fun i => rho i b) n := by
  rw [← prefix_diff]; congr 1; funext i; simp only [prefixSum]; omega
theorem positive_face (f : Nat → Int) (n : Nat) (h : ∀ i, i<n → 1 ≤ f i) :
    (n:Int) ≤ prefixSum f n := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih =>
    have h1 := h n (Nat.lt_succ_self n)
    have h0 := ih (fun i hi => h i (by omega))
    simp only [prefixSum]; omega
theorem reflected_face (f : Nat → Int) (n : Nat) :
    prefixSum (fun i => -f i) n = -prefixSum f n := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih => simp only [prefixSum, ih]; omega
theorem signed_shift_boundary (f : Nat → Int) (n : Nat) :
    prefixSum (fun i => f (i+1)-f i) n = f n - f 0 := by
  simpa using two_faces f 0 n
theorem both_endpoint_budget (a b : Int) (ha:a≤74) (hb:b≤74) :
    199*(100-a)+199*(100-b)-80≥10268 := by omega
theorem marked_error_suffices (e : Int) (he:e≥5800) : e>5000 := by omega
#print axioms prefix_diff
#print axioms two_faces
#print axioms finite_strip_edge
#print axioms positive_face
#print axioms reflected_face
#print axioms signed_shift_boundary
#print axioms both_endpoint_budget
#print axioms marked_error_suffices
end Bgs.IndependentLower
