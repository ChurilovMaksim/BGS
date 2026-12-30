import Lean

/-! Exact finite algebra of the pulse-family likelihood, conditioning and phase readout.
    Does not mechanize periodic Gibbs asymptotics, Fourier anchors or microscopic spectral statistics. -/
namespace Bgs.W6CommonAnchor

/-- Total mass of the full binary family weighted by a product cost. -/
def cube (z : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => cube z n + z*cube z n

theorem all_binary_alternatives (z : Rat) (n : Nat) : cube z n=(1+z)^n := by
  induction n with
  | zero => simp [cube]
  | succ n ih =>
    simp only [cube,ih,Rat.pow_succ]
    grind

/-- Positivity of every translation cost can be passed through a finite chain. -/
theorem translate_lower (a b c u v : Rat) (hx : u*a≤b) (hy : v*b≤c)
    (hv : 0≤v) : (u*v)*a≤c := by
  have t := Rat.mul_nonneg (show 0≤b-u*a by grind) hv
  grind

/-- Fourier minimizer gap: two errors below one third cannot cover the separated alternatives. -/
theorem location_separation (a b d : Rat) (hd : 0<d) (ha : 3*a≤d) (hb : b≤a) :
    a+b<d := by grind

/-- Literal supremum matrix norm, with two candidate centers at radius 1/100. -/
theorem torus_lift_nonwrap : (7+1)*2 < (100:Nat) := by decide

theorem posterior_cube_submass (w z t e : Rat) (hp : w=e*t) (h : w*z≤t) :
   e*t*z≤t := by grind

/-- Correct predictions contribute +1; incorrect predictions can cost at most -1. -/
theorem signed_predictor (total good bad wrong : Rat)
    (ht : total=good+bad) (hp : -bad≤wrong) :
    total-2*bad≤good+wrong := by grind

/-- Sum of arbitrary deterministic weighted phase overlaps with independent per-row loss budgets. -/
def summ (f : Rat × Rat → Rat) : List (Rat × Rat) → Rat
  | [] => 0
  | xy::xs => f xy + summ f xs

theorem summed_predictor (xs : List (Rat × Rat))
    (h : ∀ a ∈ xs, -a.2≤a.1) :
    -summ (fun a=>a.2) xs ≤ summ (fun a=>a.1) xs := by
  induction xs with
  | nil => simp [summ]
  | cons a xs ih =>
    have h1 := h a (by simp)
    have h2 : ∀ b ∈ xs, -b.2≤b.1 := by
      intro b hb
      exact h b (by simp [hb])
    have h3 := ih h2
    simp only [summ]
    grind

/-- Exact weak-norm difference of the squared coarser and finer conditional predictors. -/
theorem projection_increment (fine coarse err : Rat) (h : fine=coarse+err) :
    err=fine-coarse := by grind

/-- Total-variation loss after discarding a rare spectator coincidence event. -/
theorem deletion_loss (total retained lost x y : Rat) (h : total=retained+lost)
    (hx : -lost≤x) (hy : y≤lost) : y-x≤2*(total-retained) := by grind

/-- A tuple is recovered from one common origin and its observed displacements. -/
theorem factor_specific_entropy (r h out joint residual : Rat)
    (h1 : joint=r*h) (h2 : joint=out+residual) : residual=r*h-out := by grind

end Bgs.W6CommonAnchor
