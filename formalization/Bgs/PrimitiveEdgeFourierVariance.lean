import Std

/-!
Finite Fourier arithmetic for the primitive-edge variance. We use Gaussian
integer coordinates for 4000 times the Fourier coefficients of the original
midpoint symbol. This file checks the sums and the forward overlap used
after the analytic autocorrelation formula. It does not derive that formula,
control its infinite tail, evaluate quantum traces or imply any pair law.
-/
set_option autoImplicit false
namespace Bgs.PrimitiveEdgeFourierVariance

abbrev Mode := Int × Int
abbrev GI := Int × Int

/-- Four times the Fourier coefficient of (1-cos(14πq))(1+cos(2πq)).
The four nonconstant frequencies are ±1, ±6, ±7 and ±8. -/
def r4 (k : Int) : Int :=
  if k == 0 then 4 else if k.natAbs == 1 then 2 else
  if k.natAbs == 7 then -2 else if k.natAbs == 6 || k.natAbs == 8 then -1 else 0

/-- 4000 times the midpoint coefficient. The imaginary ℓ=0 term is the
convolution with sin(2πq); the ±1 rows include the forced half-shift in q
and cos(α)=-3/5, sin(α)=4/5. -/
def coeff (n : Mode) : GI :=
  let (k,l) := n
  if l == 0 then
    ((if k.natAbs == 7 then 2000 else 0) + 100*r4 k - (if k == 0 then 400 else 0),
      5*(r4 (k+1) - r4 (k-1)))
  else if l.natAbs == 1 then
    let s : Int := (if k % 2 == 0 then 1 else -1) * r4 k
    (-3*s, -4*l*s)
  else (0,0)

def grid : List Mode :=
  (List.range 19).flatMap (fun i =>
    (List.range 3).map (fun j => (Int.ofNat i-9, Int.ofNat j-1)))
def support : List Mode := grid.filter (fun n => coeff n != (0,0))
def T (n : Mode) : Mode := (3*n.1+2*n.2, 4*n.1+3*n.2)
def intersections : List Mode := support.filter (fun n => coeff (T n) != (0,0))

/-- Real part of the product with the second Gaussian integer conjugated. -/
def dot (u v : GI) := u.1*v.1 + u.2*v.2

def f (n : Mode) : Int := 6*n.1*n.1 + 3*n.2*n.2
def diagonal : Int := (support.map (fun n =>
    dot (coeff n) (coeff n) * (f n - 8*n.1*n.2))).sum
def crossRational : Int := (intersections.map (fun n =>
    -4*n.1*n.1 * dot (coeff n) (coeff (T n)))).sum
def crossRadical : Int := (intersections.map (fun n =>
    2*f n * dot (coeff n) (coeff (T n)))).sum

set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

private theorem r4_outside (k : Int) (h : 8 < k.natAbs) : r4 k = 0 := by
  have hn : k ≠ 0 := by omega
  have h1 : k.natAbs ≠ 1 := by omega
  have h6 : k.natAbs ≠ 6 := by omega
  have h7 : k.natAbs ≠ 7 := by omega
  have h8 : k.natAbs ≠ 8 := by omega
  simp [r4, hn, h1, h6, h7, h8]

theorem coeff_outside (k l : Int) (h : 9 < k.natAbs ∨ 1 < l.natAbs) :
    coeff (k,l) = (0,0) := by
  rcases h with hk | hl
  · have h₀ : k ≠ 0 := by omega
    have h₇ : k.natAbs ≠ 7 := by omega
    simp [coeff, r4_outside k (by omega), r4_outside (k+1) (by omega),
          r4_outside (k-1) (by omega), h₀, h₇]
  · have h₀ : l ≠ 0 := by omega
    have h₁ : l.natAbs ≠ 1 := by omega
    simp [coeff, h₀, h₁]

