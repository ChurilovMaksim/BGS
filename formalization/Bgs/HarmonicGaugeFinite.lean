import Std

/-! Narrow independent arithmetic/free-word kernels for collective commutator
and harmonic cumulative-gauge corridor. Not an analytic exponential, native
weighted transfer, representation, or semiclassical formalization. -/
namespace HarmonicGaugeFinite

def basisCoeff (w v : List Nat) : Int := if w = v then 1 else 0

/-- Coefficientwise exact noncommutative four-factor commutator expansion,
    [AB,CD] = A[B,C]D + AC[B,D] + [A,C]DB + C[A,D]B,
    tested in the free-word representation, not assuming factors commute. -/
theorem four_word_commutator (w : List Nat) :
    basisCoeff w [0,1,2,3] - basisCoeff w [2,3,0,1] =
      (basisCoeff w [0,1,2,3] - basisCoeff w [0,2,1,3]) +
      (basisCoeff w [0,2,1,3] - basisCoeff w [0,2,3,1]) +
      (basisCoeff w [0,2,3,1] - basisCoeff w [2,0,3,1]) +
      (basisCoeff w [2,0,3,1] - basisCoeff w [2,3,0,1]) := by omega

/-- Four row/column incidence sets, each bounded by the 2d labelled legs. -/
theorem pair_overlap_count (d a b c e : Nat)
    (ha : a ≤ 2*d) (hb : b ≤ 2*d) (hc : c ≤ 2*d) (he : e ≤ 2*d) :
    a+b+c+e ≤ 8*d := by omega

/-- Complete blocks and a possible final truncated block. -/
theorem endpoint_partition (j L k u : Nat) (_hL : 0 < L)
    (h : j = k*L+u) (hu : u<L) : k*L ≤ j ∧ j < (k+1)*L := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

/-- Exact rational parameter selection in the strict power corridor.
    Let gamma=g/q and u=(gamma+1/8)/2; common denominator 16q.
    The four inequalities correspond to the four terms of M_N(H). -/
theorem rational_power_corridor (g q : Nat) (_hg : 0<g) (h : 8*g<q) :
    let gn := 16*g
    let un := 8*g+q
    let den := 16*q
    gn<un ∧
    5*un+18*gn < 3*den ∧
    2*(un+2*gn) < den ∧
    2*(un+3*gn) < den ∧
    8*(2*un+7*gn) < 10*den := by
  dsimp
  omega

#print axioms four_word_commutator
#print axioms pair_overlap_count
#print axioms endpoint_partition
#print axioms rational_power_corridor
end HarmonicGaugeFinite
