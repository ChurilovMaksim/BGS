import Std
namespace BGS.EscapePressureFinite

/-- An unnormalised finite positive mass. Nodes in a list may repeat. -/
def av {σ : Type} : List (σ × Nat) → (σ → Nat) → Nat
 | [], _ => 0
 | (j,w)::xs, f => w * f j + av xs f

theorem av_const {σ} (m : List (σ × Nat)) (b : Nat) :
 av m (fun _ => b) = av m (fun _ => 1) * b := by
 induction m with
 | nil => simp [av]
 | cons x xs ih => rcases x with ⟨j,w⟩; simp [av,ih,Nat.add_mul]

theorem av_mono {σ} (m : List (σ × Nat)) (f g : σ → Nat) (h : ∀ i, f i ≤ g i) :
 av m f ≤ av m g := by
 induction m with
 | nil => simp [av]
 | cons x xs ih => rcases x with ⟨j,w⟩; exact Nat.add_le_add (Nat.mul_le_mul_left _ (h j)) ih

theorem av_scale {σ} (m : List (σ × Nat)) (f : σ → Nat) (c : Nat) :
 av m (fun i => f i*c) = av m f*c := by
 induction m with
 | nil => simp [av]
 | cons x xs ih => rcases x with ⟨j,w⟩; simp only [av,ih,Nat.add_mul,Nat.mul_assoc]

/-- Row/column orientation is unspecified. With one shared root it is enough
to bound one of the two incidence probabilities, not multiply their means. -/
theorem dependent_joint_bound {σ} (m : List (σ × Nat)) (f g : σ → Nat) (δ : Nat)
 (hg : ∀ i, g i ≤ δ) : av m (fun i => f i*g i) ≤ av m f*δ := by
 rw [← av_scale]
 exact av_mono m _ _ (fun i => Nat.mul_le_mul_left (f i) (hg i))

theorem second_marginal_bound {σ} (m : List (σ × Nat)) (g : σ → Nat) (δ : Nat)
 (hg : ∀ i,g i≤δ) : av m (fun i => g i*g i) ≤ av m g*δ := dependent_joint_bound m g g δ hg

def marker (b : Bool) (z : Nat) : Nat := if b then z else 1

/-- Raw positive transfer word. The end test may select the starting vertex to
close a cycle; it is not resampled on closure. -/
def pg {σ} (m : List (σ × Nat)) (cut : σ → σ → Bool) (z : Nat) :
 Nat → σ → (σ → Nat) → Nat
 | 0, i, f => f i
 | k+1, i, f => av m (fun j => marker (cut i j) z * pg m cut z k j f)

def survive {σ} (m : List (σ × Nat)) (cut : σ → σ → Bool) :
 Nat → σ → (σ → Nat) → Nat
 | 0, i, f => f i
 | k+1, i, f => av m (fun j => if cut i j then 0 else survive m cut k j f)

theorem exact_zero_hit {σ} (m : List (σ × Nat)) (cut : σ → σ → Bool) (k : Nat)
 (i : σ) (f : σ → Nat) : pg m cut 0 k i f = survive m cut k i f := by
 induction k generalizing i with
 | zero => rfl
 | succ k ih =>
   simp only [pg,survive]
   congr 1
   funext j
   cases cut i j <;> simp [marker,ih]

theorem pg_at_one {σ} (m : List (σ × Nat)) (cut : σ → σ → Bool) (k : Nat) (i : σ) :
 pg m cut 1 k i (fun _ => 1) = av m (fun _ => 1)^k := by
 induction k generalizing i with
 | zero => simp [pg]
 | succ k ih =>
   simp only [pg,marker,ite_self,Nat.one_mul,ih]
   rw [av_const,Nat.pow_succ,Nat.mul_comm]

/-- Asymmetric half-open booleans are not silently reflected. -/
theorem different_orientation : survive [(false,1),(true,1)] (fun x y => !x && y) 1 false (fun _ => 1)
 ≠ survive [(false,1),(true,1)] (fun x y => !x && y) 1 true (fun _ => 1) := by decide

/-- Two links with both endpoints repeated cannot use the simple-graph estimate. -/
theorem reversed_same_pair (x y : Nat) :
 (if x=y then 1 else 0) * (if y=x then 1 else 0) = (if x=y then 1 else 0 : Nat) := by
 by_cases h : x=y <;> simp_all [eq_comm]

def prefixWeight (c d : Nat) : Nat → Nat → Nat
 | 0, r => (c+d)^(2*r)
 | t+1, r => c*(c*prefixWeight c d t r) + d*(d*prefixWeight c d t r)

/-- Two temperatures on the matched segment and on the complementary segment,
also when there is no complementary length. This is a finite Bernoulli control. -/
theorem exact_two_temperature (c d t r : Nat) :
 prefixWeight c d t r = (c*c+d*d)^t * (c+d)^(2*r) := by
 induction t with
 | zero => simp [prefixWeight]
 | succ t ih => simp only [prefixWeight,ih,Nat.pow_succ]; grind

theorem no_complementary_tail (c d t : Nat) : prefixWeight c d t 0 = (c*c+d*d)^t := by
 simp [exact_two_temperature]

theorem row_weight_is_not_joint_product : av [(false,1),(true,2)] (fun i => if i then 4 else 0) * 3
 ≠ av [(false,1),(true,2)] (fun i => if i then 2 else 0)^2 := by decide

theorem raw_schur_gauge (Z r q : Nat) : (Z*r)*(Z*q)=Z^2*(r*q) := by grind

#print axioms av_const
#print axioms av_mono
#print axioms av_scale
#print axioms dependent_joint_bound
#print axioms second_marginal_bound
#print axioms exact_zero_hit
#print axioms pg_at_one
#print axioms different_orientation
#print axioms reversed_same_pair
#print axioms exact_two_temperature
#print axioms no_complementary_tail
#print axioms row_weight_is_not_joint_product
#print axioms raw_schur_gauge
end BGS.EscapePressureFinite
