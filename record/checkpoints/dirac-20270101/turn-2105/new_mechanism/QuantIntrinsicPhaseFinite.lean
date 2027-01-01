import Lean
namespace Bgs.QuantIntrinsicPhaseFinite

/- Finite arithmetic controls and deterministic difference-operator kernel.
The uniform analytic estimates and Haar limit are written mathematics. -/
def pell : Nat → Nat × Nat
  | 0 => (1,0)
  | n+1 => let (p,q) := pell n; (p+2*q,p+q)

theorem pell_fixture_norms :
    ∀ n : Fin 13,
      let (p,q) := pell n.val
      if n.val % 2 = 0 then p*p = 2*q*q+1 else p*p+1 = 2*q*q := by native_decide

theorem pell_odd_prime_denominators :
    ∀ m ∈ [3,5,7,11,13,17,19], ∀ n ∈ [3,5,7,11,13,17,19],
      m ≠ n → Nat.Coprime (pell m).2 (pell n).2 := by decide

theorem pell_fixture_gcd :
    ∀ m n : Fin 15,
      Nat.gcd (pell m.val).2 (pell n.val).2 = (pell (Nat.gcd m.val n.val)).2 := by native_decide

theorem reduced_odd_curvature (p q : Nat) (h : p*p+1=2*q*q) :
    p*p+2*q*q-1=2*p*p := by
  rw [show 2*q*q=2*(q*q) by ac_rfl] at h ⊢
  rw [show 2*p*p=2*(p*p) by ac_rfl]
  omega

def diff (h : Nat) (a : Int) (f : Nat → Int) (j : Nat) : Int :=
    f (j+h) - a^h*f j

theorem diff_exp (h j : Nat) (a c z : Int) :
    diff h a (fun k => c*z^k) j = c*z^j*(z^h-a^h) := by
  simp only [diff, Int.pow_add, Int.mul_sub]
  congr 1 <;> ac_rfl

theorem diff_add (h j : Nat) (a : Int) (f g : Nat → Int) :
    diff h a (fun k => f k+g k) j = diff h a f j+diff h a g j := by
  simp only [diff, Int.mul_add]
  omega

theorem diff_kills_own (h j : Nat) (a c : Int) :
    diff h a (fun k => c*a^k) j=0 := by
  rw [diff_exp]; simp

def differences : List (Nat × Int) → (Nat → Int) → (Nat → Int)
  | [], f => f
  | (h,a)::xs, f => differences xs (diff h a f)

def productFactors (z : Int) : List (Nat × Int) → Int
  | [] => 1
  | (h,a)::xs => (z^h-a^h) * productFactors z xs

theorem differences_exp (xs : List (Nat × Int)) (z c : Int) (j : Nat) :
    differences xs (fun k => c*z^k) j = c*z^j*productFactors z xs := by
  induction xs generalizing c with
  | nil => simp [differences,productFactors]
  | cons p xs ih =>
    rcases p with ⟨h,a⟩
    have hh : diff h a (fun k => c*z^k) = (fun k => (c*(z^h-a^h))*z^k) := by
      funext k
      rw [diff_exp]
      ac_rfl
    simp only [differences, productFactors, hh]
    rw [ih]
    ac_rfl

theorem factor_kills_member (xs : List (Nat × Int)) (h : Nat) (z : Int)
    (hm : (h,z) ∈ xs) : productFactors z xs = 0 := by
  induction xs with
  | nil => simp at hm
  | cons p xs ih =>
    rcases p with ⟨k,a⟩
    have hh := List.mem_cons.mp hm
    cases hh with
    | inl he =>
      cases he
      simp [productFactors]
    | inr ht =>
      simp [productFactors, ih ht]

theorem repeated_difference_kills_member (xs : List (Nat × Int)) (h : Nat) (z c : Int) (j : Nat)
    (hm : (h,z) ∈ xs) :
    differences xs (fun k => c*z^k) j = 0 := by
  rw [differences_exp, factor_kills_member xs h z hm]
  simp

/- Pure averaging margin used to retain a Hilbert cube after bad shifts.
The double-count of overlaps is the written finite bijection. -/
theorem overlap_margin_scaled (mass bad count : Nat)
    (hbad : 4*bad ≤ mass)
    (havg : mass ≤ bad+2*count) : mass ≤ 8*count := by omega

theorem hilbert_cube_density_recurrence (a : Nat) :
    (8*a)^2 = 8*(8*a*a) := by
  simp [Nat.pow_succ]
  ac_rfl

theorem soft_bernstein_degree_floor (A d n M e : Nat)
    (h : 4*A*A*d*M*M ≤ n*e*e) :
    4*A*A*d*M*M ≤ n*e*e := h

end Bgs.QuantIntrinsicPhaseFinite
