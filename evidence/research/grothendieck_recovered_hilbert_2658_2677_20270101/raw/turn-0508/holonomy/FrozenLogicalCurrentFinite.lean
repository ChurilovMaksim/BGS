import Std
/-! Exact finite algebraic kernels for frozen-sector and full logical collision estimates.
The genuine analytic one-design, trace norms and asymptotic Ward bounds are not formalized here. -/
namespace Bgs.FrozenLogicalCurrentFinite

structure CQ where
  re : Rat
  im : Rat
deriving DecidableEq

def plus (z w : CQ) : CQ := ⟨z.re+w.re,z.im+w.im⟩
def minus (z w : CQ) : CQ := ⟨z.re-w.re,z.im-w.im⟩
def adj (z : CQ) : CQ := ⟨z.re,-z.im⟩
def prod (z w : CQ) : CQ := ⟨z.re*w.re-z.im*w.im,z.re*w.im+z.im*w.re⟩
def twice (z : CQ) : CQ := ⟨2*z.re,2*z.im⟩
def gain (a b c d : CQ) : CQ :=
 minus (prod (plus a b) (adj (plus c d))) (prod (minus a b) (adj (minus c d)))
def crossTerm (a b c d : CQ) : CQ := plus (prod a (adj d)) (prod b (adj c))

/-- The noncommutative polarization kernel entry comes from a pair of rows with complex coefficients.
The c,d row is conjugated and neither of the two cross terms is discarded. -/
theorem rowPolarization (a b c d : CQ) : gain a b c d = twice (crossTerm a b c d) := by
  cases a; cases b; cases c; cases d
  simp [gain,crossTerm,minus,prod,plus,adj,twice,CQ.mk.injEq]
  constructor <;> grind

def qsum : List CQ → CQ
| [] => ⟨0,0⟩
| a :: t => plus a (qsum t)

theorem twicePlus (a b : CQ) : plus (twice a) (twice b) = twice (plus a b) := by
  cases a; cases b; simp [plus,twice,CQ.mk.injEq]; constructor <;> grind

/-- Sums the complex polarization on an arbitrary finite collection of contraction indices. -/
theorem finiteRowPolarization {α : Type} (f g h k : α → CQ) (L : List α) :
 qsum (L.map (fun v => gain (f v) (g v) (h v) (k v))) =
 twice (qsum (L.map (fun v => crossTerm (f v) (g v) (h v) (k v)))) := by
 induction L with
 | nil => simp [qsum,twice]
 | cons i t ih =>
   simp only [List.map_cons,qsum]
   rw [ih,rowPolarization,twicePlus]

/-- At threshold averaging, crossing a real interval observes at most the interval between
the two commuting spectral values, also at endpoint atoms. -/
theorem thresholdLength (u v lo hi : Rat) (h : u≤v) (l : lo≤hi) :
  max 0 (min hi v - max lo u) ≤ min (hi-lo) (v-u) := by
  grind

/-- Squared form of the branch which absorbs the additive defect into a balanced κ-bound. -/
theorem kappaSquare (κ a : Rat) (hκ : 0≤κ) (h : κ≤2*a) : κ^2≤4*a^2 := by
 have b : 0≤2*a-κ := by grind
 have c : 0≤2*a+κ := by grind
 have d := Rat.mul_nonneg b c
 grind

/-- Independent columns: summing complex off-diagonal coherences is larger than keeping only the scalar trace. -/
theorem diagonalCompression (a b : Rat) : (a+b)^2 ≤ 2*(a^2+b^2) := by
 by_cases h : 0≤a-b
 · have t := Rat.mul_nonneg h h
   grind
 · have g : 0≤b-a := by grind
   have t := Rat.mul_nonneg g g
   grind

/-- Genuinely complex non-normal scalar energy is recovered after two quadratures. -/
theorem quadratureDecomp (a b c d : Rat) :
 ((a+c)/2)^2+((b-d)/2)^2+((b+d)/2)^2+((c-a)/2)^2 =
 (a^2+b^2+c^2+d^2)/2 := by grind

theorem frozenWindow : (4/5:Rat) - 1/10 - 2*(1/3)=1/30 := by grind
theorem longWardPenalty : (1/4:Rat)-1/16=3/16 ∧ 2*(3/16:Rat)=3/8 := by grind
theorem selectorSlack : (308/1000:Rat)+1/16-1/4 > 12/100 := by grind
theorem sharpHSMargin : (1/1000000:Rat)-2/100000000=98/100000000 := by grind

#print axioms rowPolarization
#print axioms twicePlus
#print axioms finiteRowPolarization
#print axioms thresholdLength
#print axioms kappaSquare
#print axioms diagonalCompression
#print axioms quadratureDecomp
#print axioms frozenWindow
#print axioms longWardPenalty
#print axioms selectorSlack
#print axioms sharpHSMargin
end Bgs.FrozenLogicalCurrentFinite
