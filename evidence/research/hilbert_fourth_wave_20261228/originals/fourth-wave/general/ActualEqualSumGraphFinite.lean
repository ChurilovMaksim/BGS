import Std

/-! Arithmetic and algebraic kernels of exact affine equal-sum W6 graph
cancellation. Fourier integral, pressure, physical caps, matrix polynomial
Bezout, and full asymptotics are not formalized by these finite lemmas. -/
namespace Bgs.ActualEqualSumGraphFinite

/-- Monic Euclidean step at a scalar point; the mathematical proof takes
the corresponding polynomial identity over Z and evaluates at L. -/
theorem euclid_step (x : Int) (a b : Nat) :
    (x^(a+b)-1)-x^a*(x^b-1)=x^a-1 := by
  rw [Int.pow_add]
  grind

/-- Replace all factors on an invariant root kernel: if corresponding
commuting-polynomial replacements agree on that kernel, so do their products.
Here replacement equality and kernel preservation are explicit hypotheses;
no structure of a toral endomorphism is assumed by this finite kernel. -/
def composeLeft {α : Type} : List ((α→α)×(α→α)) → α → α
  | [], x => x
  | (f::rest), x => f.1 (composeLeft rest x)
def composeRight {α : Type} : List ((α→α)×(α→α)) → α → α
  | [], x => x
  | (f::rest), x => f.2 (composeRight rest x)

theorem product_replace_on_kernel {α : Type} (P : α→Prop)
    (fg : List ((α→α)×(α→α)))
    (h : ∀ p∈fg, ∀ z, P z → P (p.1 z) ∧ P (p.2 z) ∧ p.1 z=p.2 z)
    (x : α) (hx : P x) :
    P (composeLeft fg x) ∧ P (composeRight fg x) ∧ composeLeft fg x=composeRight fg x := by
  induction fg with
  | nil => simp [composeLeft,composeRight,hx]
  | cons p rest ih =>
    have ht : ∀ q∈rest, ∀ z, P z → P (q.1 z) ∧ P (q.2 z) ∧ q.1 z=q.2 z := by
      intro q hq z hz
      exact h q (by simp [hq]) z hz
    obtain ⟨hl,hr,he⟩ := ih ht
    obtain ⟨ha,hb,hc⟩ := h p (by simp) (composeLeft rest x) hl
    change P (p.1 (composeLeft rest x)) ∧ P (p.2 (composeRight rest x)) ∧
        p.1 (composeLeft rest x)=p.2 (composeRight rest x)
    rw [← he]
    exact ⟨ha,hb,hc⟩

/-- The omitted additive character coordinate is forced by the complete
zero-sum relation. Integral additive shadow of the finite dual bijection. -/
theorem omitted_character (a : Int) (rest : List Int) (h : a+rest.sum=0) :
    a = -rest.sum := by omega

/-- Two L2 factors at every nonomitted shore leave exactly two sup factors
for any number of pair shores. -/
theorem two_left (r : Nat) (hr : 1≤r) : 2*r - 2*(r-1)=2 := by omega

/-- Every locked connected component has at least two slots, so their
number cannot exceed half the total slots. -/
theorem locked_components (ls : List Nat) (h : ∀ x∈ls, 2≤x) :
    2*ls.length≤ls.sum := by
  induction ls with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ x∈xs, 2≤x := by
      intro x hx
      exact h x (by simp [hx])
    have hh := ih ht
    simp only [List.length_cons,List.sum_cons]
    omega

/-- Raw O(N^r) clock count times O(N²) per graph, divided by N^{2r},
leaves the power N^{-(r−2)}. Written without division. -/
theorem normalization (N r : Nat) (hr : 2≤r) :
    N^(r+2) * N^(r-2) = N^(2*r) := by
  rw [← Nat.pow_add]
  congr 1
  omega

/-- Conditional normalized dephasing exponent after clearing halves. -/
theorem positive_margin (r : Nat) (P H kappa : Int)
    (hP : H-kappa ≤ 2*P) (hR : (2*(r:Int)-1)*kappa < H)
    (hr : 1≤r) : 0 < (2*(r:Int)-1)*P - ((r:Int)-1)*H := by
  have hh : 0≤2*(r:Int)-1 := by omega
  have t := Int.mul_le_mul_of_nonneg_left hP hh
  grind

end Bgs.ActualEqualSumGraphFinite
#print axioms Bgs.ActualEqualSumGraphFinite.euclid_step
#print axioms Bgs.ActualEqualSumGraphFinite.product_replace_on_kernel
#print axioms Bgs.ActualEqualSumGraphFinite.omitted_character
#print axioms Bgs.ActualEqualSumGraphFinite.two_left
#print axioms Bgs.ActualEqualSumGraphFinite.locked_components
#print axioms Bgs.ActualEqualSumGraphFinite.normalization
#print axioms Bgs.ActualEqualSumGraphFinite.positive_margin

