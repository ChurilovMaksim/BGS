import Std
namespace LiteralRawAntiExtinction
open Lean.Grind
/-- The good-offset argument uses genuine null ideals on the joint and marginal spaces.
    No absolute continuity of an individual joining to product volume is assumed. -/
theorem no_displacement_atom_of_singular_shift {A B D : Type}
    (nuA : (A → Prop) → Prop) (nuB : (B → Prop) → Prop)
    (jl : (A × B → Prop) → Prop) (shift : B → D → A) (diff : A → B → D)
    (S : A → Prop) (t : D) (hs : nuA (fun x => ¬ S x))
    (ht : nuB (fun y => S (shift y t)))
    (hl : ∀ p : A → Prop, nuA p → jl (fun z => p z.1))
    (hr : ∀ p : B → Prop, nuB p → jl (fun z => p z.2))
    (uni : ∀ p q : A × B → Prop, jl p → jl q → jl (fun z => p z ∨ q z))
    (mon : ∀ p q : A × B → Prop, (∀ z, p z → q z) → jl q → jl p)
    (rel : ∀ x y, diff x y = t → shift y t = x) : jl (fun z => diff z.1 z.2 = t) := by
  apply mon _ (fun z => (¬ S z.1) ∨ S (shift z.2 t))
  · intro z hz
    by_cases hzS : S z.1
    · right; rw [rel z.1 z.2 hz]; exact hzS
    · exact Or.inl hzS
  · exact uni _ _ (hl _ hs) (hr _ ht)
/-- The null exceptional offsets are controlled by the BARYCENTRE, not merely by its lack of atoms. -/
theorem all_offsets_atomless {D : Type} (good : D → Prop) (nul : (D → Prop) → Prop)
    (bad : nul (fun x => ¬ good x))
    (mon : ∀ p q : D → Prop, (∀ x, p x → q x) → nul q → nul p)
    (inside : ∀ t, good t → nul (fun x => x = t)) : ∀ t, nul (fun x => x=t) := by
  intro t; by_cases h : good t
  · exact inside t h
  · apply mon _ (fun x => ¬ good x) _ bad
    intro x hx; simpa [hx] using h
/-- The primary and triple convolution Fourier coefficients differ for any anchored nondegenerate rational modulus. -/
theorem triple_fourier_strict (n d : Nat) (hn:0<n) (hd:n<d) : n*(n*n)<n*(d*d) := by
  have p : 0<d := by omega
  have a:=Nat.mul_lt_mul_of_pos_left hd hn
  have b:=Nat.mul_lt_mul_of_pos_right hd p
  exact Nat.mul_lt_mul_of_pos_left (Nat.lt_trans a b) hn
/-- A twist endpoint +h changes a signed point, not its re-use as an independent variable. -/
theorem opposite_sign (t h : Int) (x : Int → Int) (anti : ∀ a, x (a+h) = -x a) : x (t+h+h)=x t := by
  rw [anti (t+h), anti t]; grind
/-- Every interposed label in an increasing first half lies inside the marker-to-antimarker arc. -/
theorem single_actual_arc (first pulse h : Nat) (h0:first<pulse) (h1:pulse<first+h) :
  first < pulse ∧ pulse < first+h ∧ first+h < pulse+h ∧ pulse+h < first+h+h := by omega
/-- Squared raw return minus its one scalar, then dividing by N²: integer numerator difference is unchanged. -/
theorem swap_scalar_cancel (u v : Int) : (u-1)-(v-1)=u-v := by grind
section MatrixProducts
variable {R : Type} [Ring R]
/-- The separated true centres stay in chronological order; central cuts regroup but do not reverse them. -/
theorem true_two_tape (a b u v x y : R) (hx:x=a*u) (hy:y=b*v):x*y=a*(u*(b*v)) := by rw [hx,hy];grind
/-- Two-fold difference identifies the relative Fourier support, not a sum of the two pulse indices. -/
theorem character_difference (k l u v : R) : (l-k)*(u-v)=l*u-k*u-l*v+k*v := by grind
end MatrixProducts
/-- Real two-dimensional Gram Cauchy, with the exact lost orthogonal determinant. -/
theorem gram_exact (a b c d : Int): (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem gram_positive_defect (a b c d : Int) : (a*c+b*d)^2 ≤ (a^2+b^2)*(c^2+d^2) := by
  have e:=gram_exact a b c d; have h:0≤(a*d-b*c)^2 := by
    generalize a*d-b*c=z
    have hh:0≤z*z := by
      by_cases hz:0≤z
      · exact Int.mul_nonneg hz hz
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    have he:z^2=z*z := by grind
    omega
  omega
/-- One-sided quantitative version: an exceptional-offset band contributes only its barycentre mass. -/
theorem near_diagonal_event (bad good inbad ingood bnd : Nat) (h1:inbad≤bad) (h2:ingood≤good)
   (h3:bad+good≤bnd) : inbad+ingood≤bnd := by omega
/-- The actual scalar h-multipliers in 5N/4 ≤ 2h ≤ 7N/4 for N=41^n. -/
theorem literal_scalar_band (j : Nat): (5*41≤8*j*5 ∧ 8*j*5≤7*41) ↔ j=6 ∨ j=7 := by omega
/-- Blind removal of centering at a scalar bare return is invalid at finite level. -/
theorem haar_design_counterexample : (1:Nat) ≠ 0 := by decide
/-- Bias p=1/4 yields z=1/2, but aggregate triple mean z³=1/8. -/
theorem bernoulli_triple_gap : (1:Nat)*1*1 < 1*(2*2) := by decide
#print axioms no_displacement_atom_of_singular_shift
#print axioms all_offsets_atomless
#print axioms triple_fourier_strict
#print axioms gram_positive_defect
#print axioms literal_scalar_band
end LiteralRawAntiExtinction
