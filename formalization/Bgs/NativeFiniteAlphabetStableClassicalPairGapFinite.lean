import Std

/-!
Finite algebra used by the native fixed-alphabet classical pair gap. This
module does not formalize smooth approximation, the microlocal measure,
the classical spectral-gap theorem or the quantum low-Weyl corollary.
-/
namespace Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite

def act (a b c d : Int) (v : Int × Int) : Int × Int :=
  (a*v.1+b*v.2, c*v.1+d*v.2)
def J (v : Int × Int) : Int × Int := (-v.2,v.1)
def Jinv (v : Int × Int) : Int × Int := (v.2,-v.1)

/-- The cofactor matrix is a fixed orthogonal conjugate in dimension two. -/
theorem cofactorQuarterTurn (a b c d x y : Int) :
    act d (-c) (-b) a (x,y) = J (act a b c d (Jinv (x,y))) := by
  apply Prod.ext <;> simp [act,J,Jinv] <;> grind

/-- Under determinant one, the transpose matrix inverts the cofactor. -/
theorem transposeInvertsCofactor (a b c d x y : Int) (h : a*d-b*c=1) :
    act a c b d (act d (-c) (-b) a (x,y)) = (x,y) := by
  apply Prod.ext
  · change a*(d*x+(-c)*y)+c*((-b)*x+a*y)=x
    calc _ = (a*d-b*c)*x := by grind
         _ = x := by rw [h]; simp
  · change b*(d*x+(-c)*y)+d*((-b)*x+a*y)=y
    calc _ = (a*d-b*c)*y := by grind
         _ = y := by rw [h]; simp

/-- A common lower bound persists in every nonnegative weighted sum.
The analytic logarithmic concavity supplying the two summands is separate. -/
theorem twoShoreWeightedFloor (g a b m n : Nat) (ha : g ≤ a) (hb : g ≤ b) :
    (m+n)*g ≤ m*a+n*b := by
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_left m ha) (Nat.mul_le_mul_left n hb)

/-- Exact cancellation for an arbitrary finite inverse-paired list of
integrated additive cocycle values, once invariance identifies the inverses. -/
theorem inverseListCancellation (h : List Int) :
    h.sum + (h.map (fun t => -t)).sum = 0 := by
  induction h with
  | nil => decide
  | cons a t ih => simp only [List.sum_cons, List.map_cons]; omega

/-- Two individually strict positive integrated lower defects cannot survive
the cancellation; arbitrary integer-encoded outputs, no fixed test vector. -/
theorem noPositiveInversePairedDrift (h : List Int) (g : Int) (hg : 0 < g) :
    ¬ g ≤ h.sum+(h.map (fun x => -x)).sum := by
  rw [inverseListCancellation]
  omega

end Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite
#print axioms Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite.cofactorQuarterTurn
#print axioms Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite.transposeInvertsCofactor
#print axioms Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite.twoShoreWeightedFloor
#print axioms Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite.inverseListCancellation
#print axioms Bgs.NativeFiniteAlphabetStableClassicalPairGapFinite.noPositiveInversePairedDrift
