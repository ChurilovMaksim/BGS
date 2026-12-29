import Lean

/-! Exact finite algebraic kernels for TRACE-2068: complementary
Gram-determinant ratios, reciprocal-weight normalization, unit-phase
mirror coefficients, and entropy truncation variance budget. These
do not formalize Cauchy--Binet itself, probability limits or native
spectral universality. -/
namespace Bgs.NativeCmvAuxiliaryFinite

/-- Complement ratios A_i = D_i / common determinant: cross products
cancel the common normalization, as in the mirrored Gram norm ratio. -/
theorem complementaryGramRatio (D a b c x y z : Rat)
    (hx : x*D=a) (hy : y*D=b) (hz : z*D=c) :
    x*z*b*b=a*c*y*y := by
  calc
    x*z*b*b = (x*D)*(z*D)*y*y := by grind
    _ = a*c*y*y := by rw [hx,hz]

-- Reciprocal derivative transform: arbitrary common scalar
-- normalizations cancel upon applying twice.
theorem reciprocalWeightRoundtrip (w wt ww der C C' : Rat)
    (h1 : w*der*wt=C) (h2 : wt*der*ww=C') :
    C*ww=C'*w := by grind

def cmul (a b : Rat × Rat) : Rat × Rat :=
  (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def cc (a : Rat × Rat) : Rat × Rat := (a.1,-a.2)
def normSq (a : Rat × Rat) : Rat := a.1*a.1+a.2*a.2

-- Formula alpha_old = detPhase * conjugate(alpha_dual) preserves
-- the radial value exactly for a determinant of unit modulus.
theorem mirrorMagnitude (d a : Rat × Rat) (hd : normSq d = 1) :
    normSq (cmul d (cc a)) = normSq a := by
  unfold normSq cmul cc at *
  grind

-- Adaptive truncation T_i=H/p_i: the variance budget is exact at
-- each coordinate, then sums to H when sum p_i=1.
def AllBudget (H : Rat) : List (Rat × Rat) → Prop
  | [] => True
  | x::xs => x.1*x.2=H ∧ AllBudget H xs
def sumP : List (Rat × Rat) → Rat
  | [] => 0
  | x::xs => x.1+sumP xs
def sumVar : List (Rat × Rat) → Rat
  | [] => 0
  | x::xs => x.1*x.1*x.2+sumVar xs

theorem adaptiveVariance (H : Rat) (xs : List (Rat × Rat))
    (h : AllBudget H xs) :
    sumVar xs = H*sumP xs := by
  induction xs with
  | nil => simp [sumVar,sumP]
  | cons x xs ih =>
    have hh := h
    change x.1*x.2=H ∧ AllBudget H xs at hh
    rcases hh with ⟨hx,hxs⟩
    have hc:=ih hxs
    rw [sumVar,sumP,hc]
    grind

end Bgs.NativeCmvAuxiliaryFinite
