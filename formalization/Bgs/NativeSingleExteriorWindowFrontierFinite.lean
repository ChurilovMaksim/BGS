import Lean

/-! Finite certificate for the exact nonnegative Pareto bounds. No analytic
assertion on Bernstein spaces, the Fourier limit or the actual BGS law is formalized here. -/
namespace Bgs.NativeSingleExteriorWindowFrontierFinite

structure Obs where
  w : Rat
  z : Rat

def total : List Obs → Rat
 | [] => 0
 | v::r => v.w+total r

def first : List Obs → Rat
 | [] => 0
 | v::r => v.w*v.z+first r

def second : List Obs → Rat
 | [] => 0
 | v::r => v.w*v.z*v.z+second r

def admiss (v : Obs) : Prop := 0≤v.w ∧ -1≤v.z ∧ v.z≤1

theorem one_square_budget (v : Obs) (h : admiss v) : v.w*v.z*v.z≤v.w := by
  rcases h with ⟨hw,hl,hr⟩
  have t := Rat.mul_nonneg (show 0≤1-v.z by grind) (show 0≤1+v.z by grind)
  have t' := Rat.mul_nonneg hw t
  grind

theorem second_bounded (L : List Obs) (h : ∀ a∈L, admiss a) : second L≤total L := by
  induction L with
  | nil => simp [second,total]
  | cons a r ih =>
    have base := one_square_budget a (h a (by simp))
    have tl := ih (fun x hx => h x (by simp [hx]))
    simp [second,total];grind

/-- The same probability defines theta for both extremizers, even when its
support is not on the alternating nodes. -/
theorem witness_variance_budget (L : List Obs) (p : Rat)
    (h : ∀ a∈L, admiss a) (prob : total L=1) (mean : first L=2*p-1) :
    second L-first L*first L≤4*p*(1-p) := by
  have t:=second_bounded L h
  rw [prob] at t
  rw [mean]
  grind

theorem dual_overlap_mean (z p : Rat) (h : z=2*p-1) : (1+z)/2=p := by grind

theorem endpoint_variance_constant (p M : Rat) :
    (1-p)*M*M+p*(M-1)*(M-1)-p*(1-p)=(M-p)*(M-p) := by grind

theorem extremizing_endpoint_variance (p : Rat) :
    1-(2*p-1)*(2*p-1)=4*p*(1-p) := by grind

theorem sharp_minimum_square (p M T : Rat) (h : T=2*M-1) :
    (M-p)*(M-p)-(T*T-1)*p*(1-p)=(T*p-M)*(T*p-M) := by grind

theorem exact_pareto_derivative_numerator (p M : Rat) :
    -2*(M-p)*p*(1-p)-(M-p)*(M-p)*(1-2*p)=
       (M-p)*((2*M-1)*p-M) := by grind

theorem signed_center_difference (p M a b : Rat) :
    (M*a-(M-1)*b)-(p*a+(1-p)*b)=(M-p)*(a-b) := by grind

theorem two_channel_variance (p a b : Rat) :
   p*a*a+(1-p)*b*b-(p*a+(1-p)*b)*(p*a+(1-p)*b)=p*(1-p)*(a-b)*(a-b) := by grind

theorem positive_mean_upper (p M a b : Rat) (_hp : 0≤p) (hp1 : p≤1)
    (hm : 1≤M) (hb : 0≤b) : p*(M*a-(M-1)*b)≤M*(p*a+(1-p)*b) := by
  have t:=Rat.mul_nonneg (show 0≤M-p by grind) hb
  grind

theorem mean_only_degeneracy (T : Rat) (h : 1<T) : 0<T-1 := by grind

end Bgs.NativeSingleExteriorWindowFrontierFinite
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.one_square_budget
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.second_bounded
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.witness_variance_budget
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.dual_overlap_mean
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.endpoint_variance_constant
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.extremizing_endpoint_variance
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.sharp_minimum_square
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.exact_pareto_derivative_numerator
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.signed_center_difference
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.two_channel_variance
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.positive_mean_upper
#print axioms Bgs.NativeSingleExteriorWindowFrontierFinite.mean_only_degeneracy
