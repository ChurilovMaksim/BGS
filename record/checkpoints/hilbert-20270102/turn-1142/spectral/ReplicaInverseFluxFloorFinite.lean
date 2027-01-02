import Std
/-! Exact finite algebra used by the true resonance boundary detector, the
squared-sinc pair-energy floor and clock stability. Meromorphic, probabilistic
and limiting convergence arguments are proved in the two accompanying texts,
not assumed or claimed formalized by these finite certificates. -/
namespace BGS.ReplicaInverseFluxFloor

/-- At a true resonance (a+ib)(s-iv)=2ig: eliminate the tangential coordinate. -/
theorem exteriorDepthIdentity (a b s v g : Rat) (hre : a*s+b*v=0)
 (him : b*s-a*v=2*g) : b*(s*s+v*v)=2*g*s := by
 calc b*(s*s+v*v) = (b*s-a*v)*s + v*(a*s+b*v) := by grind
      _ = 2*g*s := by rw [him,hre]; grind

/-- The state conditioned on a small retained mark moves in signed (negative K) tangent direction. -/
theorem linearizedSignedSlope (a b k : Rat) (he : a+b*k=0) :
 a=(-k)*b := by grind

/-- The exterior root expansion has vertical coefficient 2/(1+K²), never zero. -/
theorem verticalCoefficientNonzero (b k : Rat) (he : b*(1+k*k)=2) :
 b≠0 := by intro hb; grind

/-- A nonzero small-depth slope determines the original finite part before bias correction. -/
theorem isolatedTangencyInvertible (a b k v : Rat) (hb : b≠0)
 (he : a+b*k=0) (hf : a=b*v) : k = -v := by
 have hp : b*(k+v)=0 := by grind
 grind

/-- Debias two tangent histogram cells before normalizing. -/
theorem debiasRatio (p q wp wq ap aq x y : Rat)
 (hw : wp≠0) (hv : wq≠0) (h1 : ap=wp*p) (h2 : aq=wq*q)
 (h3 : x*wp=ap) (h4 : y*wq=aq) : x*q=y*p := by
 have ha : wp*(x-p)=0 := by grind
 have hb : wq*(y-q)=0 := by grind
 have hx : x=p := by grind
 have hy : y=q := by grind
 rw [hx,hy]; grind

/-- The escaped tag is uniquely recovered after subtracting the finite-part baseline. -/
theorem centeredTag (m c base v : Rat) (h1 : m=c+base) (h2 :v= -m) :
 c= -v-base := by grind

/-- Positive Taylor remainder after clearing the clock tangent-plane gap's denominator. -/
theorem inverseSquareTangent (g c : Rat) :
 4*c^3-4*g^2*c+8*(g-c)*g^2=4*(g-c)^2*(2*g+c) := by grind

/-- Strictness: zero tangent debt forces the reference gap. -/
theorem zeroTangentDebt (g c : Rat) (hg : 0<g) (hc : 0<c)
 (hz : 4*c^3-4*g^2*c+8*(g-c)*g^2=0) : g=c := by
 have hprod : 4*(g-c)^2*(2*g+c)=0 := by rw [← inverseSquareTangent]; exact hz
 have hpos : 2*g+c≠0 := by grind
 have hm : 4*(g-c)^2=0 := (Rat.mul_eq_zero.mp hprod).resolve_right hpos
 have hs : (g-c)^2=0 := (Rat.mul_eq_zero.mp hm).resolve_left (by decide)
 have h : (g-c)*(g-c)=0 := by grind
 cases Rat.mul_eq_zero.mp h <;> grind

/-- Raw CUE pair energy plus the deterministic pedestal gives mean (N-1)/N,
after multiplying by the positive 3N² denominator. -/
theorem cueMeanFluxNumerator (n : Rat) :
 (n-1)*(n-2) + 2*(n-1)*(n+1) = 3*n*(n-1) := by grind

/-- A length-biased enclosing gap cannot overcharge a rare bad label set beyond total L¹ debt. -/
theorem enclosingGapBias (mass n reference count err : Rat)
 (h1 : mass≤reference*count+err) (h2 :reference*count+err≤n) :
 mass≤n := by grind

/-- Sum of ordered |j-k| over a grid; enlarging the grid adds n(n+1). -/
def gridDistance : Nat → Rat
 | 0 => 0
 | n+1 => gridDistance n + (n:Rat)*((n:Rat)+1)

/-- The finite ordered triangular law converges after cubic normalization to 1/3. -/
theorem gridTriangularFirstMoment (n : Nat) :
 3*gridDistance n=(n:Rat)*((n:Rat)-1)*((n:Rat)+1) := by
 induction n with
 | zero => simp [gridDistance]
 | succ n ih =>
   simp only [gridDistance, Rat.natCast_add, Rat.natCast_ofNat]
   calc 3*(gridDistance n + (n:Rat)*((n:Rat)+1))
      =3*gridDistance n+3*(n:Rat)*((n:Rat)+1) := by grind
    _ = _ := by rw [ih]; grind

end BGS.ReplicaInverseFluxFloor
