import Mathlib.Analysis.InnerProductSpace.SingularValues
import Mathlib.Analysis.InnerProductSpace.NormDet
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Exact finite complex Hilbert-space constituents for TRACE-1841/1842.
No native projected arc estimate, Schatten asymptotic or occupancy UI
conclusion is implied without its separate mathematical inputs. -/
namespace Bgs.StaticExterior
open Module InnerProductSpace
open scoped BigOperators

section Graph
variable {H P R : Type*}
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] [FiniteDimensional ℂ H]
  [NormedAddCommGroup P] [InnerProductSpace ℂ P] [FiniteDimensional ℂ P]
  [NormedAddCommGroup R] [InnerProductSpace ℂ R] [FiniteDimensional ℂ R]

/-- Genuine finite-dimensional inverse of a strictly radially damped
contraction, with no spectral gap requirement. -/
theorem radial_invertible (V : H →ₗ[ℂ] H) (r : ℝ)
    (hr : 0 ≤ r) (hr1 : r < 1) (hV : ∀ x, ‖V x‖ ≤ ‖x‖) :
    ∃ B : H →ₗ[ℂ] H,
      (LinearMap.id-(r:ℂ) • V).comp B = LinearMap.id ∧
      B.comp (LinearMap.id-(r:ℂ) • V) = LinearMap.id := by
  let L : H →ₗ[ℂ] H := LinearMap.id-(r:ℂ) • V
  have hL : Function.Injective L := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    change x-(r:ℂ) • V x=0 at hx
    have hh := congrArg (fun y : H => ‖y‖) (sub_eq_zero.mp hx)
    rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hr] at hh
    by_contra hn
    have hpos := norm_pos_iff.mpr hn
    have hle := mul_le_mul_of_nonneg_left (hV x) hr
    nlinarith
  let e := LinearEquiv.ofInjectiveEndo L hL
  let B := e.symm.toLinearMap
  refine ⟨B,?_,?_⟩
  · ext x
    exact e.apply_symm_apply x
  · ext x
    exact e.symm_apply_apply x

omit [FiniteDimensional ℂ H] in
/-- Resolvent normalized by h=1-r is an actual contraction. -/
theorem normalized_resolvent_contracts (V B : H →ₗ[ℂ] H) (r : ℝ)
    (hr : 0 ≤ r) (hr1 : r < 1) (hV : ∀ x, ‖V x‖ ≤ ‖x‖)
    (hB : (LinearMap.id-(r:ℂ) • V).comp B = LinearMap.id)
    (x : H) :
    ‖((↑(1-r):ℂ) • B) x‖ ≤ ‖x‖ := by
  have he := congrArg (fun T : H →ₗ[ℂ] H => T x) hB
  change B x-(r:ℂ) • V (B x)=x at he
  have hl : ‖B x‖ ≤ ‖x‖+r*‖V (B x)‖ := by
    have hh := norm_add_le x ((r:ℂ) • V (B x))
    rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hr] at hh
    have h : B x=x+(r:ℂ) • V (B x) := by
      calc
        _ = (B x-(r:ℂ) • V (B x))+(r:ℂ) • V (B x) := by abel
        _ = _ := congrArg (fun y : H => y+(r:ℂ) • V (B x)) he
    simpa only [← h] using hh
  have hh := mul_le_mul_of_nonneg_left (hV (B x)) hr
  change ‖((↑(1-r):ℂ) • B x)‖ ≤ ‖x‖
  rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (by linarith)]
  linarith

/-- Static graph identity from the actual two complementary inclusions,
not from a presumed resolvent comparison. -/
theorem static_graph (V : H →ₗ[ℂ] H) (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H)
    (X : R →ₗ[ℂ] P)
    (_hii : i.adjoint.comp i = LinearMap.id)
    (_hJJ : J.adjoint.comp J = LinearMap.id)
    (_hiJ : i.adjoint.comp J = 0)
    (_hJi : J.adjoint.comp i = 0)
    (hsplit : i.comp i.adjoint + J.comp J.adjoint = LinearMap.id)
    (hX : X-(i.adjoint.comp V).comp (i.comp X) = (i.adjoint.comp V).comp J) :
    let Z := J+i.comp X
    let W := (J.adjoint.comp V).comp Z
    V.comp Z = i.comp X+J.comp W ∧
      (LinearMap.id-V).comp Z = J.comp (LinearMap.id-W) := by
  let Z := J+i.comp X
  let W := (J.adjoint.comp V).comp Z
  have hp : (i.adjoint.comp V).comp Z = X := by
    rw [show (i.adjoint.comp V).comp Z =
        (i.adjoint.comp V).comp J + (i.adjoint.comp V).comp (i.comp X) by
          simp [Z,LinearMap.comp_add]]
    rw [← hX]
    abel
  have hv : V.comp Z = i.comp X+J.comp W := by
    calc
      _ = (i.comp i.adjoint + J.comp J.adjoint).comp (V.comp Z) := by simp [hsplit]
      _ = _ := by
        rw [LinearMap.add_comp]
        change i.comp ((i.adjoint.comp V).comp Z)+J.comp ((J.adjoint.comp V).comp Z) = _
        rw [hp]
  refine ⟨hv,?_⟩
  rw [LinearMap.sub_comp,LinearMap.id_comp,hv,LinearMap.comp_sub,LinearMap.comp_id]
  dsimp [Z,W]
  abel

