import Std
/-! Exact finite constituent kernels; the Hölder/W6 estimates are analytic dependencies. -/
namespace Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite

abbrev V := Int × Int
def add (x y : V) : V := (x.1+y.1, x.2+y.2)
def zero : V := (0,0)
def iter (A : V → V) : Nat → V → V
  | 0, x => x
  | n+1, x => A (iter A n x)
def poly (A : V → V) : Nat → V → V
  | 0, _ => zero
  | n+1, x => add (poly A n x) (iter A n x)

/-- (A-I)P_k(A)=A^k-I, with no division and for an arbitrary integral linear map. -/
theorem geometricTelescoping (A : V → V) (az : A zero=zero)
    (lin : ∀ u v, A (add u v)=add (A u) (A v)) (k : Nat) (x : V) :
    add (A (poly A k x)) x = add (poly A k x) (iter A k x) := by
  induction k with
  | zero => simp only [poly, iter, az]
  | succ k ih =>
    have u := congrArg Prod.fst ih
    have v := congrArg Prod.snd ih
    simp only [add] at u v
    rw [poly, iter, lin]
    apply Prod.ext <;> simp only [add] at * <;> omega

/-- Finite comparison of each quotient fiber with their average, with exact integer weights. -/
def mass {α : Type} (w : α → Nat) : List α → Nat
  | [] => 0
  | a::r => w a+mass w r

theorem fiberUpper {α : Type} (w : α → Nat) (x : α) (a : Nat) (l : List α)
    (cmp : ∀ y ∈ l, w x ≤ a*w y) :
    l.length*w x ≤ a*mass w l := by
  induction l with
  | nil => simp [mass]
  | cons y ys ih =>
    have hy := cmp y (by simp)
    have ht := ih (fun z hz => cmp z (by simp [hz]))
    simp only [List.length_cons, mass, Nat.succ_mul, Nat.mul_add]
    omega

theorem fiberLower {α : Type} (w : α → Nat) (x : α) (a : Nat) (l : List α)
    (cmp : ∀ y ∈ l, w y ≤ a*w x) :
    mass w l ≤ l.length*(a*w x) := by
  induction l with
  | nil => simp [mass]
  | cons y ys ih =>
    have hy := cmp y (by simp)
    have ht := ih (fun z hz => cmp z (by simp [hz]))
    simp only [List.length_cons, mass, Nat.succ_mul]
    omega

/-- Exact coset Gram positivity: components are Gaussian-integer coset sums. -/
def gram : List V → Int
  | [] => 0
  | w::s => w.1*w.1+w.2*w.2+gram s

theorem gramNonneg (s : List V) : 0 ≤ gram s := by
  induction s with
  | nil => simp [gram]
  | cons w s ih =>
    have hx : 0 ≤ w.1*w.1 := by
      by_cases h : 0 ≤ w.1
      · exact Int.mul_nonneg h h
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    have hy : 0 ≤ w.2*w.2 := by
      by_cases h : 0 ≤ w.2
      · exact Int.mul_nonneg h h
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    simp only [gram]
    omega

theorem retainedLower (s : List V) (r diag bound : Int)
    (exactGram : r+diag=gram s) (hdiag : diag≤bound) : -bound≤r := by
  have hp := gramNonneg s
  omega

end Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite

#print axioms Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite.geometricTelescoping
#print axioms Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite.fiberUpper
#print axioms Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite.fiberLower
#print axioms Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite.gramNonneg
#print axioms Bgs.NativeCyclotomicLocalizedLiftSignedCompensationFinite.retainedLower
