import Std

/-! Exact finite cores of the Hardy-delay and marked extremum arguments. No
Fredholm or continuum conclusion is asserted by this file. No sorry or axioms. -/
namespace BGS.Draft.SecularDelay

def geom (q z : Int) : Nat → Int
  | 0 => 0
  | n + 1 => q^n + z * geom q z n

theorem finite_geometric (q z : Int) (n : Nat) :
    (q - z) * geom q z n = q^n - z^n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    simp only [geom, Int.pow_succ]
    grind

theorem delay_factorization (q z : Int) :
    q * (1-z)^2 - z * (1-q)^2 = (q-z)*(1-q*z) := by
  grind

theorem cheby_endpoint_factor (q c : Int) :
    1 - (1+q^2-2*q*c) = q*(2*c-q) := by
  grind

theorem same_single_lens_curvature (a b : Int) :
    (a+b)^2*(b-a)^2 = (b-a)^2*(b+a)^2 := by grind

theorem discrete_green_exponent (N k : Nat) :
    N+k-2*(min N k) = (if N ≤ k then k-N else N-k) := by
  by_cases h : N ≤ k
  · simp [Nat.min_eq_left h, h]; omega
  · have h' : k ≤ N := by omega
    simp [Nat.min_eq_right h', h]; omega

/-- An ordered set of occupied *integer* frequencies cannot compress any gap. -/
theorem spread (f : Nat → Nat) (h : ∀ i, f i + 1 ≤ f (i+1)) (s t : Nat) :
    f s + t ≤ f (s+t) := by
  induction t with
  | zero => simp
  | succ t ih =>
    have step := h (s+t)
    simp only [← Nat.add_assoc] 
    omega

def natGap (s t : Nat) : Nat := if s ≤ t then t-s else s-t

theorem gaps_expand (f : Nat → Nat) (h : ∀ i, f i+1 ≤ f (i+1)) (s t : Nat) :
    natGap s t ≤ natGap (f s) (f t) := by
  by_cases H : s ≤ t
  · have H' := spread f h s (t-s)
    have E : s+(t-s)=t := by omega
    rw [E] at H'
    have G : f s ≤ f t := by omega
    simp [natGap,H,G]; omega
  · have H' := spread f h t (s-t)
    have E : t+(s-t)=s := by omega
    rw [E] at H'
    have G : ¬ f s ≤ f t := by omega
    simp [natGap,H,G]; omega

def edgeProduct (w f : Nat → Nat) : List (Nat × Nat) → Nat
  | [] => 1
  | (s,t)::p => w (natGap (f s) (f t)) * edgeProduct w f p

/-- Unimodal pair weights in every prescribed closed cycle, with any multiplicities. 
The lemma in fact works for all finite edge lists; cyclicity is not necessary. -/
theorem product_edge_compression (w f : Nat → Nat)
    (hw : ∀ s t, s ≤ t → w t ≤ w s) (hf : ∀ i, f i+1 ≤ f (i+1))
    (p : List (Nat × Nat)) :
    edgeProduct w f p ≤ edgeProduct w (fun x => x) p := by
  induction p with
  | nil => simp [edgeProduct]
  | cons st p ih =>
    rcases st with ⟨s,t⟩
    exact Nat.mul_le_mul (hw _ _ (gaps_expand f hf s t)) ih

end BGS.Draft.SecularDelay

