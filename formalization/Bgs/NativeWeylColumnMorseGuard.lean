import Std
namespace Bgs.NativeWeylColumnMorseGuard

-- These are exact arithmetic guards, not a formalization of Egorov or Morse theory.
def remainderWeight (n : Nat) : Rat :=
  (1/10 + ((6 : Rat)^n + 8^n)/20 +
    (1+2^n/2+(6^n+8^n)/2+(5^n+9^n)/4)/100+
    (1+7^n+(6^n+8^n)/2)/100) / 7^n

theorem literal_harmonics :
    remainderWeight 2 = 197/1400 ∧ remainderWeight 3 = 9881/68600 ∧
    (197 : Rat)/1400 < 1/5 ∧ (9881 : Rat)/68600 < 1/5 := by
  unfold remainderWeight
  grind

theorem crest_and_hessian_constants :
    (391 : Rat)/10 * (9/100) - 3295/1000 > 1/5 ∧
    (7 : Rat)*(11/10)*(119/1000)/(1-(119/1000)^2/2)<93/100 ∧
    (7 : Rat)*(99/100)*((65/100)^2/2-(65/100)^4/24)>138/100 ∧
    (7000 : Rat)/300 - (1/100000)^2 > 20 := by grind

def phase (k l x : Int) : Int := 2*k*x + k*l

theorem ordinary_weyl_phase (k l a b x : Int) :
    phase k l x + phase a b (x+l)
      = phase (k+a) (l+b) x + l*a-k*b := by
  unfold phase
  grind

def bare (x y : Int) : Int := -3*x^2+2*x*y-3*y^2

theorem bare_shift_expansion (x y k u v : Int) :
    bare (x-4*k*u) (y-4*k*v) - bare x y
       = 8*(k*((3*u-v)*x+(3*v-u)*y)+k^2*(-6*u^2+4*u*v-6*v^2)) := by
  unfold bare
  grind

theorem one_column_balance (N c d : Rat) (hN : N ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) :
    (c^4/N)*(N*d/c^2)^3/N^2 = d^3/c^2 ∧
    d^4/((c^4/N)*(N*d/c^2)) = d^3/c^2 := by grind

end Bgs.NativeWeylColumnMorseGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeWeylColumnMorseGuard.literal_harmonics
#print axioms Bgs.NativeWeylColumnMorseGuard.crest_and_hessian_constants
#print axioms Bgs.NativeWeylColumnMorseGuard.ordinary_weyl_phase
#print axioms Bgs.NativeWeylColumnMorseGuard.bare_shift_expansion
#print axioms Bgs.NativeWeylColumnMorseGuard.one_column_balance
