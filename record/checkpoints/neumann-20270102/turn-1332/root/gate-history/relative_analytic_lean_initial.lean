import Std
/-! Finite algebraic kernels for quantitative and quasihyperbolic companions.
No formalization of complex analytic propagation, Gelfond/Lind, or the Egorov limits. -/
namespace Bgs.RelativeFidelityAnalyticFinite

theorem affine_centralizer_error (a h t eps gx e1 d c : Int)
  (hh : h + a*eps + t = gx + e1 + d + c) :
  t-d = gx-h-a*eps+e1+c := by grind

theorem subtract_mean_linear (x y a m f c : Int) (h : y-a*x=f+c) (hc : m-a*m=c) :
  (y-m)-a*(x-m)=f := by grind

theorem finite_geometric_step (a z k f g : Int) (h : f=(1-a)*z) :
  f+(1-a)*(k-z)=(1-a)*k := by grind

theorem phase_product_norm (x y a b : Int) :
  (a*x-b*y)^2+(a*y+b*x)^2=(a*a+b*b)*(x*x+y*y) := by grind

theorem growing_clock_budget (A B C : Int) (h : A ≥ 2*B+C) : A-B-C ≥ B := by omega

theorem exact_neutral_norm_inverse (m n a b : Int) :
   (a*m-b*n)^2+(a*n+b*m)^2=(a*a+b*b)*(m*m+n*n) := by grind

theorem disk_chain_log (B k c : Nat) (h : 1 ≤ B) (hk : 1 ≤ k) :
   B ≤ k*B+c := by
  have t := Nat.mul_le_mul_right B hk
  omega

theorem product_loss (a b C : Nat) (h : a ≤ C) (h2 : b ≤ C) : a*b ≤ C*C :=
  Nat.mul_le_mul h h2

theorem fejer_rate_quadratic (l R E : Nat) (h : l*l ≤ l*R+E) (hl : R ≤ l) :
   (l-R)*(l-R) ≤ E := by
  have h1 : (l-R)+R=l := Nat.sub_add_cancel hl
  have h2 : (l-R)*(l-R)+ (l-R)*R + ((l-R)*R+R*R)=l*l := by grind
  have h3 : (l-R)*R+R*R=l*R := by grind
  omega

theorem scalar_congruence_diff (a b x y : Int) :
  a*x*y*(x-y)-b*(x-y)=(x-y)*(a*x*y-b) := by grind

#print axioms affine_centralizer_error
#print axioms subtract_mean_linear
#print axioms finite_geometric_step
#print axioms phase_product_norm
#print axioms growing_clock_budget
#print axioms exact_neutral_norm_inverse
#print axioms disk_chain_log
#print axioms product_loss
#print axioms fejer_rate_quadratic
#print axioms scalar_congruence_diff
end Bgs.RelativeFidelityAnalyticFinite
