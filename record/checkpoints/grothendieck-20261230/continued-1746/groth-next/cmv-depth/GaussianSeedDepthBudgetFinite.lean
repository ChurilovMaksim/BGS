import Lean

/-! Finite algebraic kernels for Gaussian-seed depth determinant budgets. The Dirichlet
integral, Cauchy--Binet matrix identity, concentration and analytic logarithm statements
remain in the paper, and are not asserted as formalized. -/
namespace Bgs.GaussianSeedDepthBudgetFinite

def rising (n : Nat) : Nat → Nat
  | 0 => 1
  | j+1 => rising n j * (n+j)

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fact n

theorem risingFactorial (n j : Nat) :
    fact n * rising (n+1) j = fact (n+j) := by
  induction j with
  | zero => simp [rising]
  | succ j ih =>
    simp only [rising]
    rw [← Nat.mul_assoc, ih]
    have he : n + 1 + j = n+j+1 := by omega
    rw [he]
    change fact (n+j) * (n+j+1) = (n+j+1)*fact (n+j)
    exact Nat.mul_comm _ _

def mass : List Rat → Rat
  | [] => 0
  | a::as => a+mass as

def productSurvival : List Rat → Rat
  | [] => 1
  | a::as => (1-a)*productSurvival as

theorem oneMinusProductLeMass (l : List Rat)
    (h : ∀ a ∈ l, 0 ≤ a ∧ a ≤ 1) : 1 - productSurvival l ≤ mass l := by
  induction l with
  | nil => simp [productSurvival,mass]; grind
  | cons a as ih =>
    have ha := h a (by simp)
    have ht := ih (fun x hx => h x (by simp [hx]))
    have hp : 0 ≤ mass as := by
      have hg : ∀ x ∈ as, 0 ≤ x := fun x hx => (h x (by simp [hx])).1
      clear ih ht ha h
      induction as with
      | nil => simp [mass]
      | cons x xs ih =>
        simp only [mass]
        exact Rat.add_nonneg (hg x (by simp)) (ih (fun y hy => hg y (by simp [hy])))
    have hm := Rat.mul_nonneg (show 0 ≤ 1-a by grind) (show 0 ≤ mass as - (1-productSurvival as) by grind)
    have ham := Rat.mul_nonneg ha.1 hp
    simp only [productSurvival,mass]
    grind

/-- The nonnegative weighted energy cannot exceed maximal weight times the unweighted sum. -/
def weighted (w a : List Rat) : Rat :=
  match w,a with
  | [],_ => 0
  | _,[] => 0
  | x::xs,y::ys => x*y+weighted xs ys

theorem weightedBound (w a : List Rat) (M : Rat)
    (hM : 0 ≤ M) (hw : ∀ x ∈ w, x ≤ M)
    (ha : ∀ x ∈ a, 0 ≤ x) : weighted w a ≤ M*mass a := by
  induction w generalizing a with
  | nil =>
    induction a with
    | nil => simp [weighted,mass]
    | cons x xs ih =>
      have hx := ha x (by simp)
      have ht := ih (fun y hy => ha y (by simp [hy]))
      have hp := Rat.mul_nonneg hM hx
      simp only [weighted,mass] at *
      grind
  | cons x xs ih =>
    cases a with
    | nil => simp [weighted,mass]
    | cons y ys =>
      have hxy := Rat.mul_nonneg (show 0 ≤ M-x by have := hw x (by simp); grind) (ha y (by simp))
      have ht := ih ys (fun u hu => hw u (by simp [hu])) (fun v hv => ha v (by simp [hv]))
      simp only [weighted,mass]
      grind

/-- Independent exponential centered fourth cumulant. -/
theorem exponentialCumulant : (9:Rat)-3*1*1=6 := by grind

/-- Sum of inclusion masses of a fixed-cardinality subset mixture. -/
def sumOfRows (j : Rat) (l : List Rat) : Rat := l.foldr (fun p a => j*p+a) 0

theorem fixedCardinalityMass (j : Rat) (l : List Rat) : sumOfRows j l = j*mass l := by
  induction l with
  | nil => simp [sumOfRows,mass]
  | cons a as ih => simp only [sumOfRows,List.foldr_cons,mass] at *; grind

/-- If the entropy correction and determinant deficit exhaust the total budget,
any positive prefix lower bound yields the corresponding deficit obstruction. -/
theorem prefixBudgetObstruction (D H part total : Rat)
    (ht : total=D+H) (hp : part ≤ total) : part-H ≤ D := by grind

/-- Adaptive block cubic control: q_b <= L*a, q_b^2 <= L*Q_b. -/
theorem adaptiveBlockCubic (q L a Q : Rat) (hq : 0 ≤ q)
    (hL : 0 ≤ L) (ha : 0 ≤ a) (hbound : q ≤ L*a)
    (hsquare : q*q ≤ L*Q) : q*q*q ≤ L*L*a*Q := by
  have hq2 := Rat.mul_nonneg hq hq
  have hLa := Rat.mul_nonneg hL ha
  have hfirst := Rat.mul_nonneg (show 0 ≤ L*a-q by grind) hq2
  have hsecond := Rat.mul_nonneg hLa (show 0 ≤ L*Q-q*q by grind)
  grind

/-- Summability of second-order reference semigroup remainders follows from the maximum clock. -/
theorem squareLeMaximum (r e : Rat) (hr : 0 ≤ r) (he : r ≤ e) : r*r ≤ e*r := by
  have h := Rat.mul_nonneg (show 0 ≤ e-r by grind) hr
  grind

def terminalValue (a : Rat) : List Rat → Rat
  | [] => a
  | b::bs => terminalValue b bs

def diffs (a : Rat) : List Rat → Rat
  | [] => 0
  | b::bs => b-a+diffs b bs

/-- Exact backward-test telescoping at arbitrary finite mesh. -/
theorem telescopeDifferences (a : Rat) (l : List Rat) : diffs a l = terminalValue a l-a := by
  induction l generalizing a with
  | nil => simp [diffs,terminalValue]; grind
  | cons b bs ih => simp only [diffs,terminalValue,ih]; grind

/-- The discrete slope of triangular reflection energy is the cumulative log-radius sum. -/
def triangle : List Rat → Rat
  | [] => 0
  | a::as => (↑(as.length+1):Rat)*a+triangle as

theorem triangleAppend (l : List Rat) (b : Rat) :
    triangle (l++[b]) = triangle l+mass l+b := by
  induction l with
  | nil => simp [triangle,mass]; grind
  | cons a as ih =>
    simp only [List.cons_append,triangle,mass,List.length_append,List.length_cons,List.length_nil,ih]
    grind

#print axioms triangleAppend
#print axioms adaptiveBlockCubic
#print axioms squareLeMaximum
#print axioms telescopeDifferences
#print axioms risingFactorial
#print axioms oneMinusProductLeMass
#print axioms weightedBound
#print axioms exponentialCumulant
#print axioms fixedCardinalityMass
#print axioms prefixBudgetObstruction
end Bgs.GaussianSeedDepthBudgetFinite
