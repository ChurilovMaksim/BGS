import Std
/-! Exact native winding recovery and fan-in inequalities for positive planted-block mass.
    No unproved analytic estimate or pressure gap is imported into this finite kernel. -/
namespace Bgs.W6ResolvedLocalAction

def forward (a b : Int) : Int × Int := (3*a-4*b,-2*a+3*b)
def backward (a b : Int) : Int × Int := (3*a+4*b,2*a+3*b)

theorem nativeInverse (a b : Int) :
    backward (forward a b).1 (forward a b).2 = (a,b) := by
  apply Prod.ext <;> simp [forward,backward] <;> omega

theorem windingRecovery (a b x y : Int) :
    3*a-4*b-(3*a-4*b-x)=x ∧ -2*a+3*b-(-2*a+3*b-y)=y := by omega

theorem listCap (xs : List Nat) (cap : Nat) (h : ∀ a ∈ xs, a≤cap) :
    xs.sum≤xs.length*cap := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha:=h a (by simp)
    have ht:=ih (fun u hu => h u (by simp [hu]))
    simp [Nat.add_mul]
    omega

structure Fiber where
  target : Nat
  inputs : List Nat

theorem boundedPositiveFanIn (fs : List Fiber) (A M : Nat)
    (h : ∀ f∈fs, f.inputs.length≤M ∧ ∀ x∈f.inputs, x≤A*f.target) :
    (fs.map (fun f => f.inputs.sum)).sum ≤ (M*A)*(fs.map (·.target)).sum := by
  induction fs with
  | nil => simp
  | cons f fs ih =>
    have hf:=h f (by simp); have ht:=ih (fun a ha => h a (by simp [ha]))
    have h1:=listCap f.inputs (A*f.target) hf.2
    have h2:=Nat.mul_le_mul_right (A*f.target) hf.1
    have h3 : f.inputs.sum ≤ (M*A)*f.target := by
      exact Nat.le_trans h1 (by simpa [Nat.mul_assoc] using h2)
    simpa [Nat.mul_add] using Nat.add_le_add h3 ht

theorem plantedDatesSeparate (a i j : Nat) (ha : 0<a) (hij : i<j) :
    4*a*i+a < 4*a*j-a := by
  have hh : i+1≤j := by omega
  have hm:=Nat.mul_le_mul_left (4*a) hh
  simp [Nat.mul_add] at hm
  omega
end Bgs.W6ResolvedLocalAction
#print axioms Bgs.W6ResolvedLocalAction.nativeInverse
#print axioms Bgs.W6ResolvedLocalAction.windingRecovery
#print axioms Bgs.W6ResolvedLocalAction.boundedPositiveFanIn
#print axioms Bgs.W6ResolvedLocalAction.plantedDatesSeparate