/-- A graph with unchanged interior coordinate and a unitary ambient
operator gives an actual isometric static exterior map. -/
theorem static_exterior_isometry (V : H →ₗ[ℂ] H) (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H)
    (X : R →ₗ[ℂ] P) (W : R →ₗ[ℂ] R)
    (hii : i.adjoint.comp i = LinearMap.id)
    (hJJ : J.adjoint.comp J = LinearMap.id)
    (hiJ : i.adjoint.comp J = 0)
    (hJi : J.adjoint.comp i = 0)
    (hV : V.adjoint.comp V = LinearMap.id)
    (hgraph : V.comp (J+i.comp X) = i.comp X+J.comp W) :
    W.adjoint.comp W = LinearMap.id := by
  -- Pointwise composition expansions will preserve both graph summands.
  have he : ∀ u v : R, inner ℂ (V ((J+i.comp X) u)) (V ((J+i.comp X) v)) =
      inner ℂ ((J+i.comp X) u) ((J+i.comp X) v) := by
    intro u v
    rw [← V.adjoint_inner_right]
    change inner ℂ ((J+i.comp X) u) ((V.adjoint.comp V) ((J+i.comp X) v)) = _
    rw [hV]
    rfl
  have hi : ∀ p q : P, inner ℂ (i p) (i q) = inner ℂ p q := by
    intro p q
    rw [← i.adjoint_inner_right]
    change inner ℂ p ((i.adjoint.comp i) q) = _
    rw [hii]
    rfl
  have hj : ∀ p q : R, inner ℂ (J p) (J q) = inner ℂ p q := by
    intro p q
    rw [← J.adjoint_inner_right]
    change inner ℂ p ((J.adjoint.comp J) q) = _
    rw [hJJ]
    rfl
  have hz1 : ∀ p q, inner ℂ (i p) (J q) = 0 := by
    intro p q
    rw [← i.adjoint_inner_right]
    change inner ℂ p ((i.adjoint.comp J) q) = 0
    rw [hiJ]
    simp
  have hz2 : ∀ p q, inner ℂ (J p) (i q) = 0 := by
    intro p q
    rw [← J.adjoint_inner_right]
    change inner ℂ p ((J.adjoint.comp i) q) = 0
    rw [hJi]
    simp
  ext u
  apply ext_inner_right ℂ
  intro v
  have hh := he u v
  change inner ℂ ((V.comp (J+i.comp X)) u) ((V.comp (J+i.comp X)) v) = _ at hh
  rw [hgraph] at hh
  change inner ℂ (i (X u)+J (W u)) (i (X v)+J (W v)) =
    inner ℂ (J u+i (X u)) (J v+i (X v)) at hh
  simp only [inner_add_left,inner_add_right,hi,hj,hz1,hz2,add_zero,zero_add] at hh
  change inner ℂ (W.adjoint (W u)) v = inner ℂ u v
  rw [W.adjoint_inner_left]
  exact add_left_cancel (hh.trans (add_comm _ _))

