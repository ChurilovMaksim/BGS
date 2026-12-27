import Bgs.LineGDilution

/-! TRACE-212 / TRACE-204: arbitrary-modulus norm of the quadratic Gauss
sum in LineGDilution. Its existing file formalizes completion of the
square for arbitrary modulus but explicitly leaves composite norm gap.

The following unit-inverse hypotheses, not merely nonzero hypotheses,
are required over ZMod d. In the intended odd d and unit t setting they
are supplied by invertibility of 2 and t. No CRT choice is needed. -/
set_option autoImplicit false
namespace Bgs.Trace212CompositeGauss

open Finset ComplexConjugate Bgs.LineGDilution

variable {d : ℕ} [NeZero d]

noncomputable def g (a : ZMod d) : ℂ :=
  ∑ x : ZMod d, (ψ : AddChar (ZMod d) ℂ) (a*x^2)

/-- One-variable Gauss squared norm over any modulus where 2a is a unit.
Proof by shift and primitive additive-character orthogonality;
nonzero a alone would not suffice for composite d. -/
theorem g_normSq (a b : ZMod d) (hab : 2*a*b=1) :
    g a * conj (g a) = (d : ℂ) := by
  unfold g
  rw [map_sum, sum_mul_sum]
  have hprod : ∀ x y : ZMod d,
      (ψ : AddChar (ZMod d) ℂ) (a*x^2) *
          conj ((ψ : AddChar (ZMod d) ℂ) (a*y^2)) =
        (ψ : AddChar (ZMod d) ℂ) (a*x^2-a*y^2) := by
    intro x y
    rw [← AddChar.map_neg_eq_conj, ← AddChar.map_add_eq_mul]
    congr 1
    ring
  simp_rw [hprod]
  rw [sum_comm]
  have hshift : ∀ y : ZMod d,
      (∑ x : ZMod d, (ψ : AddChar (ZMod d) ℂ) (a*x^2-a*y^2)) =
        ∑ u : ZMod d, (ψ : AddChar (ZMod d) ℂ) (a*u^2) *
          (ψ : AddChar (ZMod d) ℂ) (y*(2*a*u)) := by
    intro y
    rw [← Equiv.sum_comp (Equiv.addRight y)]
    refine sum_congr rfl (fun u _ => ?_)
    rw [← AddChar.map_add_eq_mul]
    congr 1
    simp only [Equiv.coe_addRight]
    ring
  simp_rw [hshift]
  rw [sum_comm]
  simp_rw [← mul_sum]
  have horth : ∀ u : ZMod d,
      (∑ y : ZMod d, (ψ : AddChar (ZMod d) ℂ) (y*(2*a*u))) =
      if u=0 then (d : ℂ) else 0 := by
    intro u
    rw [AddChar.sum_mulShift _ (ZMod.isPrimitive_stdAddChar d), ZMod.card]
    by_cases hu : u=0
    · simp [hu]
    · have hunit : 2*a*u ≠ 0 := by
        intro hz
        apply hu
        calc
          u = (2*a*b)*u := by rw [hab, one_mul]
          _ = b*(2*a*u) := by ring
          _ = 0 := by rw [hz, mul_zero]
      simp [hu, hunit]
  simp_rw [horth]
  simp

/-- Product factorization of the two-coordinate norm form. -/
theorem G_zero_split (t : ZMod d) : G t 0 = g (-t)*g (2*t) := by
  unfold G g
  rw [sum_mul_sum, ← Fintype.sum_prod_type']
  refine sum_congr rfl (fun γ _ => ?_)
  rw [← AddChar.map_add_eq_mul]
  congr 1
  simp only [Nm, trmul, Prod.fst_zero, Prod.snd_zero]
  ring

/-- Exact norm-square product with explicit inverses of 2 and t. -/
theorem G_zero_normSq (t tb c : ZMod d)
    (ht : t*tb=1) (hc : 2*c=1) :
    conj (G t 0)*G t 0 = (d : ℂ)^2 := by
  have h1 : 2*(-t)*(-(tb*c))=1 := by
    calc
      _ = (t*tb)*(2*c) := by ring
      _ = _ := by simp [ht,hc]
  have h2 : 2*(2*t)*(tb*c*c)=1 := by
    calc
      _ = (t*tb)*(2*c)*(2*c) := by ring
      _ = _ := by simp [ht,hc]
  rw [G_zero_split, map_mul]
  have e1 := g_normSq (-t) (-(tb*c)) h1
  have e2 := g_normSq (2*t) (tb*c*c) h2
  linear_combination (g (2*t)*conj (g (2*t)))*e1+(d : ℂ)*e2

/-- The existing all-modulus completed-square theorem and the new
composite norm result close the exact phase-weighted Gauss product. -/
theorem conj_G_mul_G (t tb c : ZMod d) (ht : t*tb=1) (hc : 2*c=1)
    (β : ZMod d × ZMod d) :
    conj (G t 0)*G t β =
      (d : ℂ)^2*(ψ : AddChar (ZMod d) ℂ) (tb*Nm β) := by
  rw [completing_square t tb ht β]
  calc
    _ = (conj (G t 0)*G t 0)*(ψ : AddChar (ZMod d) ℂ) (tb*Nm β) := by ring
    _ = _ := by rw [G_zero_normSq t tb c ht hc]

/-- The entire two-variable Gauss family has modulus d, not merely
the prime-level subfamily. -/
theorem G_norm (t tb c : ZMod d) (ht : t*tb=1) (hc : 2*c=1)
    (β : ZMod d × ZMod d) :
    ‖G t β‖ = (d : ℝ) := by
  have hzero := congrArg (fun z : ℂ => ‖z‖) (G_zero_normSq t tb c ht hc)
  simp only [norm_mul, Complex.norm_conj, norm_pow, Complex.norm_natCast] at hzero
  have h0 : ‖G t 0‖ = (d : ℝ) := by
    have hd : 0 ≤ (d : ℝ) := by positivity
    have hg : 0 ≤ ‖G t 0‖ := norm_nonneg _
    have hfactor : (‖G t 0‖-(d : ℝ))*(‖G t 0‖+(d : ℝ))=0 := by
      calc
        _ = ‖G t 0‖*‖G t 0‖-(d : ℝ)^2 := by ring
        _ = _ := by rw [hzero, sub_self]
    rcases mul_eq_zero.mp hfactor with h | h
    · linarith
    · linarith
  have hp : ‖(ψ : AddChar (ZMod d) ℂ) (tb*Nm β)‖=1 := by
    rw [ZMod.stdAddChar_apply]
    exact Circle.norm_coe _
  rw [completing_square t tb ht β, norm_mul, hp, one_mul, h0]

/-- Explicit inverse of two follows just from odd modulus;
the inverse of t is the exact unit witness supplied by TRACE212. -/
theorem G_norm_odd (hodd : Odd d) (t tb : ZMod d) (ht : t*tb=1)
    (β : ZMod d × ZMod d) : ‖G t β‖ = (d : ℝ) := by
  obtain ⟨k,hk⟩ := hodd
  have hd : d=2*k+1 := by omega
  have hz : ((2*k+1 : ℕ) : ZMod d)=0 := by
    rw [← hd, ZMod.natCast_self]
  push_cast at hz
  have hc : (2 : ZMod d)*(-(k : ZMod d))=1 := by
    linear_combination -hz
  exact G_norm t tb (-(k : ZMod d)) ht hc β

#print axioms g_normSq
#print axioms G_zero_split
#print axioms G_zero_normSq
#print axioms conj_G_mul_G
#print axioms G_norm
#print axioms G_norm_odd
end Bgs.Trace212CompositeGauss
