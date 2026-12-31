import Lean

/-! Finite algebra of the radial correction, centred multiplier, and exact
    Gaussian inversion on every polynomial jet. For a polynomial written in
    derivative coordinates, take one parity at a time from its top index L:
    a[k] = k! (L-2k)! [x^(L-2k)] p. The triangular jet of exp(u ∂²)p
    is B_u(a)[n] = Σ_{k≤n} binom(n,k)u^(n-k)a[k]. The division-free recurrence
    below proves its full semigroup and inverse, not just finite examples.
    Also formalized: the sign-lobe degree budget for simple zeros. The contour
    asymptotics, stationary weak topology, and native BGS law are not formalized. -/
namespace Bgs.NativeMeanSecularHeatClockFinite

theorem radialCorrection (n j : Rat) :
  -j*(n+1-j) + j = -j*(n-j) := by grind

theorem centerCorrection (n j : Rat) :
  -4*j*(n-j) = (2*j-n)^2 - n^2 := by grind

theorem reflectedMultiplier (n j : Rat) : j*(n-j) = (n-j)*(n-(n-j)) := by grind

theorem bandwidth (n j : Rat) (hj : 0 ≤ j) (hn : j ≤ n) :
 (2*j-n)^2 ≤ n^2 := by
 have h : 0 ≤ j*(n-j) := by
   have h' : 0 ≤ n-j := by grind
   exact Lean.Grind.OrderedRing.mul_nonneg hj h'
 grind

def B (a : Rat) : Nat → (Nat → Rat) → Rat
 | 0, f => f 0
 | n+1, f => a*(B a n f) + B a n (fun k => f (k+1))

theorem jetLinear (s c : Rat) (n : Nat) (f g : Nat → Rat) :
 B s n (fun k => c*f k+g k) = c*B s n f+B s n g := by
 induction n generalizing f g with
 | zero => rfl
 | succ n ih =>
   simp only [B]
   rw [ih f g, ih (fun k => f (k+1)) (fun k => g (k+1))]
   grind

theorem jetCompose (s t : Rat) (n : Nat) (f : Nat → Rat) :
 B s n (fun k => B t k f) = B (s+t) n f := by
 induction n generalizing f with
 | zero => rfl
 | succ n ih =>
   simp only [B]
   rw [jetLinear s t n (fun k => B t k f) (fun k => B t k (fun j => f (j+1))),
       ih f, ih (fun k => f (k+1))]
   grind

theorem jetAtZero (n : Nat) (f : Nat → Rat) : B 0 n f = f n := by
 induction n generalizing f with
 | zero => rfl
 | succ n ih => simp only [B, Rat.zero_mul, Rat.zero_add]; exact ih (fun k => f (k+1))

theorem jetInverse (s : Rat) (n : Nat) (f : Nat → Rat) :
 B (-s) n (fun k => B s k f) = f n := by
 rw [jetCompose, Rat.neg_add_cancel, jetAtZero]

/-- At least one zero per sign lobe exhausts the full degree budget. -/
theorem lobeMultiplicity (xs : List Nat) (h : ∀ a ∈ xs, 1 ≤ a) :
 xs.length ≤ xs.sum ∧ (xs.sum ≤ xs.length → ∀ a ∈ xs, a = 1) := by
 induction xs with
 | nil => simp
 | cons x xs ih =>
   have hx : 1 ≤ x := h x (by simp)
   have ht : ∀ a ∈ xs, 1 ≤ a := by intro a ha; exact h a (by simp [ha])
   obtain ⟨hl,he⟩ := ih ht
   simp only [List.length_cons, List.sum_cons]
   constructor
   · omega
   · intro hb a ha
     simp only [List.mem_cons] at ha
     rcases ha with rfl | ha
     · omega
     · exact he (by omega) a ha

/-- Consecutive phase offsets of magnitude e give spacing error at most 2e. -/
theorem consecutivePhaseError (a b e : Rat) (ha : -e ≤ a) (ha' : a ≤ e)
 (hb : -e ≤ b) (hb' : b ≤ e) : 1-2*e ≤ 1+b-a ∧ 1+b-a ≤ 1+2*e := by grind

end Bgs.NativeMeanSecularHeatClockFinite
