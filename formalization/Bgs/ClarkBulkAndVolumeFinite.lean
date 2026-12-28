import Lean

/-! Scoped finite algebra shared by the two separate native low-prefix mass and ordinary
transition-volume companions. The first section enumerates all Fourier separator weights;
the second proves the all-size rank-one cofactor sum identity and exact clock symbol algebra.
No trigonometric asymptotics, analytic Jacobian or native limit is claimed as Lean-verified. -/
namespace Bgs.ClarkBulkAndVolumeFinite

def total : List Rat → Rat
 | [] => 0
 | q :: qs => q+total qs

theorem totalAppend (xs ys : List Rat) : total (xs++ys)=total xs+total ys := by
  induction xs with
  | nil => simp [total]; grind
  | cons x xs ih => simp [total,ih]; grind

theorem totalScaled (u : Rat) (xs : List Rat) :
    total (xs.map (fun x => u*x))=u*total xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total,ih]; grind

/-- The j positions between j+1 positive units may be cut/not cut. The item in
these lists is u per separator. All subsets are enumerated, including the empty set. -/
def separatorWeights (u : Rat) : Nat → List Rat
 | 0 => [1]
 | k+1 => separatorWeights u k ++ (separatorWeights u k).map (fun x => u*x)

theorem allSeparatorWeights (u : Rat) (k : Nat) :
    total (separatorWeights u k)=(1+u)^k := by
  induction k with
  | zero => simp [total,separatorWeights]; grind
  | succ k ih =>
    rw [separatorWeights,totalAppend,totalScaled,ih]
    grind

/-- Closed exact error numerator for the signed reciprocal Herglotz prefix. -/
theorem compositionRemainder (d : Rat) (k : Nat) :
    d*total (separatorWeights (2*d) k)-d=d*((1+2*d)^k-1) := by
  rw [allSeparatorWeights]
  grind

def pProd : List Rat → Rat
 | [] => 1
 | x :: xs => x*pProd xs

def omitProd : List Rat → Rat
 | [] => 0
 | x :: xs => pProd xs+x*omitProd xs

/-- The reciprocal-diagonal rank-one cofactor sum (all dimensions, no fixed fixtures).
For the compressed Fisher metric these cofactors sum to prod(d) when sum(p)=1. -/
theorem sumCofactors (xs : List (Rat×Rat)) (h : ∀ a ∈ xs, a.1*a.2=1) :
    omitProd (xs.map Prod.snd)=pProd (xs.map Prod.snd)*total (xs.map Prod.fst) := by
  induction xs with
  | nil => simp [pProd,omitProd,total]
  | cons a xs ih =>
    have hp := h a (by simp)
    have ht := ih (fun b hb => h b (by simp [hb]))
    simp [pProd,omitProd,total,ht]
    grind

/-- Actual clock transition eigenvalue: n² times the squared modulus is the
squared norm of (n−d)+d(c+is) and its defect is 2(1−c)d(n−d). -/
theorem clockTransition (n d c s : Rat) (hu : c*c+s*s=1) :
    ((n-d)+d*c)^2+(d*s)^2+2*(1-c)*d*(n-d)=n^2 := by grind

/-- Clock inverse gain: recovers exactly n/(2s d(n-d)) from the transition
defect λ n²=4s²d(n−d) and the mass-to-angle throughput λ n G=2s. -/
theorem clockInverseGain (n d s l G : Rat) (hn : n≠0) (hs : s≠0)
    (hl : l*n*n=4*s*s*d*(n-d)) (hg : l*n*G=2*s) :
    2*s*d*(n-d)*G=n := by
  have hz : (2*s)*(2*s*d*(n-d)*G-n)=0 := by grind
  have hz2 := Rat.mul_eq_zero.mp hz
  grind

/-- Exact two-state transition cofactor, including the worst endpoint degeneration. -/
theorem twoStateDefect (a : Rat) : 1-(2*a-1)^2=4*a*(1-a) := by grind

end Bgs.ClarkBulkAndVolumeFinite