omit [FiniteDimensional ℂ H] [FiniteDimensional ℂ P] [FiniteDimensional ℂ R] in
/-- Radial graph resolvent comparison, using the true left/right inverse
relations only. This is formula (2) in the source. -/
theorem graph_resolvent_identity (V HV : H →ₗ[ℂ] H) (W HW : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (r h : ℂ) (hh : h ≠ 0) (hr : r+h=1)
    (hgraph : V.comp (J+i.comp X) = i.comp X+J.comp W)
    (hHV : HV.comp (LinearMap.id-r • V) = h • LinearMap.id)
    (hHW : (LinearMap.id-r • W).comp HW = h • LinearMap.id) :
    HV.comp J-J.comp HW = (LinearMap.id-HV).comp (i.comp (X.comp HW)) := by
  let Z := J+i.comp X
  have hrel : (LinearMap.id-r • V).comp Z =
      J.comp (LinearMap.id-r • W)+h • i.comp X := by
    rw [LinearMap.sub_comp,LinearMap.id_comp,LinearMap.smul_comp]
    change Z-r • (V.comp (J+i.comp X)) = _
    rw [hgraph,LinearMap.comp_sub,LinearMap.comp_id,LinearMap.comp_smul]
    have h1 : (1-r) • i.comp X = h • i.comp X := by
      congr 1
      linear_combination -hr
    dsimp [Z]
    rw [smul_add,← h1,sub_smul,one_smul]
    abel
  have h1 : HV.comp ((LinearMap.id-r • V).comp Z) = h • Z := by
    rw [← LinearMap.comp_assoc,hHV,LinearMap.smul_comp,LinearMap.id_comp]
  rw [hrel,LinearMap.comp_add,LinearMap.comp_smul] at h1
  have h2 := congrArg (fun L : R →ₗ[ℂ] H => L.comp HW) h1
  simp only [LinearMap.add_comp,LinearMap.smul_comp,← LinearMap.comp_assoc] at h2
  rw [show ((HV.comp J).comp (LinearMap.id-r • W)).comp HW =
      (HV.comp J).comp ((LinearMap.id-r • W).comp HW) by rfl,
    hHW,LinearMap.comp_smul,LinearMap.comp_id] at h2
  have hc : HV.comp J + (HV.comp (i.comp X)).comp HW = Z.comp HW := by
    apply smul_right_injective (R:=ℂ) (M:=R →ₗ[ℂ] H) hh
    simpa [smul_add,LinearMap.comp_assoc] using h2
  dsimp [Z] at hc
  rw [LinearMap.add_comp] at hc
  rw [LinearMap.sub_comp,LinearMap.id_comp]
  -- All terms now share their exact composition order.
  change HV.comp J-J.comp HW = (i.comp X).comp HW-(HV.comp (i.comp X)).comp HW
  calc
    _ = (HV.comp J+(HV.comp (i.comp X)).comp HW)-J.comp HW-(HV.comp (i.comp X)).comp HW := by abel
    _ = _ := by rw [hc]; abel

omit [FiniteDimensional ℂ R] in
/-- The compressed graph relation in source formula (2). -/
theorem compressed_graph_identity (HV : H →ₗ[ℂ] H) (HW : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (hii : i.adjoint.comp i = LinearMap.id) (hiJ : i.adjoint.comp J = 0)
    (hcomp : HV.comp J-J.comp HW = (LinearMap.id-HV).comp (i.comp (X.comp HW))) :
    i.adjoint.comp (HV.comp J) =
      (LinearMap.id-i.adjoint.comp (HV.comp i)).comp (X.comp HW) := by
  ext y
  have hh := congrArg (fun L : R →ₗ[ℂ] H => L y) hcomp
  change HV (J y)-J (HW y) = i (X (HW y))-HV (i (X (HW y))) at hh
  have h1 := congrArg i.adjoint hh
  rw [map_sub,map_sub] at h1
  have hj : i.adjoint (J (HW y)) = 0 := by
    change (i.adjoint.comp J) (HW y) = 0
    rw [hiJ]
    rfl
  have hi : i.adjoint (i (X (HW y))) = X (HW y) := by
    change (i.adjoint.comp i) (X (HW y)) = _
    rw [hii]
    rfl
  rw [hj,sub_zero,hi] at h1
  exact h1


/-- Exact rank ≤2 dim P for the full static exterior resolvent difference.
This uses actual linear-map range dimensions, not a surrogate rank. -/
theorem graph_resolvent_rank (HV : H →ₗ[ℂ] H) (HW : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (hsplit : i.comp i.adjoint + J.comp J.adjoint = LinearMap.id)
    (hcomp : HV.comp J-J.comp HW = (LinearMap.id-HV).comp (i.comp (X.comp HW))) :
    finrank ℂ (HV-(J.comp HW).comp J.adjoint).range ≤ 2*finrank ℂ P := by
  let A := (LinearMap.id-HV).comp i
  let B := HV.comp i
  have hfull : HV-(J.comp HW).comp J.adjoint =
      A.comp ((X.comp HW).comp J.adjoint)+B.comp i.adjoint := by
    calc
      _ = HV.comp (i.comp i.adjoint+J.comp J.adjoint)-(J.comp HW).comp J.adjoint := by rw [hsplit,LinearMap.comp_id]
      _ = ((HV.comp J-J.comp HW).comp J.adjoint)+(HV.comp i).comp i.adjoint := by
        simp only [LinearMap.comp_add,LinearMap.sub_comp,← LinearMap.comp_assoc]
        abel
      _ = _ := by rw [hcomp]; rfl
  rw [hfull]
  have hsub : (A.comp ((X.comp HW).comp J.adjoint)+B.comp i.adjoint).range ≤ A.range ⊔ B.range :=
    (LinearMap.range_add_le _ _).trans (sup_le_sup (LinearMap.range_comp_le_range _ _) (LinearMap.range_comp_le_range _ _))
  have hdim := Submodule.finrank_mono hsub
  have hs := Submodule.finrank_sup_add_finrank_inf_eq A.range B.range
  have hA := A.finrank_range_le
  have hB := B.finrank_range_le
  omega

omit [FiniteDimensional ℂ H] [FiniteDimensional ℂ P] [FiniteDimensional ℂ R] in
/-- The exact static graph identifies stationary eigenspaces, without any
assumption about the native matching or angular simplicity. -/
theorem stationary_graph_forward (V : H →ₗ[ℂ] H) (W : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (hgraph : V.comp (J+i.comp X) = i.comp X+J.comp W)
    (y : R) (hy : W y = y) :
    V ((J+i.comp X) y) = (J+i.comp X) y := by
  have hh := congrArg (fun L : R →ₗ[ℂ] H => L y) hgraph
  change V ((J+i.comp X) y) = i (X y)+J (W y) at hh
  rw [hy] at hh
  change V ((J+i.comp X) y) = J y+i (X y)
  exact hh.trans (add_comm _ _)

omit [FiniteDimensional ℂ H] in
/-- Exact ambient radial accretivity identity without a spectral-angle
assumption: write x=(I-rV)u and use the actual isometry of V. -/
theorem radial_defect_identity (V : H →ₗ[ℂ] H) (r : ℝ)
    (hV : ∀ u, ‖V u‖ = ‖u‖) (u : H) :
    (inner ℂ (u-(r:ℂ) • V u) ((r:ℂ) • (u-V u))).re =
      r*(1+r)/2 * ‖u-V u‖^2 := by
  rw [inner_smul_right,inner_sub_left,inner_sub_right,inner_smul_left,inner_sub_right]
  -- Use conjugate symmetry only in the cross term; all scalar powers are real.
  have hc : inner ℂ (V u) u = (starRingEnd ℂ) (inner ℂ u (V u)) :=
    (inner_conj_symm (V u) u).symm
  rw [hc,inner_self_eq_norm_sq_to_K,inner_self_eq_norm_sq_to_K,hV]
  rw [@norm_sub_sq ℂ]
  change ((r:ℂ) * (((‖u‖:ℂ)^2-inner ℂ u (V u)) -
      (starRingEnd ℂ) (r:ℂ)*((starRingEnd ℂ) (inner ℂ u (V u))-(‖u‖:ℂ)^2))).re =
      r*(1+r)/2*(‖u‖^2-2*(inner ℂ u (V u)).re+‖V u‖^2)
  rw [hV]
  simp only [← Complex.ofReal_pow,Complex.mul_re,Complex.sub_re,Complex.ofReal_re,Complex.ofReal_im,Complex.conj_re,Complex.conj_im]
  ring

omit [FiniteDimensional ℂ H] in
/-- Operator version of the scalar radial lower bound from TRACE1841,
valid for every vector and every radially normalized isometric resolvent. -/
theorem radial_accretive (V B : H →ₗ[ℂ] H) (r : ℝ)
    (hr : 0 ≤ r) (hV : ∀ u, ‖V u‖ = ‖u‖)
    (hB : (LinearMap.id-(r:ℂ) • V).comp B = LinearMap.id) (x : H) :
    r/(2*(1+r))*‖x-V x‖^2 ≤
      (inner ℂ x (x-(↑(1-r):ℂ) • B x)).re := by
  let u := B x
  have he := congrArg (fun L : H →ₗ[ℂ] H => L x) hB
  change u-(r:ℂ) • V u=x at he
  have hh : x-(↑(1-r):ℂ) • u = (r:ℂ) • (u-V u) := by
    calc
      _ = (u-(r:ℂ) • V u)-(↑(1-r):ℂ) • u := by rw [he]
      _ = _ := by
        push_cast
        rw [sub_smul,one_smul,smul_sub]
        abel
  have hnorm : ‖x-V x‖ ≤ (1+r)*‖u-V u‖ := by
    have hc : x-V x = (u-V u)-(r:ℂ) • V (u-V u) := by
      calc
        _ = (u-(r:ℂ) • V u)-V (u-(r:ℂ) • V u) := by rw [he]
        _ = _ := by rw [map_sub,map_smul,map_sub,smul_sub]; abel
    rw [hc]
    have hn := norm_sub_le (u-V u) ((r:ℂ) • V (u-V u))
    rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hr,hV] at hn
    linarith
  have hsq := pow_le_pow_left₀ (norm_nonneg _) hnorm 2
  rw [mul_pow] at hsq
  have hp : 0 < 1+r := by linarith
  have hscale := mul_le_mul_of_nonneg_left hsq (div_nonneg hr (by positivity : 0 ≤ 2*(1+r)))
  have heq : r/(2*(1+r))*((1+r)^2*‖u-V u‖^2) = r*(1+r)/2*‖u-V u‖^2 := by
    field_simp
  rw [heq] at hscale
  rw [hh]
  calc
    _ ≤ r*(1+r)/2*‖u-V u‖^2 := hscale
    _ = _ := by rw [← radial_defect_identity V r hV u,he]

/-- The converse stationary graph correspondence is exact whenever the
centered interior block is a strict contraction. -/
theorem stationary_graph_converse (V : H →ₗ[ℂ] H) (W : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (hii : i.adjoint.comp i = LinearMap.id)
    (hJJ : J.adjoint.comp J = LinearMap.id)
    (hiJ : i.adjoint.comp J = 0)
    (_hJi : J.adjoint.comp i = 0)
    (hsplit : i.comp i.adjoint + J.comp J.adjoint = LinearMap.id)
    (hgraph : V.comp (J+i.comp X) = i.comp X+J.comp W)
    (rho : ℝ) (hrho : rho < 1)
    (hA : ∀ p : P, ‖i.adjoint (V (i p))‖ ≤ rho*‖p‖)
    (v : H) (hv : V v = v) :
    v = (J+i.comp X) (J.adjoint v) ∧ W (J.adjoint v) = J.adjoint v := by
  let p := i.adjoint v
  let y := J.adjoint v
  have he := congrArg (fun L : H →ₗ[ℂ] H => L v) hsplit
  change i p+J y=v at he
  have hg := congrArg (fun L : R →ₗ[ℂ] H => L y) hgraph
  change V (J y+i (X y)) = i (X y)+J (W y) at hg
  have hv' : V (i p+J y) = i p+J y := by rw [he,hv]
  have hsub : V (i (p-X y)) = i (p-X y)+J (y-W y) := by
    have h1 := hv'
    have h2 := hg
    rw [map_add] at h1 h2
    rw [map_sub,map_sub,map_sub]
    calc
      _ = (V (i p)+V (J y))-(V (J y)+V (i (X y))) := by abel
      _ = _ := by rw [h1,h2]; abel
  have ha := congrArg i.adjoint hsub
  rw [map_add] at ha
  have h1 : i.adjoint (i (p-X y)) = p-X y := by
    change (i.adjoint.comp i) (p-X y) = _
    rw [hii]
    rfl
  have h2 : i.adjoint (J (y-W y)) = 0 := by
    change (i.adjoint.comp J) (y-W y) = _
    rw [hiJ]
    rfl
  rw [h1,h2,add_zero] at ha
  have hp : p-X y=0 := by
    have hh := hA (p-X y)
    rw [ha] at hh
    by_contra hn
    have hn' := norm_pos_iff.mpr hn
    nlinarith
  have hp' := sub_eq_zero.mp hp
  have hvg : v = (J+i.comp X) y := by
    change v=J y+i (X y)
    rw [← hp',add_comm]
    exact he.symm
  have hw : W y=y := by
    have hh := congrArg J.adjoint hsub
    rw [hp,map_zero,map_zero,map_zero,zero_add] at hh
    change 0 = (J.adjoint.comp J) (y-W y) at hh
    rw [hJJ] at hh
    exact (sub_eq_zero.mp hh.symm).symm
  exact ⟨hvg,hw⟩

/-- The diagonal compression has a uniform positive real part at every
radial r≥1/2, in terms of the true interior compression norm. -/
theorem compressed_radial_accretive (V B : H →ₗ[ℂ] H) (i : P →ₗ[ℂ] H)
    (r rho : ℝ) (hr : 1/2 ≤ r) (hrho : rho ≤ 1)
    (hV : ∀ u, ‖V u‖ = ‖u‖)
    (hii : i.adjoint.comp i = LinearMap.id)
    (hA : ∀ p : P, ‖i.adjoint (V (i p))‖ ≤ rho*‖p‖)
    (hB : (LinearMap.id-(r:ℂ) • V).comp B = LinearMap.id)
    (p : P) :
    (1-rho)/3*‖p‖^2 ≤
      (inner ℂ p (p-i.adjoint ((↑(1-r):ℂ) • B (i p)))).re := by
  have hiinner : inner ℂ (i p) (i p) = inner ℂ p p := by
    rw [← i.adjoint_inner_right]
    change inner ℂ p ((i.adjoint.comp i) p) = _
    rw [hii]
    rfl
  have hi : ‖i p‖ = ‖p‖ := by
    simp only [inner_self_eq_norm_sq_to_K] at hiinner
    have hh : ‖i p‖^2 = ‖p‖^2 := by exact_mod_cast hiinner
    exact le_antisymm (le_of_sq_le_sq hh.le (norm_nonneg _))
      (le_of_sq_le_sq hh.ge (norm_nonneg _))
  have hre : (inner ℂ (i p) (V (i p))).re ≤ rho*‖p‖^2 := by
    calc
      _ = (inner ℂ p (i.adjoint (V (i p)))).re := by rw [i.adjoint_inner_right]
      _ ≤ ‖inner ℂ p (i.adjoint (V (i p)))‖ := Complex.re_le_norm _
      _ ≤ ‖p‖*‖i.adjoint (V (i p))‖ := norm_inner_le_norm _ _
      _ ≤ _ := by
        have h := mul_le_mul_of_nonneg_left (hA p) (norm_nonneg p)
        nlinarith
  have hl : 2*(1-rho)*‖p‖^2 ≤ ‖i p-V (i p)‖^2 := by
    rw [@norm_sub_sq ℂ,hV,hi]
    change _ ≤ ‖p‖^2-2*(inner ℂ (i p) (V (i p))).re+‖p‖^2
    linarith
  have hr0 : 0 ≤ r := by linarith
  have hscale := radial_accretive V B r hr0 hV hB (i p)
  have he : (inner ℂ p (p-i.adjoint ((↑(1-r):ℂ) • B (i p)))).re =
      (inner ℂ (i p) (i p-(↑(1-r):ℂ) • B (i p))).re := by
    rw [inner_sub_right,inner_sub_right,i.adjoint_inner_right,hiinner]
  rw [he]
  have hfrac : (1:ℝ)/3 ≤ r/(1+r) := by
    apply (le_div_iff₀ (by linarith)).mpr
    linarith
  calc
    _ ≤ (r/(1+r))*((1-rho)*‖p‖^2) := by
      have hh := mul_le_mul_of_nonneg_right hfrac
        (mul_nonneg (sub_nonneg.mpr hrho) (sq_nonneg ‖p‖))
      nlinarith only [hh]
    _ = r/(2*(1+r))*(2*(1-rho)*‖p‖^2) := by
      have hp : (1+r:ℝ) ≠ 0 := by linarith
      field_simp [hp]
    _ ≤ _ := mul_le_mul_of_nonneg_left hl (by positivity)
    _ ≤ _ := hscale

/-- Uniform real-part estimate gives the actual inverse-norm inequality
on the compressed radial defect. -/
theorem compressed_radial_norm_lower (V B : H →ₗ[ℂ] H) (i : P →ₗ[ℂ] H)
    (r rho : ℝ) (hr : 1/2 ≤ r) (hrho : rho < 1)
    (hV : ∀ u, ‖V u‖ = ‖u‖)
    (hii : i.adjoint.comp i = LinearMap.id)
    (hA : ∀ p : P, ‖i.adjoint (V (i p))‖ ≤ rho*‖p‖)
    (hB : (LinearMap.id-(r:ℂ) • V).comp B = LinearMap.id)
    (p : P) :
    (1-rho)/3 * ‖p‖ ≤ ‖p-i.adjoint ((↑(1-r):ℂ) • B (i p))‖ := by
  have hh := compressed_radial_accretive V B i r rho hr hrho.le hV hii hA hB p
  have hl := hh.trans ((Complex.re_le_norm _).trans (norm_inner_le_norm _ _))
  by_cases hp : p = 0
  · simp [hp]
  · have hn := norm_pos_iff.mpr hp
    apply le_of_mul_le_mul_right _ hn
    nlinarith only [hl]

end Graph

section Projection
variable {E F K : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℂ E] [FiniteDimensional ℂ E]
  [NormedAddCommGroup F] [InnerProductSpace ℂ F] [FiniteDimensional ℂ F]
  [NormedAddCommGroup K] [InnerProductSpace ℂ K] [FiniteDimensional ℂ K]

/-- Complementarity of the exterior and deleted coordinate Grams makes
the exterior synthesis injective under a strict deleted-coordinate cap. -/
theorem complementary_gram_injective (S : E →ₗ[ℂ] F) (C : E →ₗ[ℂ] K)
    (hgram : S.adjoint.comp S + C.adjoint.comp C = LinearMap.id)
    (rho : ℝ) (hrho : 0 ≤ rho) (hrho1 : rho < 1)
    (hC : ∀ x, ‖C x‖ ≤ rho*‖x‖) : Function.Injective S := by
  apply LinearMap.ker_eq_bot.mp
  apply LinearMap.ker_eq_bot'.mpr
  intro x hx
  have h := congrArg (fun L : E →ₗ[ℂ] E => inner ℂ (L x) x) hgram
  change inner ℂ (S.adjoint (S x)+C.adjoint (C x)) x = inner ℂ x x at h
  rw [inner_add_left,S.adjoint_inner_left,C.adjoint_inner_left] at h
  have hh : ‖S x‖^2+‖C x‖^2 = ‖x‖^2 := by
    simp only [inner_self_eq_norm_sq_to_K] at h
    exact_mod_cast h
  rw [hx,norm_zero,zero_pow (by decide : 2 ≠ 0),zero_add] at hh
  have hle := pow_le_pow_left₀ (norm_nonneg _) (hC x) 2
  rw [hh,mul_pow] at hle
  by_contra hn
  have hp := pow_pos (norm_pos_iff.mpr hn) 2
  have hr : rho^2<1 := by nlinarith
  nlinarith

/-- Exact projector formula S(S* S)^{-1} S*, constructed using the actual
finite-dimensional inverse of the Gram. Includes range and residual
orthogonality, not just its idempotence. -/
theorem gram_projection (S : E →ₗ[ℂ] F) (hS : Function.Injective S) :
    ∃ B : E →ₗ[ℂ] E,
      B.comp (S.adjoint.comp S)=LinearMap.id ∧
      (S.adjoint.comp S).comp B=LinearMap.id ∧
      let Q := S.comp (B.comp S.adjoint)
      Q.comp Q = Q ∧ Q.range = S.range ∧
        ∀ x : F, S.adjoint (x-Q x)=0 := by
  let G := S.adjoint.comp S
  have hg : Function.Injective G := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro x hx
    have hh := S.adjoint_inner_left x (S x)
    change inner ℂ (G x) x = inner ℂ (S x) (S x) at hh
    rw [hx,inner_zero_left] at hh
    apply hS
    rw [map_zero]
    exact inner_self_eq_zero.mp hh.symm
  let e := LinearEquiv.ofInjectiveEndo G hg
  let B := e.symm.toLinearMap
  have hL : B.comp G=LinearMap.id := by ext x; exact e.symm_apply_apply x
  have hR : G.comp B=LinearMap.id := by ext x; exact e.apply_symm_apply x
  let Q := S.comp (B.comp S.adjoint)
  have hfix : ∀ x : E, Q (S x)=S x := by
    intro x
    change S ((B.comp G) x)=S x
    rw [hL]
    rfl
  refine ⟨B,hL,hR,?_,?_,?_⟩
  · ext x
    exact hfix (B (S.adjoint x))
  · apply le_antisymm
    · exact LinearMap.range_comp_le_range _ _
    · intro x hx
      obtain ⟨y,hy⟩ := LinearMap.mem_range.mp hx
      exact ⟨S y,(hfix y).trans hy⟩
  · intro x
    rw [map_sub]
    change S.adjoint x-(G.comp B) (S.adjoint x)=0
    rw [hR]
    simp

theorem gram_expansion (T : E →ₗ[ℂ] F) (x : E) :
    ‖T x‖^2 = ∑ i : Fin (finrank ℂ E),
        (T.singularValues i.val)^2 *
        ‖inner ℂ (T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i) x‖^2 := by
  let G := T.isSymmetric_adjoint_comp_self
  let b := G.eigenvectorBasis rfl
  have hh : (↑(‖T x‖^2):ℂ) =
      ∑ i : Fin (finrank ℂ E), (↑(T.singularValues i.val ^ 2 *
        ‖inner ℂ (b i) x‖^2):ℂ) := by
    calc
      _ = inner ℂ (T x) (T x) := by
        rw [inner_self_eq_norm_sq_to_K]; norm_cast
      _ = inner ℂ x (T.adjoint (T x)) := (T.adjoint_inner_right x _).symm
      _ = ∑ i, inner ℂ x (b i) * inner ℂ (b i) ((T.adjoint ∘ₗ T) x) :=
        (b.sum_inner_mul_inner x _).symm
      _ = _ := by
        apply Finset.sum_congr rfl
        intro i _
        rw [← b.repr_apply_apply, G.eigenvectorBasis_apply_self_apply]
        rw [b.repr_apply_apply, ← T.sq_singularValues_fin rfl i]
        rw [← inner_conj_symm x, Complex.ofReal_mul, Complex.ofReal_pow]
        rw [show (T.singularValues i.val ^ 2 : ℝ) = T.singularValues i.val ^ 2 by rfl]
        rw [← Complex.normSq_eq_norm_sq, ← Complex.mul_conj]
        push_cast
        ac_rfl
  exact_mod_cast hh
/-- Unnormalized finite nuclear and Hilbert-Schmidt-squared quantities
defined by the actual Mathlib singular values. -/
noncomputable def nuclear (T : E →ₗ[ℂ] F) : ℝ :=
  ∑ j ∈ Finset.range (finrank ℂ E), T.singularValues j
noncomputable def hsSq (T : E →ₗ[ℂ] F) : ℝ :=
  ∑ j ∈ Finset.range (finrank ℂ E), (T.singularValues j)^2

/-- Hilbert-Schmidt basis formula for every actual orthonormal basis. -/
theorem hsSq_basis {ι : Type*} [Fintype ι] (T : E →ₗ[ℂ] F)
    (b : OrthonormalBasis ι ℂ E) :
    hsSq T = ∑ i, ‖T (b i)‖^2 := by
  let c := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  have hh : (∑ i, ‖T (b i)‖^2) = ∑ j : Fin (finrank ℂ E), (T.singularValues j.val)^2 := by
    simp_rw [gram_expansion T (b _)]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro j _
    rw [← Finset.mul_sum]
    change (T.singularValues j.val)^2 * (∑ i, ‖inner ℂ (c j) (b i)‖^2) = _
    rw [b.sum_sq_norm_inner_left,c.norm_eq_one,one_pow,mul_one]
  rw [hh]
  unfold hsSq
  exact (Fin.sum_univ_eq_sum_range (fun j => (T.singularValues j)^2) _).symm

/-- Actual rank-HS Cauchy-Schwarz, with zero padding removed using the
range rank of the finite complex linear operator. -/
theorem nuclear_le_rank_hs (T : E →ₗ[ℂ] F) :
    nuclear T ≤ Real.sqrt ((finrank ℂ T.range:ℝ)*hsSq T) := by
  let k := finrank ℂ T.range
  let d := finrank ℂ E
  have hkd : k ≤ d := T.finrank_range_le
  have hsub : Finset.range k ⊆ Finset.range d := Finset.range_mono hkd
  have hn : (∑ j ∈ Finset.range k,T.singularValues j) = nuclear T := by
    unfold nuclear
    apply Finset.sum_subset hsub
    intro j _ hj
    exact T.singularValues_eq_zero_iff_le_finrank_range.mpr (by simpa using hj)
  have hs : (∑ j ∈ Finset.range k,(T.singularValues j)^2) = hsSq T := by
    unfold hsSq
    apply Finset.sum_subset hsub
    intro j _ hj
    rw [T.singularValues_eq_zero_iff_le_finrank_range.mpr (by simpa using hj)]
    norm_num
  have hh := Finset.sum_mul_sq_le_sq_mul_sq (Finset.range k)
    (fun j => T.singularValues j) (fun _ => (1:ℝ))
  simp only [mul_one,one_pow,Finset.sum_const,Finset.card_range,nsmul_eq_mul] at hh
  rw [hn,hs,mul_comm] at hh
  exact (Real.le_sqrt (Finset.sum_nonneg (fun j _ => T.singularValues_nonneg j))
    (mul_nonneg (Nat.cast_nonneg _) (Finset.sum_nonneg (fun _ _ => sq_nonneg _)))).mpr hh

/-- Actual HS bound for a bounded left factor; the basis formula turns
the pointwise operator estimate into the spectral quantity. -/
theorem hs_left_bound (L : F →ₗ[ℂ] F) (T : E →ₗ[ℂ] F)
    (M : ℝ) (_hM : 0 ≤ M) (hL : ∀ x, ‖L x‖ ≤ M*‖x‖) :
    hsSq (L.comp T) ≤ M^2*hsSq T := by
  let b := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  rw [hsSq_basis _ b,hsSq_basis T b,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have hh := pow_le_pow_left₀ (norm_nonneg _) (hL (T (b i))) 2
  rw [mul_pow] at hh
  exact hh

/-- The actual adjoint preserves unnormalized HS square by Parseval in
both domain and codomain orthonormal bases. -/
theorem hsSq_adjoint (T : E →ₗ[ℂ] F) : hsSq T.adjoint = hsSq T := by
  let b := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let c := T.adjoint.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  rw [hsSq_basis T.adjoint c,hsSq_basis T b]
  simp_rw [← b.sum_sq_norm_inner_right (T.adjoint (_))]
  simp_rw [T.adjoint_inner_right]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  exact c.sum_sq_norm_inner_left (T (b i))

theorem singularValue_basis_norm (T : E →ₗ[ℂ] F)
    (i : Fin (finrank ℂ E)) :
    T.singularValues i.val =
      ‖T (T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl i)‖ := by
  let G := T.isSymmetric_adjoint_comp_self
  let x := G.eigenvectorBasis rfl i
  have hx : ‖x‖ = 1 := (G.eigenvectorBasis rfl).norm_eq_one i
  have hG := G.apply_eigenvectorBasis rfl i
  change (T.adjoint ∘ₗ T) x = (↑(G.eigenvalues rfl i):ℂ) • x at hG
  have hi : ((‖T x‖ : ℝ):ℂ)^2 = ↑(G.eigenvalues rfl i) := by
    calc
      _ = inner ℂ (T x) (T x) := (inner_self_eq_norm_sq_to_K (𝕜 := ℂ) _).symm
      _ = inner ℂ x (T.adjoint (T x)) := (T.adjoint_inner_right x (T x)).symm
      _ = inner ℂ x ((T.adjoint ∘ₗ T) x) := rfl
      _ = inner ℂ x ((↑(G.eigenvalues rfl i):ℂ) • x) := by rw [hG]
      _ = _ := by rw [inner_smul_right, inner_self_eq_norm_sq_to_K, hx]; simp
  have hr : ‖T x‖^2 = G.eigenvalues rfl i := by
    exact_mod_cast hi
  have hsq := T.sq_singularValues_fin rfl i
  change T.singularValues i.val ^ 2 = G.eigenvalues rfl i at hsq
  exact le_antisymm (le_of_sq_le_sq (hsq.trans hr.symm).le (norm_nonneg _))
    (le_of_sq_le_sq (hr.trans hsq.symm).le (T.singularValues_nonneg _))

/-- The actual HS square is the sum of its complementary input-column
HS squares; proved from Gram spectral expansion and Parseval. -/
theorem hs_split (T : E →ₗ[ℂ] F) (i : K →ₗ[ℂ] E)
    {R : Type*} [NormedAddCommGroup R] [InnerProductSpace ℂ R] [FiniteDimensional ℂ R]
    (J : R →ₗ[ℂ] E)
    (hsplit : i.comp i.adjoint + J.comp J.adjoint = LinearMap.id) :
    hsSq (T.comp i)+hsSq (T.comp J)=hsSq T := by
  let b := (T.comp i).isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let c := (T.comp J).isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  let a := T.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  rw [hsSq_basis _ b,hsSq_basis _ c,hsSq_basis T a]
  have hi : (∑ j, ‖(T.comp i) (b j)‖^2) = ∑ k : Fin (finrank ℂ E),
      (T.singularValues k.val)^2*‖i.adjoint (a k)‖^2 := by
    change (∑ j, ‖T (i (b j))‖^2) = _
    simp_rw [gram_expansion T (i (b _))]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro k _
    rw [← Finset.mul_sum]
    change _ * (∑ j, ‖inner ℂ (a k) (i (b j))‖^2) = _
    simp_rw [← i.adjoint_inner_left]
    rw [b.sum_sq_norm_inner_left]
  have hj : (∑ j, ‖(T.comp J) (c j)‖^2) = ∑ k : Fin (finrank ℂ E),
      (T.singularValues k.val)^2*‖J.adjoint (a k)‖^2 := by
    change (∑ j, ‖T (J (c j))‖^2) = _
    simp_rw [gram_expansion T (J (c _))]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro k _
    rw [← Finset.mul_sum]
    change _ * (∑ j, ‖inner ℂ (a k) (J (c j))‖^2) = _
    simp_rw [← J.adjoint_inner_left]
    rw [c.sum_sq_norm_inner_left]
  rw [hi,hj,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro k _
  have hx := congrArg (fun L : E →ₗ[ℂ] E => inner ℂ (L (a k)) (a k)) hsplit
  change inner ℂ (i (i.adjoint (a k))+J (J.adjoint (a k))) (a k) =
    inner ℂ (a k) (a k) at hx
  rw [inner_add_left,← i.adjoint_inner_right,← J.adjoint_inner_right] at hx
  have hh : ‖i.adjoint (a k)‖^2+‖J.adjoint (a k)‖^2=‖a k‖^2 := by
    simp only [inner_self_eq_norm_sq_to_K] at hx
    exact_mod_cast hx
  rw [a.norm_eq_one,one_pow] at hh
  have he := singularValue_basis_norm T k
  -- Last equality follows directly from the actual Gram expansion on its own unit basis.
  have heq : T.singularValues k.val ^ 2 = ‖T (a k)‖^2 := congrArg (fun x : ℝ => x^2) he
  rw [← heq,← mul_add,hh,mul_one]

end Projection

section Transfer
variable {H P R : Type*}
  [NormedAddCommGroup H] [InnerProductSpace ℂ H] [FiniteDimensional ℂ H]
  [NormedAddCommGroup P] [InnerProductSpace ℂ P] [FiniteDimensional ℂ P]
  [NormedAddCommGroup R] [InnerProductSpace ℂ R] [FiniteDimensional ℂ R]

/-- Pointwise graph comparison transfers to an actual unnormalized HS
estimate for the exterior columns, from the compressed inverse lower
bound. No columnwise statistical assumption. -/
theorem exterior_column_hs_bound (HV : H →ₗ[ℂ] H) (HW : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (δ : ℝ) (hδ : 0 < δ)
    (hi : ∀ p : P, ‖i p‖ = ‖p‖)
    (hHV : ∀ x, ‖HV x‖ ≤ ‖x‖)
    (hK : ∀ p, δ*‖p‖ ≤ ‖p-i.adjoint (HV (i p))‖)
    (hcomp : HV.comp J-J.comp HW = (LinearMap.id-HV).comp (i.comp (X.comp HW)))
    (hii : i.adjoint.comp i = LinearMap.id) (hiJ : i.adjoint.comp J = 0) :
    hsSq (HV.comp J-J.comp HW) ≤ (2/δ)^2*hsSq (i.adjoint.comp (HV.comp J)) := by
  let L := HV.comp J-J.comp HW
  let M := i.adjoint.comp (HV.comp J)
  let b := L.isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
  have he := compressed_graph_identity HV HW i J X hii hiJ hcomp
  rw [hsSq_basis _ b,hsSq_basis _ b,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro j _
  let y := b j
  let p := X (HW y)
  have heq : L y = i p-HV (i p) := congrArg (fun A : R →ₗ[ℂ] H => A y) hcomp
  have heq' : M y = p-i.adjoint (HV (i p)) := congrArg (fun A : R →ₗ[ℂ] P => A y) he
  have hlo := hK p
  rw [← heq'] at hlo
  have hu : ‖p‖ ≤ ‖M y‖/δ := by
    apply (le_div_iff₀ hδ).mpr
    simpa [mul_comm] using hlo
  have hh : ‖L y‖ ≤ 2*‖p‖ := by
    rw [heq]
    have hn := norm_sub_le (i p) (HV (i p))
    have hhv := hHV (i p)
    rw [hi] at hn hhv
    linarith
  have hf : ‖L y‖ ≤ (2/δ)*‖M y‖ := by
    have h := hh.trans (mul_le_mul_of_nonneg_left hu (by norm_num))
    simpa [div_eq_mul_inv,mul_assoc,mul_comm,mul_left_comm] using h
  have hh2 := pow_le_pow_left₀ (norm_nonneg _) hf 2
  rw [mul_pow] at hh2
  exact hh2

/-- Full resolvent nuclear difference bound from the actual rank and HS
comparison. The normality consequence is explicit as the equivalent
equality of norms of HV and its adjoint on all vectors. -/
theorem static_resolvent_nuclear_bound (HV : H →ₗ[ℂ] H) (HW : R →ₗ[ℂ] R)
    (i : P →ₗ[ℂ] H) (J : R →ₗ[ℂ] H) (X : R →ₗ[ℂ] P)
    (δ : ℝ) (hδ : 0 < δ)
    (hi : ∀ p : P, ‖i p‖ = ‖p‖)
    (hHV : ∀ x, ‖HV x‖ ≤ ‖x‖)
    (hnormal : ∀ x, ‖HV x‖ = ‖HV.adjoint x‖)
    (hK : ∀ p, δ*‖p‖ ≤ ‖p-i.adjoint (HV (i p))‖)
    (hii : i.adjoint.comp i = LinearMap.id) (hiJ : i.adjoint.comp J = 0)
    (hJi : J.adjoint.comp i = 0) (hJJ : J.adjoint.comp J = LinearMap.id)
    (hsplit : i.comp i.adjoint + J.comp J.adjoint = LinearMap.id)
    (hcomp : HV.comp J-J.comp HW = (LinearMap.id-HV).comp (i.comp (X.comp HW))) :
    nuclear (HV-(J.comp HW).comp J.adjoint) ≤
      Real.sqrt ((2*(finrank ℂ P:ℝ))*(1+(2/δ)^2)*hsSq (i.adjoint.comp HV)) := by
  let L := HV-(J.comp HW).comp J.adjoint
  let M := i.adjoint.comp HV
  have hL1 : L.comp i = HV.comp i := by
    dsimp [L]
    rw [LinearMap.sub_comp,LinearMap.comp_assoc,hJi,LinearMap.comp_zero,sub_zero]
  have hL2 : L.comp J = HV.comp J-J.comp HW := by
    dsimp [L]
    rw [LinearMap.sub_comp,LinearMap.comp_assoc,hJJ,LinearMap.comp_id]
  have hN : hsSq (HV.comp i) = hsSq M := by
    have hh : hsSq (HV.comp i)=hsSq (HV.adjoint.comp i) := by
      let b := (HV.comp i).isSymmetric_adjoint_comp_self.eigenvectorBasis rfl
      rw [hsSq_basis _ b,hsSq_basis _ b]
      apply Finset.sum_congr rfl
      intro j _
      change ‖HV (i (b j))‖^2 = ‖HV.adjoint (i (b j))‖^2
      rw [hnormal]
    rw [hh,← hsSq_adjoint (HV.adjoint.comp i),LinearMap.adjoint_comp,LinearMap.adjoint_adjoint]
  have hS : hsSq L ≤ (1+(2/δ)^2)*hsSq M := by
    have hh := hs_split L i J hsplit
    rw [hL1,hL2,hN] at hh
    have hM := hs_split M i J hsplit
    have hnon : 0 ≤ hsSq (M.comp i) := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
    have hMJ : hsSq (i.adjoint.comp (HV.comp J)) ≤ hsSq M := by
      change hsSq (M.comp J) ≤ hsSq M
      linarith
    have he := exterior_column_hs_bound HV HW i J X δ hδ hi hHV hK hcomp hii hiJ
    have hm := he.trans (mul_le_mul_of_nonneg_left hMJ (sq_nonneg _))
    nlinarith
  have hr := graph_resolvent_rank HV HW i J X hsplit hcomp
  have hn := nuclear_le_rank_hs L
  have hsq0 : 0 ≤ hsSq L := Finset.sum_nonneg (fun _ _ => sq_nonneg _)
  have hr' : (finrank ℂ L.range:ℝ) ≤ 2*(finrank ℂ P:ℝ) := by exact_mod_cast hr
  refine hn.trans (Real.sqrt_le_sqrt ?_)
  have hh := mul_le_mul hr' hS hsq0 (by positivity : 0 ≤ (2*(finrank ℂ P:ℝ)))
  nlinarith

end Transfer

section Incidence
/-- Simplicity and nonzero eigenphases imply a true partial matching:
a fixed source cannot have two targets, and the target cannot be shared. -/
theorem stationary_match_unique {ι : Type*} (lam : ι → ℂ)
    (hinj : Function.Injective lam) (hn : ∀ a, lam a ≠ 0)
    (eta : ℂ) (a b c : ι)
    (hb : lam a*star (lam b)=eta) (hc : lam a*star (lam c)=eta) : b=c := by
  apply hinj
  apply star_injective
  exact mul_left_cancel₀ (hn a) (hb.trans hc.symm)

theorem stationary_match_target_injective {ι κ : Type*}
    (lam : ι → ℂ) (hinj : Function.Injective lam) (hn : ∀ a, lam a ≠ 0)
    (s t : κ → ι) (hs : Function.Injective s) (eta : ℂ)
    (hm : ∀ a, lam (s a)*star (lam (t a))=eta) :
    Function.Injective t := by
  intro a b hab
  apply hs
  apply hinj
  have hh := (hm a).trans (hm b).symm
  rw [hab] at hh
  exact mul_right_cancel₀ (by simpa using hn (t b)) hh

/-- Exact row cap from a partial injective matching and a nonnegative
doubly stochastic overlap matrix. This is the finite sum underlying the
one-body stationary operator cap in TRACE1842. -/
theorem incidence_row_cap {ι κ : Type*} [Fintype ι] [Fintype κ]
    (H : ι → ι → ℝ) (s t : κ → ι) (ht : Function.Injective t)
    (epsilon : ℝ) (he : 0 ≤ epsilon)
    (hH : ∀ i j, 0 ≤ H i j) (hmax : ∀ i j, H i j ≤ epsilon)
    (hrows : ∀ i, ∑ j,H i j = 1) (i : ι) :
    (∑ a,H i (s a)*H i (t a)) ≤ epsilon := by
  classical
  have hsum : (∑ a,H i (t a)) ≤ 1 := by
    rw [← hrows i]
    calc
      _ = ∑ j ∈ Finset.univ.image t,H i j := by
        rw [Finset.sum_image (fun a _ b _ hab => ht hab)]
      _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun j _ _ => hH i j)
  calc
    _ ≤ ∑ a,epsilon*H i (t a) := Finset.sum_le_sum (fun a _ =>
      mul_le_mul_of_nonneg_right (hmax i (s a)) (hH i (t a)))
    _ ≤ _ := by rw [← Finset.mul_sum]; exact (mul_le_mul_of_nonneg_left hsum he).trans_eq (mul_one _)

/-- The column version controls each matched pair's coefficient mass. -/
theorem incidence_column_cap {ι : Type*} [Fintype ι] (H : ι → ι → ℝ)
    (epsilon : ℝ) (hH : ∀ i j, 0 ≤ H i j) (hmax : ∀ i j, H i j ≤ epsilon)
    (hcols : ∀ j, ∑ i,H i j = 1) (a b : ι) :
    (∑ i,H i a*H i b) ≤ epsilon := by
  calc
    _ ≤ ∑ i,epsilon*H i b := Finset.sum_le_sum (fun i _ =>
      mul_le_mul_of_nonneg_right (hmax i a) (hH i b))
    _ = _ := by rw [← Finset.mul_sum,hcols,mul_one]

end Incidence

end Bgs.StaticExterior

#print axioms Bgs.StaticExterior.radial_invertible
#print axioms Bgs.StaticExterior.normalized_resolvent_contracts
#print axioms Bgs.StaticExterior.static_graph
#print axioms Bgs.StaticExterior.static_exterior_isometry
#print axioms Bgs.StaticExterior.graph_resolvent_identity
#print axioms Bgs.StaticExterior.compressed_graph_identity
#print axioms Bgs.StaticExterior.graph_resolvent_rank
#print axioms Bgs.StaticExterior.stationary_graph_forward
#print axioms Bgs.StaticExterior.radial_defect_identity
#print axioms Bgs.StaticExterior.radial_accretive
#print axioms Bgs.StaticExterior.stationary_graph_converse
#print axioms Bgs.StaticExterior.compressed_radial_accretive
#print axioms Bgs.StaticExterior.compressed_radial_norm_lower
#print axioms Bgs.StaticExterior.complementary_gram_injective
#print axioms Bgs.StaticExterior.gram_projection
#print axioms Bgs.StaticExterior.gram_expansion
#print axioms Bgs.StaticExterior.hsSq_basis
#print axioms Bgs.StaticExterior.nuclear_le_rank_hs
#print axioms Bgs.StaticExterior.hs_left_bound
#print axioms Bgs.StaticExterior.hsSq_adjoint
#print axioms Bgs.StaticExterior.singularValue_basis_norm
#print axioms Bgs.StaticExterior.hs_split
#print axioms Bgs.StaticExterior.exterior_column_hs_bound
#print axioms Bgs.StaticExterior.static_resolvent_nuclear_bound
#print axioms Bgs.StaticExterior.stationary_match_unique
#print axioms Bgs.StaticExterior.stationary_match_target_injective
#print axioms Bgs.StaticExterior.incidence_row_cap
#print axioms Bgs.StaticExterior.incidence_column_cap
