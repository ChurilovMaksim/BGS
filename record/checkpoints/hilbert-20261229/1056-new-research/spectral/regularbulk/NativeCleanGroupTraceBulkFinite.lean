import Lean

/-! Finite algebraic kernels for the scalar-relator argument, signed spectator weights,
root-of-unity cancellation, and clipping exception counts. The dynamical trace and
Ehrenfest inequalities are not asserted to be formalized. -/
namespace Bgs.CleanGroupTraceBulk

/-- The projective relator phase disappears for any equal tensor degrees. -/
theorem balancedPhaseLedger (n : Int) (p : Nat) : (p:Int)*n-(p:Int)*n=0 := by omega

/-- A scalar section rephasing adds an exact signed coboundary exponent. -/
theorem cocycleRephase (x y z xy yz xyz : Int) :
  (x+y-xy)+(xy+z-xyz)=(y+z-yz)+(x+yz-xyz) := by omega

/-- Bernoulli's finite polynomial margin after clearing denominators; it yields
the threshold r=o(N²), not merely r=o(N), for the class trace power. -/
theorem powerDeficit (a b k : Nat) (hab : a≤b) :
  b^(k+1)-a^(k+1)≤(k+1)*(b-a)*b^k := by
  have aux : ∀j, b^(j+1)≤a^(j+1)+(j+1)*(b-a)*b^j := by
    intro j
    induction j with
    | zero => simp; omega
    | succ j ih =>
      have hp : a^(j+1)≤b^(j+1) := Nat.pow_le_pow_left hab _
      have d : b=a+(b-a) := by omega
      have m := Nat.mul_le_mul_right b ih
      have n := Nat.mul_le_mul_right (b-a) hp
      have id₁ : (a^(j+1)+(j+1)*(b-a)*b^j)*b
        = a^(j+1)*a+a^(j+1)*(b-a)+(j+1)*(b-a)*b^(j+1) := by
        rw [Nat.add_mul,Nat.pow_succ b j]; have eq : a^(j+1)*b=a^(j+1)*a+a^(j+1)*(b-a) := by rw [←Nat.mul_add]; exact congrArg (fun t => a^(j+1)*t) d
        rw [eq]; grind
      have id₂ : (j+1+1)*(b-a)*b^(j+1)=(j+1)*(b-a)*b^(j+1)+(b-a)*b^(j+1) := by grind
      rw [id₁] at m
      rw [Nat.pow_succ b (j+1),Nat.pow_succ a (j+1),id₂]
      have ne : a^(j+1)*(b-a)≤(b-a)*b^(j+1) := by simpa [Nat.mul_comm] using n
      omega
  have h := aux k
  omega

/-- Exceeding a strict singular-subspace floor forces a positive-average floor. -/
theorem twoProjectionLoss (first second eps : Nat)
  (h₁ : first≤2*eps) (h₂ : second≤4*eps) : first+second≤6*eps := by omega

/-- The rank of a telescoped list of implementation errors is budgeted additively. -/
theorem clippedRankList (rs : List Nat) (b : Nat) (h : ∀r∈rs,r≤b) : rs.sum≤rs.length*b := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    have hr := h r (by simp)
    have ht := ih (fun x hx=>h x (by simp [hx])); simp [Nat.succ_mul];omega

end Bgs.CleanGroupTraceBulk
#print axioms Bgs.CleanGroupTraceBulk.balancedPhaseLedger
#print axioms Bgs.CleanGroupTraceBulk.cocycleRephase
#print axioms Bgs.CleanGroupTraceBulk.powerDeficit
#print axioms Bgs.CleanGroupTraceBulk.twoProjectionLoss
#print axioms Bgs.CleanGroupTraceBulk.clippedRankList
