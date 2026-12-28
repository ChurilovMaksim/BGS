import Std
namespace Bgs.NativeOrderedAverageGapGuard

def hsSeries (q : Rat) : Nat → Rat × Rat
  | 0 => (1, 1)
  | j+1 =>
    let (coeff, sum) := hsSeries q j
    let next := coeff * ((1 : Rat) / 2 - (j : Rat)) / ((j : Rat) + 1)
    (next, sum + next^2 * q^(2*(j+1)))

def a : Rat := 39/392
def b : Rat := 9/392
def q : Rat := b/a

theorem relative_mass : q = 3/13 := by decide +kernel
theorem hs_gap_arithmetic :
    let (b13, s13) := hsSeries q 13
    let tail := b13^2 * q^28 / (1 - q^2)
    ((20799 : Rat)/100000)^2 < 2*(a+b-a*(s13+tail)) := by decide +kernel

end Bgs.NativeOrderedAverageGapGuard

#print axioms Bgs.NativeOrderedAverageGapGuard.relative_mass
#print axioms Bgs.NativeOrderedAverageGapGuard.hs_gap_arithmetic
