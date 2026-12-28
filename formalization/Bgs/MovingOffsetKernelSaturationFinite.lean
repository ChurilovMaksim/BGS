import Lean
/-! Exact logical kernels for moving offset exception decomposition and full
force-fibre saturation. No analytic large-N theorem is formalized here. -/
namespace Bgs.MovingOffsetKernelSaturation

/-- Kernel-saturated force image is exactly the original force image after
taking the whole inverse image. The hypotheses allow composite moduli. -/
theorem fibreSaturation {V W : Type} (L : V → W) (add sub : V → V → V)
    (zero : W) (orig : V → Prop) (lift : ∀ x y, L x = L y →
        L (sub x y) = zero ∧ add y (sub x y) = x)
    (project : ∀ x k, L k = zero → L (add x k) = L x) (v : V) :
    (∃ x, orig x ∧ L v = L x) ↔
    (∃ x k, orig x ∧ L k = zero ∧ add x k = v) := by
  constructor
  · rintro ⟨x,hx,he⟩
    obtain ⟨hk,ha⟩ := lift v x he
    exact ⟨x,sub v x,hx,hk,ha⟩
  · rintro ⟨x,k,hx,hk,rfl⟩
    exact ⟨x,hx,project x k hk⟩

/-- In a translated tube the error is the same when translating the
template and the underlying word by the same kernel element. -/
theorem translateError (x w k : Int) : (x+k)-(w+k)=x-w := by omega

/-- The excluded scalar is never a lift of a nonzero force. -/
theorem nonzeroTargetExcludesZero {V W : Type} (L : V → W)
    (z : V) (w r : W) (hz : L z = w) (hr : r ≠ w)
    (v : V) (hv : L v = r) : v ≠ z := by
  rintro rfl
  exact hr (hv.symm.trans hz)

/-- Markedly genuine center, cancelled-to-zero exception, or prescribed
background: disjoint and exhaustive. -/
theorem exceptionThreeCases (w d : Nat) :
    d=w ∨ (d≠w ∧ d=0) ∨ (d≠w ∧ d≠0) := by omega

/-- The illustrated single-site force triple stays strictly positive,
distinguishes all insertions and has a finite physical ceiling. -/
theorem positiveTriples (w e : Int) (hw : 1≤w) (he : 1≤e) (hr : 4*e≤w) :
    0<4*w-e ∧ 4*w-e<4*w ∧ 4*w<4*w+6*e ∧ 4*w+6*e≤6*w := by omega

end Bgs.MovingOffsetKernelSaturation
