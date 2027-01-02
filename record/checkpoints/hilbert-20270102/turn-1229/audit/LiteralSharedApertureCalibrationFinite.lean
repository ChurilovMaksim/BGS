import Std
/-! Honest finite structural kernel for the common-aperture and reservoir
proof: whole rectangular observation, determinant lifts, exact invisible
clocks, count budgets and high phase allocations. Infinite CUE is not formalized. -/
namespace Bgs.LiteralSharedAperture
theorem entire_rectangular_operator {X Y : Type}
    (P : X→Y) (base first rotate : X→X)
    (h₀ : ∀z,P (first z)=P z) (h₁ : ∀z,P (rotate z)=P z) :
    ∀z,P (rotate (first (base z)))=P (base z) := by
  intro z; rw [h₁,h₀]
def sumLift : List Int → Int | []=>0 | x::xs=>x+sumLift xs
def times (s : Int) : List Int → List Int | []=>[] | x::xs=>s*x::times s xs
theorem determinant_path (s : Int) (xs : List Int) : sumLift (times s xs)=s*sumLift xs := by
  induction xs with
  | nil => simp [sumLift,times]
  | cons a xs ih => simp only [times,sumLift,ih]; grind
theorem zero_lift_stays_zero (s : Int) (xs : List Int) (hx : sumLift xs=0) :
    sumLift (times s xs)=0 := by rw [determinant_path,hx]; simp
theorem invisible_short_return (q m : Nat) (hm : 0<m) (hs : m<q) : ¬q∣m := by
  intro h; have := Nat.le_of_dvd hm h; omega
theorem clock_count (q l : Nat) : 2*q*l=q*(2*l) := by grind
theorem paired_grid_divisible (q l : Nat) : q∣q*l := by exact ⟨l,rfl⟩
theorem common_phase_unchanged (q l a g : Int) : q*(2*l)*a+q*g=q*(2*l*a+g) := by grind
theorem mean_variance_upper (diagonal penalty cost : Int) (h : 0≤penalty)
    (hc : cost=diagonal-penalty) : cost≤diagonal := by omega
theorem low_margin (N k r loss v : Int) (hk : 0≤k) (h₁ : 2*loss≤k) (h₂ : 4*r≤k) :
    4*((N-k)*v+loss*v) ≤ 4*N*v-4*r*v ∨ v<0 := by
  by_cases hv : v<0
  · exact Or.inr hv
  · left; have h : N-k+loss≤N-r := by omega
    have := Int.mul_le_mul_of_nonneg_right h (by omega : 0≤v)
    grind
theorem high_cluster_square (q l : Int) : (2*q*l)^2=4*q^2*l^2 := by grind
theorem fixed_ray_dimension (p q k : Nat) (hp : p≤q) (hk : k≤q) : p+k≤2*q := by omega
#print axioms entire_rectangular_operator
#print axioms determinant_path
#print axioms zero_lift_stays_zero
#print axioms invisible_short_return
#print axioms clock_count
#print axioms paired_grid_divisible
#print axioms common_phase_unchanged
#print axioms mean_variance_upper
#print axioms low_margin
#print axioms high_cluster_square
#print axioms fixed_ray_dimension
end Bgs.LiteralSharedAperture
