import Std

/-! Narrow algebraic kernels for the actual power-weighted W6 phase
and complex winding decoder. The analytic Wiener graph, Fourier transform,
complex Hilbert norm and Jackson smoothing are not formalized here. -/
namespace Bgs.PowerWeightedPhaseDecoderFinite

/-- Elementary scalar margin after clearing decimal denominators.
H > 17/10, omega = 21/100000, |q|≤1000 ⇒ H/2−omega*(|q|+|q−1|)>.4.
The rigorous H logarithm and Wiener coefficients are proof inputs. -/
theorem exponent_margin (Hbig qnorm qminus : Int)
    (hH : 170000≤Hbig) (hq : 0≤qnorm ∧ qnorm≤1000)
    (hd : 0≤qminus ∧ qminus≤1001) :
    80000 < Hbig - 42*(qnorm+qminus) := by omega

/-- Positive weight deletion analogous exponent with 2ω|q|. -/
theorem primitive_margin (Hbig qnorm : Int)
    (hH : 170000≤Hbig) (hq : qnorm≤1000) :
    80000 < Hbig - 84*qnorm := by omega

/-- Square expansion: lost diagonal weight at most half the off-diagonal
Hellinger charge implies controlled squared complex decoder error
after clearing halves. -/
theorem complex_decoder_budget (d e out : Nat)
    (hd : 2*d≤e) (hout : out≤d+e) :
    2*out≤3*e := by omega

/-- Weighted phase difference is bounded by the amplitude difference and
its reverse triangular modulus defect. The scalar triangle-inequality
kernel is recorded without assuming any complex norm API. -/
theorem phase_difference (weighted diff defect : Nat)
    (h : weighted≤diff+defect) (hdefect : defect≤diff) :
    weighted≤2*diff := by omega

/-- A telescoped h-fold power difference costs at most h times the
one-factor difference, given the appropriate scalar one-step bound. -/
theorem harmonic_telescope (e : Nat) (d : Nat→Nat)
    (h0 : d 0=0) (hstep : ∀ n, d (n+1)≤d n+e) :
    ∀ n, d n ≤ n*e := by
  intro n
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    have h := hstep n
    rw [Nat.succ_mul]
    omega

/-- Two decoded mask errors, measured in nonnegative integer units,
combine the controlled intensity transport and harmonic transfer costs. -/
theorem mask_phase_budget (a b e f : Nat)
    (ha : a≤e) (hb : b≤f) :
    a+b≤e+f := Nat.add_le_add ha hb

/-- Number of cells in a product arrangement with at most B atoms per
coordinate. Integer kernel behind the once-counted rectangle bound. -/
theorem cells_bound (ls : List Nat) (B : Nat)
    (h : ∀ n∈ls, n≤B) : ls.prod≤B^ls.length := by
  induction ls with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht : ∀ n∈xs, n≤B := by
      intro n hn
      exact h n (by simp [hn])
    have hh := ih ht
    simp only [List.prod_cons,List.length_cons,Nat.pow_succ]
    calc
      a*xs.prod≤B*B^xs.length := Nat.mul_le_mul ha hh
      _ = B^xs.length*B := Nat.mul_comm _ _

end Bgs.PowerWeightedPhaseDecoderFinite
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.exponent_margin
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.primitive_margin
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.complex_decoder_budget
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.phase_difference
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.harmonic_telescope
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.mask_phase_budget
#print axioms Bgs.PowerWeightedPhaseDecoderFinite.cells_bound
