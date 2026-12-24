import Mathlib

/-!
Exact integral relifting of a finite affine return path into a specified
full-twist character class. The general lifting lemma only uses an additive
lattice, an injective endpoint defect and an injective lattice scaling; the
literal Pell matrix's endpoint defect is proved injective for every positive
period. The deck recentering uses the exact affine recurrence, with no
approximation and no restriction of the jump lengths.

This is the finite algebraic input of the untruncated zero-deck argument;
no analytic convergence, Weyl sign identity, Bloch character orthogonality,
operator contraction or spectral limit is asserted here.
-/

set_option autoImplicit false

namespace Bgs.NativeUniqueDeckRelift

section Abstract
variable {M : Type*} [AddCommGroup M]

/-- The linear iterate, in physical propagation order. -/
def linearPower (A : M →+ M) (w : M) : ℕ → M
  | 0 => w
  | j+1 => A (linearPower A w j)

/-- Exact affine path with a prescribed integral jump at every time. -/
def run (A : M →+ M) (u : ℕ → M) (w : M) : ℕ → M
  | 0 => w
  | j+1 => A (run A u w j) + u j

/-- The linear period endpoint displacement, i.e. (A^m-I)w. -/
def defect (A : M →+ M) (m : ℕ) (w : M) : M :=
  linearPower A w m - w

/-- All intermediate relift shifts are the exact propagated shifts. -/
theorem run_shift (A : M →+ M) (u : ℕ → M) (w y : M) (N : ℤ)
    (m : ℕ) : run A u (w+N•y) m = run A u w m + N•linearPower A y m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [run, linearPower, ih, map_add, map_zsmul]
    abel

/-- Endpoint deck changes by (A^m-I)y when the initial representative
is shifted by Ny. -/
theorem endpoint_shift (A : M →+ M) (u : ℕ → M) (w y : M)
    (N : ℤ) (m : ℕ) :
    run A u (w+N•y) m - (w+N•y) = (run A u w m-w) + N•defect A m y := by
  rw [run_shift, defect, smul_sub]
  abel

/-- Exact equality between character selection and the lifted endpoint
condition, for each individual possible relift. -/
theorem relift_iff (A : M →+ M) (u : ℕ → M) (w b κ y : M)
    (N : ℤ) (m : ℕ) (hN : Function.Injective (fun v : M => N•v))
    (hb : run A u w m-w=N•b) :
    run A u (w+N•y) m-(w+N•y)=N•κ ↔ b+defect A m y=κ := by
  rw [endpoint_shift, hb, ← smul_add]
  constructor
  · intro he
    exact hN he
  · exact congrArg (fun v : M => N•v)

/-- A finite path selected by the full character class has exactly one
integral relift to the specified deck. No coprimality or finite-group
surjectivity is needed. Conversely, an exactly relifted path supplies the
character condition. -/
theorem selected_iff_unique_relift (A : M →+ M) (u : ℕ → M)
    (w b κ : M) (N : ℤ) (m : ℕ)
    (hN : Function.Injective (fun v : M => N•v))
    (hD : Function.Injective (defect A m))
    (hb : run A u w m-w=N•b) :
    (∃ y : M, b+defect A m y=κ) ↔
      ∃! y : M, run A u (w+N•y) m-(w+N•y)=N•κ := by
  constructor
  · rintro ⟨y, hy⟩
    refine ⟨y, (relift_iff A u w b κ y N m hN hb).2 hy, ?_⟩
    intro z hz
    apply hD
    exact add_left_cancel (((relift_iff A u w b κ z N m hN hb).1 hz).trans hy.symm)
  · rintro ⟨y, hy, _⟩
    exact ⟨y, (relift_iff A u w b κ y N m hN hb).1 hy⟩

/-- Affine deck recentering is exact at every time, not just the endpoint. -/
theorem run_add_jumps (A : M →+ M) (u v : ℕ → M) (w z : M)
    (m : ℕ) : run A (fun j => u j+v j) (w+z) m = run A u w m+run A v z m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [run, ih, map_add]
    abel

