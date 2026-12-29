import Lean

/-! Exact finite arithmetic of the rare positive gas; no claim to formalize
the native transfer spectral gap, full hyperbolic activation law, or limit. -/
namespace Bgs.NativeW6CriticalPoissonFinite

/-- Cleared-denominator seam margin: a true lift in [0,P) close to some
integer-period translate of an interior ground lift must be near that ground
lift itself. Uniformity uses a *strict* margin, not a closed seam convention. -/
theorem uniqueInteriorLift (P x a d k : Int) (hp : 0<P) (hx : 0≤x)
    (hX : x<P) (ha : d≤a) (hA : a+d≤P)
    (h1 : a+k*P-d<x) (h2 : x<a+k*P+d) : k=0 := by
  by_cases pos : 1≤k
  · have H := Int.mul_le_mul_of_nonneg_right pos (by omega : 0≤P)
    simp only [Int.one_mul] at H
    omega
  · by_cases neg : k≤ -1
    · have H := Int.mul_le_mul_of_nonneg_right neg (by omega : 0≤P)
      simp only [Int.neg_mul, Int.one_mul] at H
      omega
    · omega

/-- Two genuinely nonzero separated cells are impossible below the chosen
energy ceiling if each costs at least Δ−ε. -/
theorem excludeTwoCells (x y cost delta eps : Rat)
    (hx : delta-eps≤x) (hy : delta-eps≤y) (both : x+y≤cost)
    (low : 2*cost<3*delta) (small : 4*eps≤delta) : False := by grind

def activity : List Rat → Rat
 | [] => 0
 | x::xs => x+activity xs
def partition : List Rat → Rat
 | [] => 1
 | x::xs => (1+x)*partition xs
def higher : List Rat → Rat
 | [] => 0
 | x::xs => higher xs + x*(activity xs + higher xs)

/-- Actual foreground versus higher distinct dates, for nonidentical marked
activities as well as a scalar fugacity. -/
theorem firstActivityIdentity (w : List Rat) :
    partition w = 1+activity w+higher w := by
  induction w with
  | nil => simp only [partition,activity,higher]; grind
  | cons a xs ih =>
    simp only [partition,activity,higher,ih]
    grind

theorem newDateChoices (w : List Rat) (u v : Rat) :
    partition ((u+v)::w) = partition w + u*partition w + v*partition w := by
  simp only [partition]
  grind

/-- One step of the Gibbs conditional bound acts on small increments of one.
The coefficient 1 is exact: multiplying it by an upper distortion per block
would not be a proof of a uniform exponential moment. -/
theorem conditionalExcessStep (p a b v w M d : Rat) (hp : 0≤p) (hP : p≤1)
    (ha : 0≤a) (hb : 0≤b) (hM : 0≤M)
    (hv : v≤M) (hw : w≤M)
    (hh : p*a+(1-p)*b≤d) :
    (p*(1+a))*v+((1-p)*(1+b))*w≤(1+d)*M := by
  have H := Rat.mul_le_mul_of_nonneg_left hv
    (Rat.mul_nonneg hp (by grind : (0:Rat)≤1+a))
  have J := Rat.mul_le_mul_of_nonneg_left hw
    (Rat.mul_nonneg (by grind : (0:Rat)≤1-p) (by grind : (0:Rat)≤1+b))
  have K := Rat.mul_le_mul_of_nonneg_right hh hM
  grind

inductive Tree : Nat → Type where
 | leaf : Tree 0
 | branch {n : Nat} (p a b : Rat) (l r : Tree n) : Tree (n+1)

def value : {n : Nat} → Tree n → Rat
 | _,.leaf => 1
 | _,.branch p a b l r => p*(1+a)*value l + (1-p)*(1+b)*value r

def valid (d : Rat) : {n : Nat} → Tree n → Prop
 | _,.leaf => True
 | _,.branch p a b l r =>
   0≤p ∧ p≤1 ∧ 0≤a ∧ 0≤b ∧ p*a+(1-p)*b≤d ∧ valid d l ∧ valid d r

def bound (d : Rat) : Nat → Rat
 | 0 => 1
 | n+1 => (1+d)*bound d n

theorem boundNonneg (d : Rat) (hd : 0≤d) (n : Nat) : 0≤bound d n := by
  induction n with
  | zero => change (0:Rat) ≤ 1; decide
  | succ n ih =>
    simp only [bound]
    exact Rat.mul_nonneg (by grind) ih

/-- Uniform conditional mgf bound on a genuinely dependent complete binary
prefix tree; branches and probabilities can differ at every actual prefix. -/
theorem fullPrefixGibbsBound {n : Nat} (t : Tree n) (d : Rat) (hd : 0≤d)
    (h : valid d t) : value t ≤ bound d n := by
  induction t with
  | leaf => change (1:Rat) ≤ 1; decide
  | @branch n p a b l r il ir =>
    obtain ⟨hp,hP,ha,hb,hh,hl,hr⟩ := h
    exact conditionalExcessStep p a b (value l) (value r) (bound d n) d hp hP
      ha hb (boundNonneg d hd n) (il hl) (ir hr) hh

/-- A positive two-type Poisson product factor has no mixed same-date term. -/
theorem forbiddenDoubleMark (u v : Rat) :
    (1+u)*(1+v)-(1+u+v)=u*v := by grind

#print axioms uniqueInteriorLift
#print axioms excludeTwoCells
#print axioms firstActivityIdentity
#print axioms newDateChoices
#print axioms conditionalExcessStep
#print axioms boundNonneg
#print axioms fullPrefixGibbsBound
#print axioms forbiddenDoubleMark

end Bgs.NativeW6CriticalPoissonFinite
