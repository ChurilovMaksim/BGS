import Std

/-! Narrow finite elementary constituents of the collective column-zero
canonical reduction. These do not formalize the native operator norm gaps,
permutation subspace analytic proof, Haar/Schatten theorem, or BGS. -/
namespace Bgs.RawCollectiveColumnZeroFinite

/-- Variable-endpoint nested loss keeps the original squared loss scale. -/
theorem variableNestedLoss (l1 l2 r1 r2 : Nat)
    (h1 : r1≤l1) (h2 : r2≤2*l1+2*l2) : r1+r2≤3*(l1+l2) := by omega

/-- A fixed finite-rank budget stays the same when taking identical
nth-power Schatten bounds across n factors (integer product shadow). -/
theorem productCap (xs : List Nat) (C : Nat) (h : ∀ a∈xs, a≤C) :
    xs.prod≤C^xs.length := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈as, x≤C := by
      intro x hx
      exact h x (by simp [hx])
    have hh := Nat.mul_le_mul ha (ih ht)
    simp only [List.prod_cons,List.length_cons,Nat.pow_succ]
    simpa [Nat.mul_comm C (C^as.length)] using hh

/-- An odd centered modular residue is not fixed by sign reversal unless zero. -/
theorem oddSelfOpposite (c N : Nat) (hc : c<N) (hodd : N%2=1)
    (h : (c+c)%N=0) : c=0 := by
  by_cases ht : c+c<N
  · rw [Nat.mod_eq_of_lt ht] at h
    omega
  · have hlt : c+c-N<N := by omega
    have he : c+c=(c+c-N)+N := by omega
    rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt] at h
    omega

/-- The factor 2 occurring for equal offsets of a transposed pair is
injective modulo odd N on centered representative indices. -/
theorem oddDoubleInject (a b N : Nat) (ha : a<N) (hb : b<N)
    (hodd : N%2=1) (hh : (a+a)%N=(b+b)%N) : a=b := by
  by_cases h : a+a<N
  · by_cases k : b+b<N
    · rw [Nat.mod_eq_of_lt h,Nat.mod_eq_of_lt k] at hh
      omega
    · have hlt : b+b-N<N := by omega
      have he : b+b=(b+b-N)+N := by omega
      rw [Nat.mod_eq_of_lt h,he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt] at hh
      omega
  · have hlt : a+a-N<N := by omega
    have he : a+a=(a+a-N)+N := by omega
    by_cases k : b+b<N
    · rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt,Nat.mod_eq_of_lt k] at hh
      omega
    · have hlt' : b+b-N<N := by omega
      have he' : b+b=(b+b-N)+N := by omega
      rw [he,Nat.add_mod_right,Nat.mod_eq_of_lt hlt,he',Nat.add_mod_right,Nat.mod_eq_of_lt hlt'] at hh
      omega

/-- If the invariant part costs at most half the norm budget, the
complement retains at least half the total normalized mass. -/
theorem complementMass (total inv rest : Nat) (h : total=inv+rest)
    (hi : 2*inv≤total) : total≤2*rest := by omega

/-- A noncommuting seam permutation has one fewer free cycle. -/
theorem cyclePower (N c r : Nat) (hn : 1≤N) (hc : c<r) :
    N^c*N≤N^r := by
  rw [← Nat.pow_succ]
  exact Nat.pow_le_pow_right hn (by omega)

/-- Opposite-pair offset contributions cancel from the collective total,
leaving exactly the singleton signed sum (integer additive shadow). -/
theorem oppositePairSum (xs : List Int) :
    (xs.map (fun x=>x+(-x))).sum=0 := by
  induction xs with
  | nil => simp
  | cons a as ih =>
    simp [ih]
    change a + (-a) = 0
    omega

/-- A local sparse-refinement counterexample's rational invariant
coefficient is nonzero (unitary 3/5,4/5 constituent, not native). -/
theorem sparseCounterexampleCoefficient :
    (3*4*4*4*4*3 : Nat) = 2304 ∧ 0 < (2304 : Nat) := by decide

/-- A fixed raw per-clock budget before canonical N² normalization. -/
theorem canonicalBudget (clockCount B N : Nat) (h : clockCount≤N) :
    clockCount*B≤N*B := Nat.mul_le_mul_right _ h

end Bgs.RawCollectiveColumnZeroFinite
#print axioms Bgs.RawCollectiveColumnZeroFinite.variableNestedLoss
#print axioms Bgs.RawCollectiveColumnZeroFinite.productCap
#print axioms Bgs.RawCollectiveColumnZeroFinite.oddSelfOpposite
#print axioms Bgs.RawCollectiveColumnZeroFinite.oddDoubleInject
#print axioms Bgs.RawCollectiveColumnZeroFinite.complementMass
#print axioms Bgs.RawCollectiveColumnZeroFinite.cyclePower
#print axioms Bgs.RawCollectiveColumnZeroFinite.oppositePairSum
#print axioms Bgs.RawCollectiveColumnZeroFinite.sparseCounterexampleCoefficient
#print axioms Bgs.RawCollectiveColumnZeroFinite.canonicalBudget
