import Lean

/-! Exact calendar and signed-support algebra for the logarithmic joint register.
These finite kernels do not formalize physical W6 or limiting cancellation. -/
namespace Bgs.LogOppositeSupportFinite

theorem alignedTriple (i j k b c Δ : Int)
    (hj : j ≤ i+b) (hj' : i+b<j+Δ) (hk:k≤i+c) (hk':i+c<k+Δ) :
    0≤i+b-j ∧ i+b-j<Δ ∧ 0≤i+c-k ∧ i+c-k<Δ := by omega

theorem floorLift (i j b z ε h : Int) (hj : j=i+z*h) (hb : b=z*h+ε) :
    i+b-j=ε := by grind

theorem bufferedCore (s u v d δ : Int) (hu:0≤u) (hv:0≤v)
    (hu':u≤δ) (hv':v≤δ) (_hd:δ≤d) :
    s+u≤s+δ ∧ s+δ+(d-δ)≤s+u+d ∧
    s+v+(δ-u)+(d-δ)≤s+v+d ∧ 0≤v+(δ-u) ∧ v+(δ-u)≤2*δ := by omega

/-- Two observed primary differences imply the genuine between-target lift. -/
theorem triangleDifference (x a b : Int) : (b-x)-(a-x)=b-a := by omega

/-- The first target of the second, rather than its auxiliary endpoint, is used. -/
theorem relayPair (x a b c e : Int) : (a-x, b-x)=((a-x)+(c-c),(b-x)+(e-e)) := by simp

theorem wrongTargetFails : ((12:Int)-3, (31:Int)-3) ≠ ((12:Int)-3, (14:Int)-3) := by decide

/-- If the first disjoint packing is small, assigned multi-leaf stars cover a majority. -/
theorem fallbackCoverage (n u omitted leaves : Nat) (hs : 4*u<n)
    (hb : omitted≤u) (hv : u+omitted+leaves=n) : n<2*leaves := by omega

/-- A nonzero quadratic pressure cost is available for all multiplicities >=3. -/
theorem threeShoreMargin (s d m : Nat) (hs : 3≤s) (hm : m=s*d) :
    177*d+21*m≤80*m := by
    have h := Nat.mul_le_mul_right d hs
    omega

theorem mixedDoubletonSurvives (h : Int) : h+(-h)=0 := by omega

theorem nonzeroMixedPair (h k : Int) (hs : h ≠ -k) : h+k≠0 := by omega

/-- Enlarged finite-group character restriction combines its deep slot linearly. -/
theorem virtualLinearGraph (u t x y α β : Int) :
    α*(x+y)+β*(u*(x+y)+t)=(α+β*u)*x+(α+β*u)*y+β*t := by grind

end Bgs.LogOppositeSupportFinite
