import Lean
namespace Bgs.IntrinsicPhaseFinite

/- Finite arithmetic and modular mechanism behind the phase occupation selection.
The classical slope expansion, oscillatory equidistribution and analytic
zero-set argument remain the independently reviewed written proof. -/
def dbl (a : Int) : Int := 2*a*a-1

theorem dbl_congruent (p a b : Int) (h : a % p = b % p) :
    dbl a % p = dbl b % p := by
  simp [dbl, Int.sub_emod, Int.mul_emod, h]

theorem dbl_zero_mod (p a : Int) (h : a % p = 0) :
    dbl a % p = (-1) % p := by
  have hh : a % p = (0:Int) % p := by simpa using h
  have hc := dbl_congruent p a 0 hh
  simpa [dbl] using hc

theorem dbl_minusone_mod (p a : Int) (h : a % p = (-1) % p) :
    dbl a % p = 1 % p := by
  have hc := dbl_congruent p a (-1) h
  simpa [dbl] using hc

theorem dbl_one_mod (p a : Int) (h : a % p = 1 % p) :
    dbl a % p = 1 % p := by
  have hc := dbl_congruent p a 1 h
  simpa [dbl] using hc

/- Reduced occupation modulo a denominator pins any occupation difference
whose absolute value is smaller than the denominator. -/
theorem small_coprime_dvd (p a d : Nat) (h : p.Coprime a)
    (hd : p ∣ a*d) (hs : d < p) : d = 0 := by
  have hp := h.dvd_of_dvd_mul_left hd
  apply Nat.eq_zero_of_dvd_of_lt hp hs

theorem occupation_difference_zero (p a u v : Nat) (h : p.Coprime a)
    (hle : v ≤ u) (hd : p ∣ a*(u-v)) (hu : u < p) : u=v := by
  have hh : u-v < p := by omega
  have hzero := small_coprime_dvd p a (u-v) h hd hh
  omega

def pell : Nat → Nat × Nat
  | 0 => (1,0)
  | n+1 => let (a,b) := pell n; (3*a+2*b,4*a+3*b)

theorem pell_first_denominators :
    (pell 1).1=3 ∧ (pell 2).1=17 ∧ (pell 4).1=577 ∧
    (pell 8).1=665857 := by native_decide

theorem pell_fixture_pairwise_coprime :
    ∀ x ∈ [3,17,577,665857], ∀ y ∈ [3,17,577,665857],
      x ≠ y → Nat.Coprime x y := by decide

theorem terminal_harmonic_floor :
    (36:Nat)*64*4 > 11*800 := by decide

theorem stable_harmonic_floor :
    (36:Nat)*64*100 = 8*800*36 := by decide

theorem stable_vertical_adjacent :
    (-4:Int)*8+3 = -29 ∧ (-4:Int)*7+0 = -28 ∧ (-28:Int)-(-29)=1 := by decide

theorem error_constant_terminal_case :
    (11:Nat)*10^11 > 10^10+10^9 := by decide

end Bgs.IntrinsicPhaseFinite
