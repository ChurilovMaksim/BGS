import Lean

/-! Finite positive-average clipping, total-variation/saturation algebra.
The actual heat asymptotic and infinite-volume point processes are not formalized. -/
namespace Bgs.MesoscopicEquation
abbrev Data := List (Nat × Nat)

def weight : Data → Nat
 | [] => 0
 | (w,_)::xs => w + weight xs

def moment : Data → Nat
 | [] => 0
 | (w,x)::xs => w*x + moment xs

def clip (u : Nat) : Data → Nat
 | [] => 0
 | (w,x)::xs => w*(min u x) + clip u xs

theorem clip_le_moment (u : Nat) (xs : Data) : clip u xs ≤ moment xs := by
 induction xs with
 | nil => simp [clip,moment]
 | cons p xs ih =>
   obtain ⟨w,x⟩ := p
   exact Nat.add_le_add (Nat.mul_le_mul_left w (Nat.min_le_right u x)) ih

theorem clip_le_weight (u : Nat) (xs : Data) : clip u xs ≤ weight xs*u := by
 induction xs with
 | nil => simp [clip,weight]
 | cons p xs ih =>
   obtain ⟨w,x⟩ := p
   simp only [clip,weight,Nat.add_mul]
   exact Nat.add_le_add (Nat.mul_le_mul_left w (Nat.min_le_left u x)) ih

theorem exact_finite_Jensen (u : Nat) (xs : Data) :
    clip u xs ≤ min (weight xs*u) (moment xs) := by
  exact Nat.le_min.mpr ⟨clip_le_weight u xs,clip_le_moment u xs⟩

def dev (c x : Int) := max (x-c) (c-x)
theorem point_deviation (c x : Int) :
    dev c x = 2*(c-min c x)+(x-c) := by unfold dev; omega

def totalDev (c : Int) : Data → Int
 | [] => 0
 | (w,x)::xs => (w:Int)*dev c x+totalDev c xs

theorem weighted_total_deviation (c : Nat) (xs : Data) :
    totalDev c xs = 2*((weight xs:Int)*c-clip c xs)+((moment xs:Int)-(weight xs:Int)*c) := by
  induction xs with
  | nil => simp [totalDev,weight,clip,moment]
  | cons p xs ih =>
    obtain ⟨w,x⟩ := p
    have hh := point_deviation (c:Int) x
    have hh' : ((min c x : Nat) : Int) = min (c:Int) (x:Int) := by omega
    simp only [totalDev,weight,clip,moment,Int.natCast_add,Int.natCast_mul,hh',ih]
    grind

theorem unit_mean_deficit (c : Nat) (xs : Data) (h : moment xs=weight xs*c) :
    totalDev c xs=2*((weight xs:Int)*c-clip c xs) := by
  rw [weighted_total_deviation,h]
  simp

theorem canonical_deficit_point (x u : Int) : x - min u x = max 0 (x-u) := by omega
theorem saturation_point (x u : Int) : x - min u x = 0 ↔ x ≤ u := by omega
theorem Jensen_larger_defect (cap a b e : Int) (h : a ≤ b) (hb : b ≤ cap+e) :
    a ≤ cap+e := Int.le_trans h hb
theorem comparable_height_geom (B A : Int) (h₁ : 0 ≤ A) (h₂ : 2*A ≤ B) :
    B ≤ 2*(B-A) ∧ B+A ≥ B := by omega
theorem canonical_cutoffs : (5:Nat)*4=20 ∧ (7:Nat)*4=28 := by decide
theorem two_density_witness : (min (10:Nat) 6 + min (10:Nat) 10)=16 ∧
    min (8:Nat) 6 + min (8:Nat) 10 < 16 := by decide

#print axioms clip_le_moment
#print axioms clip_le_weight
#print axioms exact_finite_Jensen
#print axioms point_deviation
#print axioms weighted_total_deviation
#print axioms unit_mean_deficit
#print axioms canonical_deficit_point
#print axioms saturation_point
#print axioms Jensen_larger_defect
#print axioms comparable_height_geom
#print axioms canonical_cutoffs
#print axioms two_density_witness
end Bgs.MesoscopicEquation
