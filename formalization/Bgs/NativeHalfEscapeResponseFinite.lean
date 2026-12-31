import Lean

/-! Rational finite flux and positive-moment identities behind the signed physical response.
No point-process limit, infinite-dimensional phase theorem, or native cancellation is asserted. -/
namespace Bgs.NativeHalfEscapeResponseFinite

def den (r x y : Rat) : Rat := (1-r*x)*(1-r*x)+(r*y)*(r*y)
def num (r x y : Rat) : Rat := (1+r*x)*(1-r*x)-(r*y)*(r*y)

theorem cayleyNumerator (r x y : Rat) : num r x y = 1-r*r*(x*x+y*y) := by unfold num; grind
theorem absorptionDefectSplit (r t : Rat) : 1-r*r*t = (1-r*r)+r*r*(1-t) := by grind
theorem scalarTwoChannelNumerator (r x y : Rat) :
  num r x y=(1-r*r)+r*r*(1-x*x-y*y) := by unfold num; grind
theorem geometricReconstruction (r x y : Rat) :
  num r x y-den r x y=2*(r*x-r*r*(x*x+y*y)) := by unfold num den; grind

def part : Nat → (Nat → Rat) → Rat
 | 0,_ => 0
 | n+1,f => part n f+f n

theorem partCongr (f g : Nat → Rat) (h : ∀ i, f i=g i) (n : Nat) : part n f=part n g := by
 induction n with
 | zero => rfl
 | succ n ih => simp only [part,ih,h]

theorem signedTwoChannel (n : Nat) (r : Rat) (w t q : Nat → Rat) :
 part n (fun i => w i*q i*(1-r*r*t i)) =
 (1-r*r)*part n (fun i => w i*q i) + r*r*part n (fun i => w i*q i*(1-t i)) := by
 induction n with
 | zero => simp only [part]; grind
 | succ n ih => simp only [part,ih]; grind

theorem pedestalComparisonSingle (w g t p : Rat) (h : w≤g) (q : 0≤t+p) :
 w*t ≤ g*t+(g-w)*p := by
 have hg : 0 ≤ g-w := by grind
 have hp := Rat.mul_nonneg hg q
 grind

theorem pedestalComparison (w g t p : Nat → Rat) (h : ∀i,w i≤g i) (q : ∀i,0≤t i+p i) (n : Nat) :
 part n (fun i => w i*t i) ≤ part n (fun i => g i*t i) + part n (fun i => (g i-w i)*p i) := by
 induction n with
 | zero => simp only [part]; grind
 | succ n ih => simp only [part]; have a := pedestalComparisonSingle (w n) (g n) (t n) (p n) (h n) (q n); grind

theorem parityUniformBaseline (p m c : Rat) : p*c-m*c=(p-m)*c := by grind

#print axioms cayleyNumerator
#print axioms absorptionDefectSplit
#print axioms scalarTwoChannelNumerator
#print axioms geometricReconstruction
#print axioms partCongr
#print axioms signedTwoChannel
#print axioms pedestalComparisonSingle
#print axioms pedestalComparison
#print axioms parityUniformBaseline
end Bgs.NativeHalfEscapeResponseFinite
