import Std
/- Finite algebra of the growing-order proof 6b7deb73: correlated copied
   emissions, positive tilted moments, and uniform cutoff estimates. -/
namespace BGS.NativeGrowingScalarMomentLadderFinite

/-- Finite signed emission for a discrete measure; individual coefficients
    may be negative. Recursive word mass uses the same coordinates r times. -/
def emit : List Int → Int
  | [] => 0
  | x :: xs => x + emit xs

def row (x : Int) : List Int → List Int
  | [] => []
  | y :: ys => (x*y) :: row x ys

def joint (xs ys : List Int) : List Int :=
  xs.flatMap (fun x => row x ys)

theorem emit_append (xs ys : List Int) : emit (xs++ys) = emit xs + emit ys := by
  induction xs with
  | nil => simp [emit]
  | cons h xs ih => simp only [List.cons_append,emit,ih]; omega

theorem emit_row (x : Int) (ys : List Int) : emit (row x ys) = x*emit ys := by
  induction ys with
  | nil => simp [row,emit]
  | cons h ys ih => simp only [row,emit,ih,Int.mul_add]

theorem emit_joint (xs ys : List Int) : emit (joint xs ys)=emit xs*emit ys := by
  induction xs with
  | nil => simp [joint,emit]
  | cons x xs ih =>
    change emit ((row x ys)++(joint xs ys))=(x+emit xs)*emit ys
    rw [emit_append,emit_row,ih,Int.add_mul]

def replicas (xs : List Int) : Nat → List Int
  | 0 => [1]
  | n+1 => joint xs (replicas xs n)

theorem sameScalarPower (xs : List Int) (n : Nat) :
    emit (replicas xs n)=(emit xs)^n := by
  induction n with
  | zero => simp [replicas,emit]
  | succ n ih => simp [replicas,emit_joint,ih,Int.pow_succ,Int.mul_comm]

def moment (r : Nat) : List Nat → Nat
 | [] => 0
 | x :: xs => x^r + moment r xs

def high (cut : Nat) : List Nat → Nat
 | [] => 0
 | x :: xs => (if cut < x then 1 else 0) + high cut xs

/-- The factor on the dominant term is exactly the *preceding moment*.
    The outlier term is weighted only by the genuine single-value cap. -/
theorem oneStep (xs : List Nat) (r cut cap : Nat) (hcap : ∀ x ∈ xs, x≤cap) :
    moment (r+1) xs ≤ cut*moment r xs + cap^(r+1)*high cut xs := by
  induction xs with
  | nil => simp [high,moment]
  | cons x xs ih =>
    have hx : x≤cap := hcap x (by simp)
    have h₁ : ∀ j ∈ xs, j≤cap := fun j hj => hcap j (by simp [hj])
    have ht := ih h₁
    by_cases large : cut<x
    · have hpow : x^(r+1) ≤ cap^(r+1) := Nat.pow_le_pow_left hx _
      simp only [moment,high,if_pos large,Nat.mul_add,Nat.mul_one]
      omega
    · have hsmall : x≤cut := by omega
      have hpow : x^(r+1) ≤ cut*x^r := by
        rw [Nat.pow_succ, Nat.mul_comm (x^r) x]
        exact Nat.mul_le_mul_right _ hsmall
      simp only [moment,high,if_neg large,Nat.zero_add,Nat.mul_add]
      omega

/-- Two-point covariance behind all real size-bias interpolation:
    increasing weights and increasing tests have same-sign increments. -/
theorem covariancePair (x y f g : Int) (h : (x≤y ∧ f≤g) ∨ (y≤x ∧ g≤f)) :
    0 ≤ (y-x)*(g-f) := by
  rcases h with h | h
  · exact Int.mul_nonneg (by omega) (by omega)
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

end BGS.NativeGrowingScalarMomentLadderFinite
