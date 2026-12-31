import Std
/-!
Exact sign/quartic and spectral-balance scalar kernels.  The analytic crossing,
PVM shear, trace interpolation and the asymptotic native law are proved in the
companion text; no formalization of the full BGS conjecture is claimed.
-/
namespace Bgs.LieDispersionFinite

/-- The factor 1^m+(-1)^m produced by averaging one independent sign.
The unnormalized full sign sum is the product over coordinates. -/
def signFactor (k : Nat) : Int := if k%2=0 then 2 else 0

def signPoly (cs : List Nat) : Int := (cs.map signFactor).prod

theorem singletonKills (cs : List Nat) (h : 1 ∈ cs) : signPoly cs = 0 := by
  induction cs with
  | nil => simp at h
  | cons k ks ih =>
    simp only [List.mem_cons] at h
    rcases h with hk | ht
    · subst k
      simp [signPoly, signFactor]
    · have h0 := ih ht
      simp [signPoly] at h0 ⊢
      simp [h0]

theorem allEven (cs : List Nat) (h : ∀ k ∈ cs, k%2=0) :
    signPoly cs=(2:Int)^cs.length := by
  induction cs with
  | nil => simp [signPoly]
  | cons k ks ih =>
    have hk : k%2=0 := h k (by simp)
    have ht : ∀ z ∈ ks, z%2=0 := by
      intro z hz
      exact h z (by simp [hz])
    have h0 := ih ht
    simp only [signPoly, List.map_cons, List.prod_cons, List.length_cons] at h0 ⊢
    simp [signFactor, hk, h0, Int.pow_succ, Int.mul_comm]

/-- Unnormalized finite Rademacher pairing number: configurations either all
four equal or use two distinct labels, each twice. -/
theorem exactFourthNumber (n : Nat) :
    n*n+n*n+n*n = n+3*(n*(n-1))+2*n := by
  cases n with
  | zero => decide
  | succ k => simp; grind

/-- Constants in simultaneous Paley and upper-fourth truncation. -/
theorem probabilityLeft (pal bad : Rat) (h1 : 1/20 ≤ pal) (h2 : bad ≤ 1/80) :
    3/80 ≤ pal-bad := by grind

/-- The interpolation and zero trace force bounded mass of each sign. -/
theorem l1Budget : (60:Nat)^2 > 400*2^3 := by decide

theorem signBalance (p n : Rat) (h1 : p-n=0) (h2 : 1/60 ≤ p+n) :
    1/120 ≤ p ∧ 1/120 ≤ n := by grind

theorem massBeyondCut (h w : Rat) (hm : 1/120 ≤ h) (hw : w≤2/1000) :
    3/500 ≤ h-w := by grind

theorem crossingToFraction : (3:Nat)^2*1000000 > 20*500^2 := by decide

/-- Fractional/coset sign indicator covariance has exactly the q−1 centered
coordinates; this polynomial is its cross-multiplied purity identity. -/
theorem cosetPurity (k : Nat) : k^2+k=k*(k+1) := by grind

end Bgs.LieDispersionFinite
