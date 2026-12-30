import Lean

/-! Exact finite proof of the five-channel copositive obstruction. The analytic
stationarity, vague-closure theorem and infinite-dimensional construction are
not asserted to have been formalized. -/
namespace Bgs.NativeCompleteQuadraticDefectPentagonFinite

def pent (a b c d e : Rat) : Rat :=
  (a+b+c+d+e)*(a+b+c+d+e)-4*(a*b+b*c+c*d+d*e+e*a)

theorem pent_rotation (a b c d e : Rat) : pent a b c d e=pent b c d e a := by
  unfold pent;grind

theorem square_nonnegative (x : Rat) : 0≤x*x := by
  by_cases hx : 0≤x
  · exact Rat.mul_nonneg hx hx
  · have hn : 0≤ -x := by grind
    have h := Rat.mul_nonneg hn hn
    grind

theorem zero_site_identity (a b c d : Rat) :
    pent a b c d 0=(a+c-b-d)*(a+c-b-d)+4*a*d := by
  unfold pent;grind

theorem minimum_shift_identity (a b c d t : Rat) :
    pent (a+t) (b+t) (c+t) (d+t) t=
      pent a b c d 0+2*t*(a+b+c+d)+5*t*t := by
  unfold pent;grind

theorem last_is_minimum (a b c d e : Rat) (he : 0≤e)
    (ha : e≤a) (hb : e≤b) (hc : e≤c) (hd : e≤d) : 0≤pent a b c d e := by
  have ha0 : 0≤a-e := by grind
  have hd0 : 0≤d-e := by grind
  have hx := Rat.mul_nonneg ha0 hd0
  have hs := square_nonnegative ((a-e)+(c-e)-(b-e)-(d-e))
  have ht := Rat.mul_nonneg he (show 0≤(a-e)+(b-e)+(c-e)+(d-e) by grind)
  have he2 := square_nonnegative e
  have ident := minimum_shift_identity (a-e) (b-e) (c-e) (d-e) e
  have zero := zero_site_identity (a-e) (b-e) (c-e) (d-e)
  grind

/-- Full five-variable copositivity, not just checking finitely many vectors. -/
theorem pentagon_copositive (a b c d e : Rat) (ha : 0≤a) (hb : 0≤b)
    (hc : 0≤c) (hd : 0≤d) (he : 0≤e) : 0≤pent a b c d e := by
  have rot1:=pent_rotation a b c d e
  have rot2:=pent_rotation b c d e a
  have rot3:=pent_rotation c d e a b
  have rot4:=pent_rotation d e a b c
  by_cases ea : e≤a ∧ e≤b ∧ e≤c ∧ e≤d
  · exact last_is_minimum a b c d e he ea.1 ea.2.1 ea.2.2.1 ea.2.2.2
  by_cases aa : a≤b ∧ a≤c ∧ a≤d ∧ a≤e
  · have v:=last_is_minimum b c d e a ha aa.1 aa.2.1 aa.2.2.1 aa.2.2.2
    grind
  by_cases ba : b≤c ∧ b≤d ∧ b≤e ∧ b≤a
  · have v:=last_is_minimum c d e a b hb ba.1 ba.2.1 ba.2.2.1 ba.2.2.2
    grind
  by_cases ca : c≤d ∧ c≤e ∧ c≤a ∧ c≤b
  · have v:=last_is_minimum d e a b c hc ca.1 ca.2.1 ca.2.2.1 ca.2.2.2
    grind
  have da : d≤e ∧ d≤a ∧ d≤b ∧ d≤c := by grind
  have v:=last_is_minimum e a b c d hd da.1 da.2.1 da.2.2.1 da.2.2.2
  grind

def total : List Rat → Rat
  | [] => 0
  | a::r => a+total r

theorem conic_nonneg (v : List Rat) (h : ∀ x∈v, 0≤x) : 0≤total v := by
  induction v with
  | nil => simp [total]
  | cons a xs ih =>
    have h1:=h a (by simp)
    have h2:=ih (fun x hx => h x (by simp [hx]))
    simp [total];grind

/-- Five diagonal entries of one, ten directed nearest-neighbor entries b,
ten excluded second-neighbor entries zero. The sharp upper b is 1/2. -/
theorem exact_threshold (b : Rat) : 0≤5-10*b ↔ b≤1/2 := by grind

theorem three_fifths_excluded : 5-10*(3/5:Rat)= -1 := by grind
theorem motif_mixture (b : Rat) : (1-2*b)+2*b=1 := by grind
theorem legal_mix_if_small (b : Rat) (h : b≤1/2) : 0≤1-2*b := by grind
theorem strict_dnn_gap_squared : (3:Rat)^2*5<(10-3:Rat)^2 := by grind

end Bgs.NativeCompleteQuadraticDefectPentagonFinite

#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.pent_rotation
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.square_nonnegative
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.zero_site_identity
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.minimum_shift_identity
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.last_is_minimum
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.pentagon_copositive
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.conic_nonneg
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.exact_threshold
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.three_fifths_excluded
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.motif_mixture
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.legal_mix_if_small
#print axioms Bgs.NativeCompleteQuadraticDefectPentagonFinite.strict_dnn_gap_squared
