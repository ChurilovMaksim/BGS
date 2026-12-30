import Lean

/-! Exact finite proof kernels: defect and support for an arbitrary cycle-length list;
preservation of the active defect when no omitted label moves. Analytic operator
approximation, physical monitor and decoder threshold are not formalized here. -/
namespace Bgs.NativeCriticalAllImpulseDecoderFinite

def defect : List Nat → Nat
 | [] => 0
 | l :: ls => (l-1)+defect ls

def moved : List Nat → Nat
 | [] => 0
 | l :: ls => (if 1<l then l else 0)+moved ls

theorem supportBound (ls : List Nat) : moved ls ≤ 2*defect ls := by
  induction ls with
  | nil => decide
  | cons l ls ih =>
    simp only [moved,defect,Nat.mul_add]
    split <;> omega

theorem matchingSupport (ls : List Nat) (h : ∀ l ∈ ls, l≤2) :
    moved ls=2*defect ls := by
  induction ls with
  | nil => decide
  | cons l ls ih =>
    have hl := h l (by simp)
    have ht := ih (fun z hz => h z (by simp [hz]))
    simp only [moved,defect,Nat.mul_add,ht]
    split <;> omega

-- pair (total size of cycle, active representatives in it)
def whole : List (Nat×Nat) → List Nat := List.map Prod.fst
def active : List (Nat×Nat) → List Nat := List.map Prod.snd

theorem activeDefectBound (cs : List (Nat×Nat)) (h : ∀ v ∈ cs, v.2 ≤ v.1) :
    defect (active cs) ≤ defect (whole cs) := by
  induction cs with
  | nil => decide
  | cons v cs ih =>
    have h₀:=h v (by simp)
    have htail:=ih (fun z hz => h z (by simp [hz]))
    change (v.2-1)+defect (active cs) ≤ (v.1-1)+defect (whole cs)
    omega

theorem omittedStationary (cs : List (Nat×Nat)) (h : ∀ v ∈ cs, v.2≤v.1)
    (hfix : ∀ v ∈ cs, 1 < v.1 → v.2=v.1) :
    defect (active cs)=defect (whole cs) := by
  induction cs with
  | nil => decide
  | cons v cs ih =>
    have hlo := h v (by simp)
    have heq := hfix v (by simp)
    have ht := ih (fun z hz => h z (by simp [hz])) (fun z hz => hfix z (by simp [hz]))
    change (v.2-1)+defect (active cs) = (v.1-1)+defect (whole cs)
    rw [ht]
    by_cases htwo : 1 < v.1
    · rw [heq htwo]
    · omega

def choose2 : Nat → Nat
 | 0 => 0
 | j+1 => choose2 j + j

theorem pairExposureSum (d : Nat) :
    2 * choose2 d + d = d*d := by
  induction d with
  | zero => decide
  | succ d ih =>
    simp only [choose2,Nat.mul_add,Nat.add_mul,Nat.mul_one,Nat.one_mul]
    omega

end Bgs.NativeCriticalAllImpulseDecoderFinite
#print axioms Bgs.NativeCriticalAllImpulseDecoderFinite.supportBound
#print axioms Bgs.NativeCriticalAllImpulseDecoderFinite.omittedStationary
#print axioms Bgs.NativeCriticalAllImpulseDecoderFinite.pairExposureSum