/-- Inserting a deck recurrence ending at -Nκ turns exactly the selected
lifted displacement Nκ into an integer-closed affine path. -/
theorem recentered_closed_iff (A : M →+ M) (u v : ℕ → M) (w κ : M)
    (N : ℤ) (m : ℕ) (hc : run A v 0 m=-(N•κ)) :
    run A (fun j => u j+v j) w m=w ↔ run A u w m-w=N•κ := by
  have h : run A (fun j => u j+v j) w m = run A u w m+run A v 0 m := by
    simpa only [add_zero] using run_add_jumps A u v w 0 m
  rw [h,hc]
  constructor
  · intro he
    calc
      run A u w m-w = (run A u w m+ -(N•κ))-w+N•κ := by abel
      _ = N•κ := by rw [he,sub_self,zero_add]
  · intro he
    calc
      run A u w m+ -(N•κ) = w+(run A u w m-w) + -(N•κ) := by abel
      _ = w := by rw [he,add_assoc,add_neg_cancel,add_zero]

end Abstract

section Literal

abbrev V := ℤ × ℤ

/-- Native Fourier-label automorphism A=Sᵀ. -/
def nativeA : V →+ V where
  toFun w := (3*w.1+2*w.2,4*w.1+3*w.2)
  map_zero' := by decide
  map_add' x y := by
    apply Prod.ext
    · change 3*(x.1+y.1)+2*(x.2+y.2)=(3*x.1+2*x.2)+(3*y.1+2*y.2)
      ring
    · change 4*(x.1+y.1)+3*(x.2+y.2)=(4*x.1+3*x.2)+(4*y.1+3*y.2)
      ring

/-- A^m has entries (a,b;2b,a), with a²-2b²=1. -/
def pellCoeff : ℕ → ℤ × ℤ
  | 0 => (1,0)
  | m+1 => (3*(pellCoeff m).1+4*(pellCoeff m).2,
             2*(pellCoeff m).1+3*(pellCoeff m).2)

theorem native_power (w : V) (m : ℕ) :
    linearPower nativeA w m =
      ((pellCoeff m).1*w.1+(pellCoeff m).2*w.2,
        2*(pellCoeff m).2*w.1+(pellCoeff m).1*w.2) := by
  induction m with
  | zero => simp [linearPower,pellCoeff]
  | succ m ih =>
    change nativeA (linearPower nativeA w m) =
      ((pellCoeff (m+1)).1*w.1+(pellCoeff (m+1)).2*w.2,
        2*(pellCoeff (m+1)).2*w.1+(pellCoeff (m+1)).1*w.2)
    rw [ih]
    apply Prod.ext <;> simp [nativeA,pellCoeff] <;> ring

theorem pell_identity (m : ℕ) : (pellCoeff m).1^2-2*(pellCoeff m).2^2=1 := by
  induction m with
  | zero => decide
  | succ m ih =>
    change (3*(pellCoeff m).1+4*(pellCoeff m).2)^2-
      2*(2*(pellCoeff m).1+3*(pellCoeff m).2)^2=1
    calc
      _ = (pellCoeff m).1^2-2*(pellCoeff m).2^2 := by ring
      _ = 1 := ih

theorem pell_nonnegative (m : ℕ) : 1 ≤ (pellCoeff m).1 ∧ 0 ≤ (pellCoeff m).2 := by
  induction m with
  | zero => decide
  | succ m ih =>
    change 1 ≤ 3*(pellCoeff m).1+4*(pellCoeff m).2 ∧
      0 ≤ 2*(pellCoeff m).1+3*(pellCoeff m).2
    obtain ⟨ha,hb⟩ := ih
    constructor <;> omega

theorem pell_trace_positive (m : ℕ) (hm : 0 < m) : 1 < (pellCoeff m).1 := by
  cases m with
  | zero => omega
  | succ m =>
    change 1<3*(pellCoeff m).1+4*(pellCoeff m).2
    obtain ⟨ha,hb⟩ := pell_nonnegative m
    omega

/-- det(A^m-I) = 2-2a_m is nonzero at every positive integer period. -/
theorem native_defect_determinant (m : ℕ) (hm : 0 < m) :
    ((pellCoeff m).1-1)^2-2*(pellCoeff m).2^2 ≠ 0 := by
  have h := pell_identity m
  have hp := pell_trace_positive m hm
  have heq : ((pellCoeff m).1-1)^2-2*(pellCoeff m).2^2 =
      2-2*(pellCoeff m).1 := by
    calc
      _ = ((pellCoeff m).1^2-2*(pellCoeff m).2^2)-2*(pellCoeff m).1+1 := by ring
      _ = _ := by rw [h]; ring
  intro hz
  rw [heq] at hz
  omega

