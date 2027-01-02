import Std
/-! Bounded root-string, moment and normalisation constituents for the SU(2)
one-port estimate. The separate OnePortSharpGelfandTsetlin file proves the full
sharp component-swap injection. These finite lemmas do not assert formalization
of the analytic Haar disintegration or determinantal cumulant theorem. -/
namespace BGS.HeisenbergOnePort

/-- The companion coordinate on a U(2) string belongs to the same whole interval. -/
theorem reflectedCompanion (l u a : Int) (hl : l≤a) (hu : a≤u) :
 l≤l+u-a ∧ l+u-a≤u := by omega

/-- Opposite coordinate signs guarantee one genuine zero state in that string,
with no parity restriction beyond the ordinary integral U(2) spacing. -/
theorem rootStringContainsZero (l u a : Int) (hl : l≤a) (hu : a≤u)
 (hop : (0<a ∧ l+u-a<0) ∨ (a<0 ∧ 0<l+u-a)) : l≤0 ∧ 0≤u := by omega

/-- The signed small integer cells inject into a consecutive length-2M lattice window. -/
def signCell (M a : Int) := if a<0 then a+M else a+M-1

theorem signCellBounds (m a : Int) (hm : 0≤m) (ha : -m≤a) (hb : a≤m) (hn : a≠0) :
 0≤signCell m a ∧ signCell m a<2*m := by unfold signCell; split <;> omega

theorem signCellUnique (m a b : Int) (ha : a≠0) (hb : b≠0)
 (h : signCell m a=signCell m b) : a=b := by
 unfold signCell at h
 split at h <;> split at h <;> omega

/-- Exact normalization of the quadratic invariant trace form on sl_N. -/
theorem casimirNormalization (n c t v : Rat)
 (hC : t=c*(n^2-1)) (hV : n*v=c*(n-1)) : n*(n+1)*v=t := by
 calc n*(n+1)*v=(n*v)*(n+1) := by grind
      _=t := by rw [hV,hC];grind

/-- Two Markov exceptional sets charge at most one half of the total mass. -/
theorem retainedMeasure (p z a b : Rat) (h1 : z≤1/4) (h2 :a≤1/4)
 (h3 : b≤z+a) (h4 : p=1-b) : 1/2≤p := by grind

/-- The Cauchy minority estimate is stable at exact sign counts. -/
theorem matchingOppositeMass (r s w t : Rat) (hr : 1/4≤r)
 (hs : r*r≤s) (hc :s≤4*w*t) : 1≤64*w*t := by
 have hp : (r-1/4)*(r+1/4)≥0 := Rat.mul_nonneg (by grind) (by grind)
 grind

/-- Truncating the chosen majority sign retains at least an eighth of all coordinates. -/
theorem keepSmallMajority (u t g : Rat) (hu : 1/4≤u) (ht : t≤1/8)
 (he : u≤g+t) : 1/8≤g := by grind

/-- The bounded-window event in a fixed string controls the normalised invariant dimension. -/
theorem wholeStringBudget (e q m w : Rat) (hw : 0≤w)
 (he : 1≤1024*w*e) (hq :e≤2*m*q) : 1≤2048*w*m*q := by
 have hh := Rat.mul_le_mul_of_nonneg_left hq (c:=1024*w) (by grind)
 calc 1≤1024*w*e := he
      _≤(1024*w)*(2*m*q) := hh
      _=2048*w*m*q := by grind

/-- Each ordered block partition with rank-kernel dimension c has the asserted exponent. -/
theorem countedFrequencyExponent (p b c : Int) :
 (-2*p)+(p-(b-c))+b=c-p := by omega

/-- A fourth-level pairing can only retain two connected components. -/
theorem centeredFourBound (c : Nat) (hc : 2*c≤4) : c≤2 := by omega

/-- Pair-energy on a true plateau: distinct modes contribute a nonpositive covariance. -/
theorem plateauCrossSign (n h : Rat) (hh : h≤n) : -(n-h)≤0 := by grind

end BGS.HeisenbergOnePort
