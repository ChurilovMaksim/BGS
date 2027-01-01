import Std
/-! Exact finite kernels for complementary logical tomography, tied rare events,
the spectral mass cap, compact dimension bound, and the sharp rectangular code.
The genuine winding, group classification and asymptotic results are not formalized here. -/
namespace Bgs.ConnectedRareLogicalFinite

theorem complementaryPurities (r a b : Rat) :
 (r*b-a)+(r*a-b)=(r-1)*(a+b) := by grind

/-- On a diagonalized pair of three orthogonal diagonal-sector decompositions at most
two settings can be forbidden; a third setting detects every connected sector. -/
theorem synchronizedThree (a b : Fin 4) :
 ∃ j : Fin 3, j.val ≠ a.val ∧ j.val ≠ b.val := by decide +revert

theorem spectralMassCap (s t : Rat) (h : 2*t ≤ s) (ht : 0≤t) :
 s^2≤4*(s-t)^2 := by
 have h1 : 0≤s-2*t := by grind
 have h2 : 0≤3*s-2*t := by grind
 have z := Rat.mul_nonneg h1 h2
 grind

/-- Scalar kernel of the covariance argument: repeated tied rare overlaps need not
be independent. Only positivity plus a fixed marginal second moment is used. -/
theorem tiedMixedMoment (x y m : Rat) (hx : 0≤x) (hy : y≤m) :
 x*y≤x*m := by
 have h : 0≤m-y := by grind
 have z := Rat.mul_nonneg hx h
 grind

theorem manyTiedMixedMoments (xs : List (Rat × Rat)) (m : Rat)
 (h : ∀z∈xs, 0≤z.1 ∧ z.2≤m) :
 ((xs.map (fun p => p.1*p.2)).sum)≤(xs.map (fun p => p.1*m)).sum := by
 induction xs with
 | nil => simp
 | cons z zs ih =>
   have hz := h z (by simp)
   have hs : ∀y∈zs, 0≤y.1 ∧ y.2≤m := fun y hy =>
     h y (by simp [hy])
   have a := tiedMixedMoment z.1 z.2 m hz.1 hz.2
   have b := ih hs
   simp only [List.map_cons,List.sum_cons]
   grind

def oR (a b : Rat) := a+b-a*b

/-- Finite Boolean rectangle for the clipped true curvature -- no smooth transition values. -/
theorem rareOrRectangle (a b c d : Rat) :
 oR a c+oR b d-oR a d-oR b c = -(a-b)*(c-d) := by
 simp only [oR]; grind

theorem linearRectangle (a b c d : Rat) :
 (a+c)+(b+d)-(a+d)-(b+c)=0 := by grind

theorem optimizeRareAtFirstBand : (2*(13/41:Rat)-(13/41:Rat)^2)^2 >
  8*(13/41:Rat)^4 := by grind

/-- The probability of a disagreement around the rectangle is read at the same
scale as the actual variance, with its positive exact constant. -/
theorem exactSharpMass (x : Rat) :
 4*(13/41:Rat)^2*x = (52/69:Rat)*((2*(13/41:Rat)-(13/41:Rat)^2)*x) := by grind

/-- Recover any missing tail coordinate from the other three on the actual
integer code, with only addition/subtraction. These identities descend to all moduli. -/
theorem reconstructTail (u v y : Int) :
 (y+u)+(y+v)-(y+u+v)=y ∧
 (y+u)+(y+v)-y=y+u+v ∧
 y+(y+u+v)-(y+v)=y+u ∧ y+(y+u+v)-(y+u)=y+v := by omega

theorem centralRankCalibration (q s : Nat) :
 ((41^2*q*s)^2 : Nat)=41^4*q^2*s^2 := by grind

theorem hookNumerator (d j i : Int) (hi : i≤3) (hj : 0≤j) :
 d-3 ≤ d+j-i := by omega

theorem defaultCapHasSlack : 2*(3/4:Rat)-1>0 ∧ (1/4:Rat)<4/5 := by grind

#print axioms complementaryPurities
#print axioms synchronizedThree
#print axioms spectralMassCap
#print axioms tiedMixedMoment
#print axioms manyTiedMixedMoments
#print axioms rareOrRectangle
#print axioms linearRectangle
#print axioms optimizeRareAtFirstBand
#print axioms exactSharpMass
#print axioms reconstructTail
#print axioms centralRankCalibration
#print axioms hookNumerator
#print axioms defaultCapHasSlack
end Bgs.ConnectedRareLogicalFinite
