import Std
/-! Finite algebraic gates for integral torus linking and logarithmic discrepancy costs. -/
namespace Bgs.NativeTorsionLinking
abbrev V := Int × Int
def area (p q : V) := p.1*q.2-p.2*q.1
def add (p q : V) : V := (p.1+q.1,p.2+q.2)
def mapL (p : V) : V := (3*p.1-4*p.2,-2*p.1+3*p.2)
theorem true_symplectic (p q : V) : area (mapL p) (mapL q) = area p q := by simp [area,mapL]; grind
theorem opposite (p q : V) : area p q = -(area q p) := by simp [area]; grind
theorem bilinear_left (p q r : V) : area (add p q) r = area p r + area q r := by simp [area,add]; grind
theorem cross_cancellation (p q n m : V) (hs : area (add p n) (add q m) = area p q) :
 area p m - area q n = - area n m := by simp [area,add] at *; grind
theorem pressure_moment_times_group_norm (h eps : Int) : h+(-2*h-eps)+h = -eps := by omega
theorem strict_zero_harmonic_separation (n a : Int) (h:2*a<n) : n-2*a>0 := by omega
theorem weighted_cutoff_residual (n d : Int) (h:n>0) (hd:d≥0) : n-2*n-d<0 := by omega
theorem arbitrary_marks_product_decomposition (a b c d : Int) : (a-b)*(c-d)=a*c+b*d-(a*d+b*c) := by grind
theorem radical_offset_small : Nat.gcd (8*41) (3*41) = 41 := by decide
theorem grid_multiples_not_perfect : Nat.gcd (8*41) (8*41*13) = 8*41 := by decide
#print axioms true_symplectic
#print axioms opposite
#print axioms bilinear_left
#print axioms cross_cancellation
#print axioms pressure_moment_times_group_norm
#print axioms strict_zero_harmonic_separation
#print axioms weighted_cutoff_residual
#print axioms arbitrary_marks_product_decomposition
#print axioms radical_offset_small
#print axioms grid_multiples_not_perfect
end Bgs.NativeTorsionLinking
