import Lean

/-! Finite algebraic kernels for the statewise Heisenberg control normal form.
This does not formalize TRACE993, native autocorrelation, Hilbert-space
operator convergence, or the BGS conjecture. -/
namespace Bgs.NativeUnmeasuredFreeWordControlFinite

-- Off-axis reduced words have a core starting/ending outside the u factor.
-- In this normal form a left/right u-conjugation only changes outer exponents.
structure Outer where
  prefixU : Int
  core : List Int
  suffixU : Int
  deriving DecidableEq

def conj (k : Int) (x : Outer) : Outer :=
  ⟨k+x.prefixU, x.core, x.suffixU-k⟩

theorem conj_injective (x : Outer) (h k : Int) (he : conj h x=conj k x) : h=k := by
  have p := congrArg Outer.prefixU he
  simp only [conj] at p
  omega

theorem conj_add (x : Outer) (h k : Int) : conj h (conj k x)=conj (h+k) x := by
  cases x
  simp only [conj, Outer.mk.injEq, true_and]
  omega

-- Inner-product expansion of L terms has two copies of each nonzero lag.
def lagTwice : Nat → Nat
  | 0 => 0
  | n+1 => lagTwice n + 2*n

theorem triangular_pairs (n : Nat) : lagTwice n + n = n*n := by
  induction n with
  | zero => decide
  | succ n ih => simp only [lagTwice]; grind

-- Accumulated noncommutative block errors after unitary telescoping, in a
-- scalar recurrence majorant. The terminal partial block is separate.
def accum (b : Rat) : Nat → Rat
 | 0 => 0
 | n+1 => accum b n+b

theorem accum_add (b : Rat) (m n : Nat) : accum b (m+n)=accum b m+accum b n := by
  induction n with
  | zero => simp only [Nat.add_zero, accum]; grind
  | succ n ih => change accum b (m+n)+b=accum b m+(accum b n+b)
                 rw [ih]
                 grind

theorem accum_split (b c : Rat) (n : Nat) : accum (b+c) n=accum b n+accum c n := by
  induction n with
  | zero => change (0:Rat)=0+0; grind
  | succ n ih => simp only [accum, ih]; grind

theorem accum_mono (b c : Rat) (h : b≤c) (n : Nat) : accum b n≤accum c n := by
  induction n with
  | zero => change (0:Rat)≤0; decide
  | succ n ih => simp only [accum]; grind

theorem axial_first_order_cancels (a b : Rat) : (a+b)-a=b := by grind

-- Quantitative per-lag estimate: if p^2 <= c^2+t^2 and all magnitudes
-- are nonnegative then p <= c+t; summation incurs t, not 1/L times t.
theorem square_sum_root_bound (p c t : Rat) (hc : 0≤c) (ht : 0≤t)
  (h : p*p≤c*c+t*t) : p≤c+t := by
  by_cases hn : p≤c+t
  · exact hn
  · have hpos : 0<p-(c+t) := by grind
    have hs : 0<p+(c+t) := by grind
    have hprod := Rat.mul_pos hpos hs
    have hct := Rat.mul_nonneg hc ht
    grind

theorem fixed_scale_coupling (n p c tau : Rat) (hi : n*p=1) :
  n*(tau+c*p*p)=n*tau+c*p := by grind

theorem exact_native_dates (n : Nat) :
  11*(5*41^n)*4>5*(41^(n+1)) ∧ 14*(5*41^n)*4<7*(41^(n+1)) := by
  have hp : 0<41^n := Nat.pow_pos (by decide)
  simp only [Nat.pow_succ]; omega

end Bgs.NativeUnmeasuredFreeWordControlFinite
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.conj_injective
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.conj_add
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.triangular_pairs
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.accum_add
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.accum_split
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.accum_mono
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.axial_first_order_cancels
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.square_sum_root_bound
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.fixed_scale_coupling
#print axioms Bgs.NativeUnmeasuredFreeWordControlFinite.exact_native_dates
