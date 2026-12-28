import Std
/-! Cleared finite rank and non-isolation kernels for operational excess.
The full-spark, Hilbert-space, Palm and random-process hypotheses stay analytic. -/
namespace BGS.OperationalExcessFinite
/-- If every deletion saving at least m columns still spans and every smaller
remaining subset is independent, its residual rank is the excess signature. -/
theorem fullSparkResidual (n m q k : Nat) (h : m+k=n) (hq : q≤n) :
    m - min m (n-q) = q-k := by omega
theorem one_surviving_direction (n m k : Nat) (h : m+k=n) (hm : 0<m) :
    m-min m (n-(k+1))=1 := by omega
/-- In a witness expansion, each pair denotes the coefficient and an
available filtered response, in common cleared nonnegative units. -/
def mass : List (Nat×Nat) → Nat
 | [] => 0
 | v::s => v.1 + mass s
def charged : List (Nat×Nat) → Nat
 | [] => 0
 | v::s => v.1*v.2 + charged s
theorem mass_times_maximum (s : List (Nat×Nat)) (b : Nat)
    (h : ∀ v ∈ s, v.2 ≤ b) : charged s ≤ mass s * b := by
  induction s with
  | nil => simp [charged,mass]
  | cons v s ih =>
    simp only [charged,mass,Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left v.1 (h v (List.Mem.head s)))
      (ih (fun u hu => h u (List.Mem.tail v hu)))
/-- A witness surviving deletion of proposed large sites forces a further
large response whenever its residual error and remaining cost cannot pay. -/
theorem surviving_witness (s : List (Nat×Nat)) (b target err : Nat)
    (h : target ≤ err + charged s) (hBudget : err+mass s*b < target) :
    ¬(∀ v ∈ s, v.2 ≤ b) := by
  intro small
  have hh := mass_times_maximum s b small
  omega
end BGS.OperationalExcessFinite
#print axioms BGS.OperationalExcessFinite.fullSparkResidual
#print axioms BGS.OperationalExcessFinite.one_surviving_direction
#print axioms BGS.OperationalExcessFinite.mass_times_maximum
#print axioms BGS.OperationalExcessFinite.surviving_witness
