import Lean
namespace Bgs.GaussianGaugeClassFinite

/- Exact finite arithmetic of the gauge sector; the complex harmonic estimates,
cyclotomic field argument, moment comparison and smoothing are written proof. -/
def pellL : Nat → Nat × Nat
  | 0 => (1,0)
  | n+1 => let (a,b) := pellL n; (3*a+2*b,4*a+3*b)

theorem doubled_pell_numerator (a b : Nat) (h : 2*a*a=b*b+2) :
    2*a*a-1-1=b*b := by omega

theorem finite_pell_doubling :
    ∀ r : Fin 13,
      let (a,b) := pellL r.val
      let (A,B) := pellL (2*r.val)
      A-1=b*b ∧ B=2*a*b := by native_decide

theorem finite_power2_denominators :
    (pellL 1).1=3 ∧ (pellL 2).1=17 ∧ (pellL 4).1=577 ∧
    (pellL 8).1=665857 ∧ (pellL 16).1=886731088897 := by native_decide

theorem finite_primitive_factor_fixture :
    257*1409*2448769 = (pellL 16).1 ∧
    (257-1)%64=0 ∧ (1409-1)%64=0 ∧ (2448769-1)%64=0 := by native_decide

theorem gauge_lift (g p u s a j : Nat) (h : p ∣ u*s+a*j) :
    g*p ∣ g*u*s+a*(g*j) := by
  have hh : g*u*s+a*(g*j) = g*(u*s+a*j) := by
    rw [Nat.mul_add]
    congr 1 <;> ac_rfl
  rw [hh]
  exact Nat.mul_dvd_mul_left g h

theorem primitive_mod_cancellation (p a u v : Nat) (h : p.Coprime a)
    (huv : v ≤ u) (hu : u < p) (hd : p ∣ a*(u-v)) : u=v := by
  have hh := h.dvd_of_dvd_mul_left hd
  have hlt : u-v < p := by omega
  have hz := Nat.eq_zero_of_dvd_of_lt hh hlt
  omega

theorem unique_terminal_harmonic_floor :
    (36:Nat)*64 > 2*800 := by decide

theorem amplitude_decay_margin :
    (2:Nat)^2 < 5 := by decide

theorem collision_lower_arithmetic (n pairs bad good : Nat)
    (hbad : bad ≤ pairs) (hcount : n ≤ bad+good) : n ≤ pairs+good := by omega

end Bgs.GaussianGaugeClassFinite
