import Lean

/-! Exact finite identities for the rank-r completion envelope and square-root obstruction.
No claim of a formal Haar law, analytic group theorem, or infinite limit. -/
namespace Bgs.GrowingPortFibresFinite

def mixed (xs : List Nat) : Nat :=
  match xs with | [] => 1 | k::ks => mixed ks + k*k*mixed ks

theorem tensorMixedFourier (xs : List Nat) :
    mixed xs = (xs.map (fun k => 1+k*k)).prod := by
  induction xs with
  | nil => rfl
  | cons k ks ih => simp [mixed, ih, Nat.add_mul]

theorem givensDimension (r : Nat) :
    5*(r+1)*r + 2*(r+1) ≤ 6*(r+1)^2 := by grind

theorem geometricHazard (a : Nat → Nat) (h : ∀ j, a (j+1)*3 ≤ a j) :
    ∀ n, a n*3^n ≤ a 0 := by
  intro n
  induction n with
  | zero => simp
  | succ n ih =>
    calc a (n+1)*3^(n+1) = (a (n+1)*3)*3^n := by rw [Nat.pow_succ]; ac_rfl
         _ ≤ a n*3^n := Nat.mul_le_mul_right _ (h n)
         _ ≤ a 0 := ih

theorem torusMorreyThreshold (D : Nat) (h : 0 < D) : D < 2*D ∧ 2*D-D=D := by omega

theorem normalizedProjectionSecond (a b c : Rat) (h : a+b+c=0) :
    a*a+b*b+c*c+2*(a*b+a*c+b*c)=0 := by grind

theorem twoChainedShiftsPolynomial (z a b c d : Rat) :
    (z^2-a)*(z^5-d)-b*c = z^7 - a*z^5-d*z^2+(a*d-b*c) := by grind

theorem fiberIntertwiner (X Y XT YT : Rat → Rat) (hx : ∀ q, XT (X q)=q)
    (hy : Y 0=0) (hyt : YT 0=0) (q : Rat) :
    Y (XT (X q)) + (X q-X (XT (X q))) - Y (YT (X q - X (XT (X q)))) = Y q := by
  simp only [hx]
  have hz : X q-X q=0 := by grind
  rw [hz,hyt,hy]
  grind

theorem noiselessEnvelope (f g a b h : Rat)
    (x : f ≤ a) (y : g ≤ b) (xx : a ≤ g+h) (yy : b ≤ f+h) : f ≤ g+h ∧ g ≤ f+h := by grind

theorem exactCUEshift (n r w : Rat) :
    w*(r^2 + n-r) - w*n = w*(r^2-r) := by grind

theorem fourthPartitionBound (diag off k : Nat) (hk:k≤diag+off) :
    k^2 ≤ diag^2 + 2*diag*off+off^2 := by
  have hh:=Nat.mul_le_mul hk hk
  grind

theorem pinVarianceScale (n r : Rat) :
    (n+r^2)^2-4*n*r^2=(n-r^2)^2 := by grind

theorem traceAmplitudeShift (w r a : Rat) :
    w*((a+r)^2-a^2-r^2) = 2*w*a*r := by grind

theorem conditionalDetTwist (s d u z b : Rat) (h : d*s=u*b) :
    z*d*s = u*(z*b) := by grind

theorem twoCopiesLaplaceUnion (u v : Rat) (b:u≤1) (d:v≤1) :
    1-u*v ≤ (1-u)+(1-v) := by
  have h:=Rat.mul_nonneg (show 0≤1-u by grind) (show 0≤1-v by grind)
  grind

#print axioms tensorMixedFourier
#print axioms givensDimension
#print axioms geometricHazard
#print axioms torusMorreyThreshold
#print axioms normalizedProjectionSecond
#print axioms twoChainedShiftsPolynomial
#print axioms fiberIntertwiner
#print axioms noiselessEnvelope
#print axioms exactCUEshift
#print axioms fourthPartitionBound
#print axioms pinVarianceScale
#print axioms traceAmplitudeShift
#print axioms conditionalDetTwist
#print axioms twoCopiesLaplaceUnion
end Bgs.GrowingPortFibresFinite
