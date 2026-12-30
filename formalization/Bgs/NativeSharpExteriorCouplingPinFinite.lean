import Lean

/-! Finite signed/positive sampling, a robust dual lower bound, and the even
Picard factorial denominator. No formalization of Fourier convergence, the
half-plane uniqueness theorem or the physical BGS limit is claimed. -/
namespace Bgs.NativeSharpExteriorCouplingPinFinite

structure Sample where
  pos : Rat
  neg : Rat
  dual : Rat

def tv : List Sample → Rat
 | [] => 0
 | a::r => a.pos+a.neg+tv r

def evaluation : List Sample → Rat
 | [] => 0
 | a::r => (a.pos-a.neg)*a.dual+evaluation r

def legal (a : Sample) (t : Rat) : Prop :=
  0≤a.pos ∧ 0≤a.neg ∧ -1≤t*a.dual ∧ t*a.dual≤1

theorem single_dual_price (a : Sample) (t : Rat) (h : legal a t) :
  t*((a.pos-a.neg)*a.dual)≤a.pos+a.neg := by
  rcases h with ⟨hp,hn,hl,hr⟩
  have u := Rat.mul_nonneg hp (show 0≤1-t*a.dual by grind)
  have v := Rat.mul_nonneg hn (show 0≤1+t*a.dual by grind)
  grind

/-- The gap certificate's pointwise projection inequality summed over arbitrary
positive and negative sample weights. The nodes and number of points are free. -/
theorem finite_dual_price (L : List Sample) (t : Rat) (h : ∀ a∈L, legal a t) :
   t*evaluation L≤tv L := by
  induction L with
  | nil => simp [evaluation,tv]
  | cons a r ih =>
    have base := single_dual_price a t (h a (by simp))
    have tail := ih (fun v hv => h v (by simp [hv]))
    simp [evaluation,tv];grind

theorem robust_approximate_price (L : List Sample) (t e : Rat) (ht : 0≤t)
    (h : ∀ a∈L, legal a t) (reproduce : 1-e≤evaluation L) :
    (1-e)*t≤tv L := by
  have p := finite_dual_price L t h
  have q := Rat.mul_nonneg ht (show 0≤evaluation L-(1-e) by grind)
  grind

theorem jordan_masses (p n t : Rat) (mass : p-n=1) (var : p+n=t) :
  2*p=t+1 ∧ 2*n=t-1 := by grind

theorem strict_both_jordan (p n t : Rat) (mass : p-n=1) (var : p+n=t)
    (ht : 1<t) : 0<p ∧ 0<n := by grind

/-- Calibration equality when the real dual has its alternating exact signs. -/
theorem attained_at_dual_extrema (p n a b t : Rat) (hp : t*a=1) (hn : t*b=(-1)) :
  t*(p*a-n*b)=p+n := by grind

theorem positive_benchmark_transfer (p n expected measuredPlus measuredMinus : Rat)
    (mass : p-n=1) : p*measuredPlus-n*measuredMinus-expected=
    p*(measuredPlus-expected)-n*(measuredMinus-expected) := by grind

theorem normalized_tail_identity (z x drop total : Rat)
    (h : z*x=total-drop) : z*(x-total)=(1-z)*total-drop := by grind

def fact : Nat → Nat
 | 0 => 1
 | n+1 => (n+1)*fact n

/-- The two integrations in each Volterra step use these successive factors. -/
theorem even_factorial_step (n : Nat) :
  fact (2*n+2)=(2*n+2)*(2*n+1)*fact (2*n) := by
  change (2*n+2)*((2*n+1)*fact (2*n))=(2*n+2)*(2*n+1)*fact (2*n)
  exact (Nat.mul_assoc _ _ _).symm

theorem additive_wave_majorant (v t r e : Rat) :
    r*r*(v-t)*e=(r*r*v)*e-(r*r*t)*e := by grind

theorem exterior_square_gap (R t h : Rat) (hn : 0≤t*t)
    (node : h*h=R*R+t*t) : R*R≤h*h := by grind

theorem interval_frequency_damping (B r w t : Rat)
    (wb : -B≤w ∧ w≤B) (tr : -r≤t ∧ t≤r) :
    -(B+r)≤w+t ∧ w+t≤B+r := by grind

end Bgs.NativeSharpExteriorCouplingPinFinite
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.single_dual_price
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.finite_dual_price
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.robust_approximate_price
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.jordan_masses
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.strict_both_jordan
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.attained_at_dual_extrema
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.positive_benchmark_transfer
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.normalized_tail_identity
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.even_factorial_step
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.additive_wave_majorant
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.exterior_square_gap
#print axioms Bgs.NativeSharpExteriorCouplingPinFinite.interval_frequency_damping
