import Std
namespace AllLieNorm

/-- Arithmetic core of the central-block choice. Strict quarters avoid rounding. -/
theorem balanced_step (N a x : Nat) (ha : 4*a < N) (hx : 2*x ≤ N)
    (hreach : N ≤ 4*(a+x)) : N ≤ 4*(a+x) ∧ 4*(a+x) ≤ 3*N := by omega
theorem unique_giant (N p q : Nat) (h : p+q ≤ N) (hp : N < 2*p)
    (hq : N < 2*q) : False := by omega
theorem giant_complement (N p b : Nat) (h : p+b=N) (hp : N < 2*p) :
    2*b < N := by omega
theorem majority_without_singular_cut (N d : Nat) (h : N < 2*d) : d > 0 := by omega
theorem one_shore (r p q : Nat) (hr : r ≤ p+q) : r ≤ 2*p ∨ r ≤ 2*q := by omega
theorem lower_after_center (rankLie discarded derived H : Nat)
    (ha : rankLie ≤ discarded + 1 + derived) (hb : 2*(discarded+1)+H ≤ rankLie) :
    H ≤ derived := by omega
theorem lower_after_trivial_summand (a b : Nat) : a ≤ a+b := by omega
theorem multiplicity_sq (d k : Nat) : (d*k)*(d*k)=(d*d)*(k*k) := by ac_rfl
theorem multiplicity_cap (d k H : Nat) (h : H ≤ 2*d*d) :
    H*(k*k) ≤ 2*((d*k)*(d*k)) := by
  calc
    H*(k*k) ≤ (2*d*d)*(k*k) := Nat.mul_le_mul_right _ h
    _ = 2*((d*k)*(d*k)) := by ac_rfl
theorem joint_dim_fits (D q R : Nat) (hD : D ≤ R) (hq : q ≤ 2*R) :
    D+q ≤ 3*R := by omega
theorem discriminating_anchor (total succeed clocks fails : Nat)
    (h : total=succeed+fails) (hp : 2*fails < total) (hc : 2*clocks < total)
    (hcap : succeed≤clocks) : False := by omega
/-- Central blocks may be permuted rather than individually stabilized. -/
def swap (p : Bool × Bool) : Bool × Bool := (p.2,p.1)
def meet (a b : Bool × Bool) : Bool × Bool := (a.1 && b.1,a.2 && b.2)
theorem all_permuted_central_pairs (p : Bool × Bool) :
    meet p (swap p)= meet (swap p) p := by
  rcases p with ⟨a,b⟩
  cases a <;> cases b <;> rfl
theorem not_pointwise : swap (true,false) ≠ (true,false) := by decide
theorem overshoot_balanced : 28 ≤ 4*(5+12) ∧ 4*(5+12) ≤ 3*28 := by decide
theorem giant_with_complement : 28 < 2*26 ∧ 28-26=2 ∧ 28-26≠0 := by decide
theorem polynomial_margin : 2*5<40 ∧ 2*1<5 ∧ 1<5 ∧ 2*5<200 := by decide
#print axioms balanced_step
#print axioms unique_giant
#print axioms giant_complement
#print axioms majority_without_singular_cut
#print axioms one_shore
#print axioms lower_after_center
#print axioms lower_after_trivial_summand
#print axioms multiplicity_sq
#print axioms multiplicity_cap
#print axioms joint_dim_fits
#print axioms discriminating_anchor
#print axioms all_permuted_central_pairs
#print axioms not_pointwise
#print axioms overshoot_balanced
#print axioms giant_with_complement
#print axioms polynomial_margin
end AllLieNorm
