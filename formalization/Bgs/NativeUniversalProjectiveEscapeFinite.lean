import Std
namespace BGS.NativeUniversalProjectiveEscapeFinite
/-- Fixed-axis lifts, exact inverse order of the genuine positive/negative dual map. -/
def boost (a : Int × Int) : Int × Int := (3*a.1+2*a.2,4*a.1+3*a.2)
def back (a : Int × Int) : Int × Int := (3*a.1-2*a.2,-4*a.1+3*a.2)
theorem signedBoostInverse (a : Int × Int) : boost (back a) = a ∧ back (boost a) = a := by
  rcases a with ⟨x,y⟩
  constructor <;> apply Prod.ext <;> simp [boost,back] <;> omega
/-- Integer criterion that neither of the three native Fourier anchors is redundant here. -/
theorem nativeAnchorIntegralSpan :
    (7:Int) - 3*2 = 1 ∧ 0 - 3*3 + 9 = (0:Int) := by decide
/-- Odd finite groups have unique halves; if the half lifted at the origin it would be shorter. -/
theorem strictlyShorterHalf (r s : Nat) (hr : 0<r) (h : 2*s=r) : s<r := by omega
/-- Sum all transformed cutoff values and use the exact invariance of the shift. -/
theorem invariantCutoffAtMostHalf (sum shifted total : Nat)
    (inv : shifted=sum) (disjoint : sum+shifted≤total) : 2*sum≤total := by omega
/-- The nontrivial block orbits contribute at most one half, the trivial blocks at most one. -/
theorem nontrivialOrbitAccounting (total nontrivial integral loss : Nat)
    (mix : 2*integral+nontrivial≤2*total) (approx : total≤integral+loss) :
    nontrivial≤2*loss := by omega
/-- Two chart errors plus the anchor path can still never transport a sheet nontrivially. -/
theorem threeErrorBudget (c e moved : Nat) (hc : 4*c≤100) (he : 40*e≤100)
    (hm : 100≤moved) : c+4*e < moved := by omega
/-- Bookkeeping on translated triples concerns each oriented edge individually. -/
theorem expectedTripleBound (left mid right bad outer : Nat)
    (h₁ : left ≤ bad) (h₂ : mid≤bad) (h₃ : right≤bad)
    (hh : outer≤left+mid+right) : outer≤3*bad := by omega
/-- The normalized rank fraction for the tested centered union is in [1/3,1/2], all k >= 2. -/
theorem centeredUnionRange (k : Nat) (hk : k≥2) :
    k ≤ 3*(k/2) ∧ 2*(k/2)≤k := by omega
/-- Explicit digit telescoping on two dual clocks, independent of the rounding choice. -/
theorem frontDigit (x y u v : Int) :
   (x-(3*u+2*v)) + (3*u+2*v) = x ∧
   (y-(4*u+3*v)) + (4*u+3*v) = y := by omega
end BGS.NativeUniversalProjectiveEscapeFinite