/-- All positive periods have a unique integral relift in the literal
Pell lattice. This establishes injectivity, not surjectivity. -/
theorem native_defect_injective (m : ℕ) (hm : 0 < m) :
    Function.Injective (defect nativeA m) := by
  intro x y h
  let a := (pellCoeff m).1
  let b := (pellCoeff m).2
  have hd : (a-1)^2-2*b^2 ≠ 0 := native_defect_determinant m hm
  simp only [defect,native_power] at h
  have hx := congrArg Prod.fst h
  have hy := congrArg Prod.snd h
  change a*x.1+b*x.2-x.1=a*y.1+b*y.2-y.1 at hx
  change 2*b*x.1+a*x.2-x.2=2*b*y.1+a*y.2-y.2 at hy
  let X := x.1-y.1
  let Y := x.2-y.2
  have h1 : (a-1)*X+b*Y=0 := by
    calc
      _ = (a*x.1+b*x.2-x.1)-(a*y.1+b*y.2-y.1) := by dsimp [X,Y]; ring
      _ = 0 := sub_eq_zero.mpr hx
  have h2 : 2*b*X+(a-1)*Y=0 := by
    calc
      _ = (2*b*x.1+a*x.2-x.2)-(2*b*y.1+a*y.2-y.2) := by dsimp [X,Y]; ring
      _ = 0 := sub_eq_zero.mpr hy
  have hX : ((a-1)^2-2*b^2)*X=0 := by
    calc
      _ = (a-1)*((a-1)*X+b*Y)-b*(2*b*X+(a-1)*Y) := by ring
      _ = 0 := by simp [h1,h2]
  have hY : ((a-1)^2-2*b^2)*Y=0 := by
    calc
      _ = (a-1)*(2*b*X+(a-1)*Y)-2*b*((a-1)*X+b*Y) := by ring
      _ = 0 := by simp [h1,h2]
  have hX0 : X=0 := (mul_eq_zero.mp hX).resolve_left hd
  have hY0 : Y=0 := (mul_eq_zero.mp hY).resolve_left hd
  exact Prod.ext (sub_eq_zero.mp hX0) (sub_eq_zero.mp hY0)

private theorem scale_injective (N : ℤ) (hN : N≠0) :
    Function.Injective (fun w : V => N•w) := by
  intro x y h
  have hx := congrArg Prod.fst h
  have hy := congrArg Prod.snd h
  change N•x.1=N•y.1 at hx
  change N•x.2=N•y.2 at hy
  simp only [Int.zsmul_eq_mul] at hx hy
  apply Prod.ext
  · apply sub_eq_zero.mp
    have hh : N*(x.1-y.1)=0 := by rw [mul_sub,hx,sub_self]
    exact (mul_eq_zero.mp hh).resolve_left hN
  · apply sub_eq_zero.mp
    have hh : N*(x.2-y.2)=0 := by rw [mul_sub,hy,sub_self]
    exact (mul_eq_zero.mp hh).resolve_left hN

/-- Native arbitrary-jump all-period exact character selection: existence
of a character-lattice shift is equivalent to exactly one relift with the
chosen endpoint. No restriction on N/m other than N nonzero, m positive. -/
theorem native_selected_iff_unique_relift (u : ℕ → V) (w b κ : V)
    (N : ℤ) (m : ℕ) (hN : N≠0) (hm : 0 < m)
    (hb : run nativeA u w m-w=N•b) :
    (∃ y : V, b+defect nativeA m y=κ) ↔
      ∃! y : V, run nativeA u (w+N•y) m-(w+N•y)=N•κ :=
  selected_iff_unique_relift nativeA u w b κ N m (scale_injective N hN)
    (native_defect_injective m hm) hb

end Literal

#print axioms run_shift
#print axioms endpoint_shift
#print axioms selected_iff_unique_relift
#print axioms recentered_closed_iff
#print axioms native_defect_determinant
#print axioms native_defect_injective
#print axioms native_selected_iff_unique_relift

end Bgs.NativeUniqueDeckRelift
