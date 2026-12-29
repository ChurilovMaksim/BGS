import Std
/-! Narrow algebraic kernel only: pointwise traceless IE, fibers and exact signatures.
No semiclassical gap, trace asymptotic or BGS statement is formalized here. -/
namespace Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite

/-- One entry for each mask: keep the original multiplicity N, or pin the full zero label. -/
def maskTerms (N : Int) : List Bool → List Int
  | [] => [1]
  | z :: zs => ((maskTerms N zs).map (fun q => N*q)) ++
               ((maskTerms N zs).map (fun q => (if z then (-1:Int) else 0)*q))

theorem sumScaled (a : Int) (xs : List Int) :
    (xs.map (fun x => a*x)).sum = a*xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih, Int.mul_add]

/-- Variable tensor degree, with a Boolean giving whether the *full* residue is zero.
Summing this identity only over compatible fibers is the exact rank IE. -/
theorem tracelessMaskIdentity (N : Int) (zs : List Bool) :
    (maskTerms N zs).sum = (zs.map (fun z => N-(if z then 1 else 0))).prod := by
  induction zs with
  | nil => simp [maskTerms]
  | cons z zs ih =>
    cases z <;> simp only [maskTerms, List.sum_append, sumScaled, ih, List.map_cons,
      List.prod_cons, Bool.false_eq_true, if_false, if_true] <;> grind

/-- Translation of *any* two-weight congruence fiber to its kernel fiber, with
negative and nonunit weights and no invertibility assumption. -/
theorem translatedFiber (A B M c u v s x y : Int)
    (h : A*u+B*v=c+M*s) :
    (∃ t : Int, A*x+B*y=c+M*t) ↔ (∃ t : Int, A*(x-u)+B*(y-v)=M*t) := by
  constructor
  · rintro ⟨t,ht⟩
    exact ⟨t-s,by grind⟩
  · rintro ⟨t,ht⟩
    exact ⟨t+s,by grind⟩

/-- Given actual cyclic image sizes u and v and equal fiber cardinality f,
its nonunit count is f*g_N=h*g_K, not necessarily f=h. -/
theorem fiberRatioIdentity (N K h gN gK u v f : Nat)
    (hn : N=gN*u) (hk : K=gK*v) (hd : N=h*K) (hf : u=f*v) (hv : 0<v) :
    f*gN=h*gK := by
  apply Nat.eq_of_mul_eq_mul_right hv
  calc
    f*gN*v = gN*(f*v) := by grind
    _ = N := by rw [←hf,←hn]
    _ = h*gK*v := by rw [hd,hk]; grind

/-- Equality of every nonzero level-set membership bit detects actual equality,
including the unlisted zero level. -/
theorem integerAtom (a b : Int) :
    (∀ w : Int, w≠0 → (a=w ↔ b=w)) ↔ a=b := by
  constructor
  · intro h
    by_cases ha : a=0
    · by_cases hb : b=0
      · omega
      · exact (h b hb).2 rfl
    · exact ((h a ha).1 rfl).symm
  · intro h w _
    simp [h]

/-- N=9, coefficient (3,0), full target ring K=9: the scalar correction is
applied before summation and the entirely unobserved tape has multiplicity 80. -/
def rankExample (c : Nat) : Nat :=
  ((List.range 9).map (fun x => ((List.range 9).map (fun y =>
    if (3*x)%9=c then (9-(if x=0 then 1 else 0))*(9-(if y=0 then 1 else 0)) else 0)).sum)).sum

theorem exactNonunitRankExample : rankExample 0=2080 ∧ rankExample 3=2160 ∧
    rankExample 6=2160 ∧ rankExample 1=0 := by decide

/-- There are three, not h=9, full weighted totals over residual total 3. -/
theorem exactCompositeLiftExample :
    (List.range 135).filter (fun x => x%9==0 && x%15==3)=[18,63,108] := by decide

end Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite
#print axioms Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite.tracelessMaskIdentity
#print axioms Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite.translatedFiber
#print axioms Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite.fiberRatioIdentity
#print axioms Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite.integerAtom
#print axioms Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite.exactNonunitRankExample
#print axioms Bgs.NativeIntegerWeightIncidenceRawCongruenceFinite.exactCompositeLiftExample
