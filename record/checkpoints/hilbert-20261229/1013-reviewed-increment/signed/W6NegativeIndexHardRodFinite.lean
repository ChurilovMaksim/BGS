import Std
/-! Exact finite bookkeeping used for W6 signed memory and the hard rod laws.
No analytic, dynamical, CLT, or convergence proposition is assumed formalized. -/
namespace Bgs.W6SignedMemory

/-- Real and imaginary components can each be tested with this exact pair identity. -/
def total : List Int → Int
  | [] => 0
  | a::xs => a+total xs

def geom : List Int → Int
  | [] => 0
  | a::xs => a*a+geom xs

def interference : List Int → Int
  | [] => 0
  | a::xs => a*(total xs)+(total xs)*a+interference xs

theorem finiteOrbitDecomposition (xs : List Int) :
    (total xs)*(total xs) = geom xs + interference xs := by
  induction xs with
  | nil => simp [total,geom,interference]
  | cons a xs ih =>
    simp only [total,geom,interference,Int.add_mul,Int.mul_add]
    omega

theorem sqNonneg (x : Int) : 0 ≤ x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem geomNonneg (xs : List Int) : 0 ≤ geom xs := by
  induction xs with
  | nil => simp [geom]
  | cons x xs ih =>
    simp only [geom]; have := sqNonneg x; omega

/-- Exact negativity in any joint dark direction of the complex coherent square. -/
theorem darkSignedDirection (re im : List Int)
    (zr : total re=0) (zi : total im=0) :
    interference re + interference im = -(geom re + geom im) ∧
    interference re + interference im ≤ 0 := by
  have hr:=finiteOrbitDecomposition re
  have hi:=finiteOrbitDecomposition im
  rw [zr] at hr; rw [zi] at hi
  simp at hr hi
  have nr:=geomNonneg re; have ni:=geomNonneg im
  omega

/-- A suffix and prefix of genuinely aligned words see exactly the same symbols. -/
theorem overlapLetter {α : Type} (x : Nat → α) (m base d i : Nat) :
    x ((base+(d+i))%m) = x (((base+d)+i)%m) := by
  rw [Nat.add_assoc]

/-- Every gap list whose members are at least d is recovered exactly from nonnegative slacks. -/
theorem recoverGaps (d : Nat) (g : List Nat) (h : ∀ a ∈ g, d≤a) :
    (g.map (fun x=>x-d)).map (fun x=>x+d)=g := by
  induction g with
  | nil => rfl
  | cons a l ih =>
    have ha:=h a (by simp)
    have ht:=ih (fun z hz => h z (by simp [hz]))
    simp only [List.map_cons]
    rw [ht]
    have h' : a-d+d=a := by omega
    rw [h']

theorem slackTotal (d : Nat) (g : List Nat) (h : ∀ a ∈ g, d≤a) :
    g.sum=(g.map (fun x=>x-d)).sum + g.length*d := by
  induction g with
  | nil => simp
  | cons a l ih =>
    have ha:=h a (by simp)
    have ht:=ih (fun z hz => h z (by simp [hz]))
    simp only [List.sum_cons,List.map_cons,List.length_cons,Nat.succ_mul]
    omega

/-- Injectivity of a cyclic block tuple's ordered-slack coding, once anchors/order agree. -/
theorem equalSlackLists {a b : List Nat} (d : Nat)
    (ha : ∀ x ∈ a, d≤x) (hb : ∀ x ∈ b, d≤x)
    (h : a.map (fun x=>x-d)=b.map (fun x=>x-d)) : a=b := by
  have h' := congrArg (List.map (fun x : Nat=>x+d)) h
  simpa only [recoverGaps d a ha,recoverGaps d b hb] using h'

end Bgs.W6SignedMemory
#print axioms Bgs.W6SignedMemory.finiteOrbitDecomposition
#print axioms Bgs.W6SignedMemory.darkSignedDirection
#print axioms Bgs.W6SignedMemory.overlapLetter
#print axioms Bgs.W6SignedMemory.recoverGaps
#print axioms Bgs.W6SignedMemory.slackTotal
#print axioms Bgs.W6SignedMemory.equalSlackLists
