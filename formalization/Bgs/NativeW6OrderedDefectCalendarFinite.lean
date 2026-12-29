import Lean

/-! Exact finite kernels for the signed W6 ordered-calendar theorem: all
ordered resolutions of genuine noncommuting two-by-two integer operators;
the exponential moment of the full binary law for an arbitrary finite list;
the positive fourth convexity remainder and genuine double-cover fibres.
Not a formalization of physical FUP, Gibbs input, or Fredholm asymptotics. -/
namespace Bgs.NativeW6OrderedDefectCalendarFinite

abbrev Vec := Int × Int
structure Op where
  a : Int
  b : Int
  c : Int
  d : Int

def plusV (x y : Vec) : Vec := (x.1+y.1,x.2+y.2)
def act (m : Op) (x : Vec) : Vec := (m.a*x.1+m.b*x.2,m.c*x.1+m.d*x.2)
def minusM (u r : Op) : Op := ⟨u.a-r.a,u.b-r.b,u.c-r.c,u.d-r.d⟩

theorem actAdd (u : Op) (x y : Vec) :
    act u (plusV x y) = plusV (act u x) (act u y) := by
  apply Prod.ext <;> simp [act,plusV] <;> grind

theorem complementaryAct (u r : Op) (x : Vec) :
    plusV (act r x) (act (minusM u r) x) = act u x := by
  apply Prod.ext <;> simp [act,plusV,minusM] <;> grind

def chronological : List (Op × Op) → Vec → Vec
  | [], x => x
  | g::gs, x => chronological gs (act g.1 x)

def resolved : List (Op × Op) → Vec → Vec
  | [], x => x
  | g::gs, x => plusV (resolved gs (act g.2 x)) (resolved gs (act (minusM g.1 g.2) x))

theorem chronologicalAdd (xs : List (Op × Op)) (x y : Vec) :
    chronological xs (plusV x y) = plusV (chronological xs x) (chronological xs y) := by
  induction xs generalizing x y with
  | nil => rfl
  | cons g gs ih => simp only [chronological,actAdd,ih]

/-- Every one of the 2^k ordered patterns participates; no matrices commute
and every branch acts on the state produced by its own prefix. -/
theorem fullNoncommutingResolution (xs : List (Op × Op)) (x : Vec) :
    resolved xs x = chronological xs x := by
  induction xs generalizing x with
  | nil => rfl
  | cons g gs ih => simp only [resolved,chronological,ih,← chronologicalAdd,complementaryAct]

abbrev Atom := Rat × Rat
def rescale (p w : Rat) (s : Atom) : Atom := (p*s.1,w*s.2)
def law : List Atom → List Atom
  | [] => [(1,1)]
  | (p,w)::bs => ((law bs).map (rescale (1-p) 1)) ++ ((law bs).map (rescale p w))
def moment : List Atom → Rat
  | [] => 0
  | (p,w)::bs => p*w+moment bs
def mgf : List Atom → Rat
  | [] => 1
  | (p,w)::bs => (1+(w-1)*p)*mgf bs

theorem momentAppend (as bs : List Atom) : moment (as++bs) = moment as+moment bs := by
  induction as with
  | nil => simp [moment] <;> grind
  | cons g gs ih => rcases g with ⟨a,b⟩; simp [moment,ih]; grind

theorem momentMap (p w : Rat) (bs : List Atom) :
    moment (bs.map (rescale p w)) = p*w*moment bs := by
  induction bs with
  | nil => simp [moment]
  | cons g gs ih => rcases g with ⟨a,b⟩; simp [rescale,moment,ih]; grind

/-- All ordered Bernoulli block paths, not only the number of defects, with
arbitrary per-block rational tariff w. -/
theorem exactOrderedMoment (bs : List Atom) : moment (law bs) = mgf bs := by
  induction bs with
  | nil => simp [law,moment,mgf] <;> grind
  | cons g gs ih =>
    rcases g with ⟨p,w⟩
    simp only [law,mgf,momentAppend,momentMap,ih]
    grind

theorem exactPatternCount (bs : List Atom) : (law bs).length = 2^bs.length := by
  induction bs with
  | nil => rfl
  | cons g gs ih => rcases g with ⟨p,w⟩; simp only [law,List.length_append,List.length_map,ih,List.length_cons,Nat.pow_succ]; omega

/-- Positive cleared-denominator fourth Jensen remainder for low probability
p/(p+q), weight (1+u), with no division by a possible zero denominator. -/
theorem bernoulliFourthRemainder (p q u : Nat) :
    (p+q)^3*(q+p*(1+u)^4) = (p+q+p*u)^4
      + 6*u^2*p*q*(p+q)^2
      + 4*u^3*p*q*(p+q)*(p+q+p)
      + u^4*p*q*((p+q)^2+(p+q)*p+p^2) := by grind

theorem bernoulliFourthCover (p q u : Nat) :
    (p+q+p*u)^4 ≤ (p+q)^3*(q+p*(1+u)^4) := by
  rw [bernoulliFourthRemainder]; omega

/-- Any residue of a two-lap physical word has only its two actual ordered
lifts; projected copies must not be sampled independently. -/
theorem doubleCoverFibres {e i z : Nat} (hi : i < 2*e) (hz : i%e=z) :
    i=z ∨ i=z+e := by
  by_cases h : i<e
  · rw [Nat.mod_eq_of_lt h] at hz
    exact Or.inl hz
  · have hn : e ≤ i := by omega
    have hh : i-e<e := by omega
    rw [Nat.mod_eq_sub_mod hn,Nat.mod_eq_of_lt hh] at hz
    right; omega

/-- A linear depth-two interval sweep always has one empty active colour
when a new third interval opens. -/
theorem greedyTwoColours (left end₁ end₂ : Nat) (h : ¬(left ≤ end₁ ∧ left ≤ end₂)) :
    end₁ < left ∨ end₂ < left := by omega

theorem goodDurationCharge (p l r s₁ s₂ k₁ k₂ : Nat)
    (h₁ : s₁+k₁≤l) (h₂ : s₂+k₂≤r) (p₁ : l≤p) (p₂ : r≤p) :
    p-min (l-s₁-k₁) (r-s₂-k₂) ≤ p-min l r+(s₁+s₂)+max k₁ k₂ := by omega

#print axioms actAdd
#print axioms complementaryAct
#print axioms chronologicalAdd
#print axioms fullNoncommutingResolution
#print axioms momentAppend
#print axioms momentMap
#print axioms exactOrderedMoment
#print axioms exactPatternCount
#print axioms bernoulliFourthRemainder
#print axioms bernoulliFourthCover
#print axioms doubleCoverFibres
#print axioms greedyTwoColours
#print axioms goodDurationCharge
end Bgs.NativeW6OrderedDefectCalendarFinite