/-- Every nonzero coefficient is in the enumerated grid; it is not merely
a search inside a proposed finite cutoff. -/
theorem support_complete (n : Mode) : n ∈ support ↔ coeff n ≠ (0,0) := by
  rcases n with ⟨k,l⟩
  simp only [support, List.mem_filter, bne_iff_ne]
  constructor
  · exact fun h => h.2
  · intro hn
    refine ⟨?_,hn⟩
    have hk : k.natAbs ≤ 9 := by
      by_cases h : k.natAbs ≤ 9
      · exact h
      · exact False.elim (hn (coeff_outside k l (Or.inl (by omega))))
    have hl : l.natAbs ≤ 1 := by
      by_cases h : l.natAbs ≤ 1
      · exact h
      · exact False.elim (hn (coeff_outside k l (Or.inr (by omega))))
    apply List.mem_flatMap.mpr
    refine ⟨(k+9).toNat,List.mem_range.mpr (by omega),?_⟩
    apply List.mem_map.mpr
    refine ⟨(l+1).toNat,List.mem_range.mpr (by omega),?_⟩
    have hi : Int.ofNat (k+9).toNat = k+9 := Int.toNat_of_nonneg (by omega)
    have hj : Int.ofNat (l+1).toNat = l+1 := Int.toNat_of_nonneg (by omega)
    apply Prod.ext <;> simp only <;> omega

/-- The two oriented cones outside the horizontal Fourier strip. -/
def escaped (n : Mode) : Prop := (0 < n.1 ∧ 1 < n.2) ∨ (n.1 < 0 ∧ n.2 < -1)

private theorem T_escaped (n : Mode) (h : escaped n) : escaped (T n) := by
  rcases n with ⟨k,l⟩
  simp only [escaped, T] at h ⊢
  omega

private theorem double_escaped (n : Mode) (hn : coeff n ≠ (0,0)) :
    escaped (T (T n)) := by
  rcases n with ⟨k,l⟩
  have hl : l.natAbs ≤ 1 := by
    by_cases h : l.natAbs ≤ 1
    · exact h
    · exact False.elim (hn (coeff_outside k l (Or.inr (by omega))))
  have h0 : k ≠ 0 ∨ l ≠ 0 := by
    by_cases hk : k = 0
    · right
      intro h
      subst k l
      exact hn (by decide)
    · exact Or.inl hk
  simp only [escaped, T]
  omega

private theorem escaped_zero (n : Mode) (h : escaped n) : coeff n = (0,0) := by
  rcases n with ⟨k,l⟩
  apply coeff_outside
  right
  simp only [escaped] at h
  omega

def iterate : Nat → Mode → Mode
  | 0,n => n
  | r+1,n => T (iterate r n)

/-- After the first forward overlap the mode can never return: at the
second iterate it has already entered a T-invariant cone outside |ℓ|≤1.
This certifies the truncation in the overlap index at ALL integer lags. -/
theorem no_further_overlap (n : Mode) (hn : coeff n ≠ (0,0)) (r : Nat) :
    coeff (iterate (r+2) n) = (0,0) := by
  have he : escaped (iterate (r+2) n) := by
    induction r with
    | zero => exact double_escaped n hn
    | succ r ih => exact T_escaped _ ih
  exact escaped_zero _ he

theorem finite_support :
    support.Nodup ∧ support.length = 32 ∧ coeff (7,0) = (1800,0) ∧ coeff (0,0) = (0,0) := by decide

theorem forward_overlap :
    intersections = [(-1,1),(1,-1)] ∧
    intersections.map (fun n => dot (coeff n) (coeff (T n))) = [-28,-28] := by decide

theorem coefficient_sums :
    diagonal = 1917946800 ∧ crossRational = 224 ∧ crossRadical = -1008 := by decide

/-- After division by π² the variance is A+B√2. The intensity formula gives
A=crossRational/4000², B=(diagonal+crossRadical)/(8·4000²).
These are the reduced values A=7/500000, B=29967903/2000000 with
denominators cleared. The proof checks the expanded symbol, not just
a rearrangement of the already simplified constants. -/
theorem reduced_coefficients :
    500000 * crossRational = 7 * (4000:Int)^2 ∧
    2000000 * (diagonal + crossRadical) = 29967903 * (8*(4000:Int)^2) := by
  obtain ⟨hd,ha,hb⟩ := coefficient_sums
  rw [hd, ha, hb]
  decide

#print axioms no_further_overlap
#print axioms coeff_outside
#print axioms support_complete
#print axioms finite_support
#print axioms forward_overlap
#print axioms coefficient_sums
#print axioms reduced_coefficients
end Bgs.PrimitiveEdgeFourierVariance
