import Std
/- Bounded verification of exact cyclotomic specializations of the locked/unlocked
paired-comb calculation. These declarations do not formalize analytical cubature,
the W6 determinant realization, or the native BGS target. -/
namespace BGS.PressureBalancedScar

def chi (e : Nat) : Nat := 5^(4*(e%24)) % 97
def plus (j a : Nat) := (List.range 3).map (fun t => (3*a+j+8*t)%24)
def minus (j a : Nat) := (List.range 3).map (fun t => (24-((3*a+j)%24)+8*t)%24)
def pair (j a : Nat) := plus j a ++ minus j a
def powTrace (m : Nat) (l : List Nat) := (l.map (fun x => chi (m*x))).sum % 97
def det (l : List Nat) := chi l.sum
def locked (m : Nat) :=
  (List.range 8).map (fun a => (powTrace m (pair 0 a) + powTrace m (pair 1 a))%97)
def unlocked (m : Nat) :=
  (List.range 8).flatMap (fun a => (List.range 8).map
    (fun b => (powTrace m (pair 0 a) + powTrace m (pair 1 b))%97))
def mean (l : List Nat) := (l.sum * (if l.length=8 then 85 else 47)) % 97
def energy (l : List Nat) := mean (l.map (fun x => ((x+7)*(x+19))%97))

-- 8×85=64×47=1 in F97. The nonconstant product test carries an arbitrary
-- (7,19) background to check that signed interference drops only after averaging.
set_option maxHeartbeats 6000000
set_option maxRecDepth 100000

theorem normalization : (8*85)%97=1 ∧ (64*47)%97=1 := by decide
theorem faithful_root : chi 24=1 ∧ chi 12≠1 ∧ chi 8≠1 := by decide
theorem paired_det : ((List.range 8).all fun a => ((List.range 2).all
    fun j => det (pair j a)==1)) = true := by decide
theorem unpaired_det_not_constant : det (plus 0 0) ≠ det (plus 0 1) := by decide
theorem hidden_prefix : ((List.range 8).all fun a => ((List.range 2).all
    fun j => powTrace 1 (pair j a)==0 && powTrace 2 (pair j a)==0)) = true := by decide
theorem proper_moment_means :
    mean (locked 3)=0 ∧ mean (unlocked 3)=0 := by decide
theorem locked_nontrivial_seam :
    energy (locked 3)=33 ∧ energy (unlocked 3)=72 ∧ (33+97-72)%97=58 := by decide
theorem second_nontrivial_seam :
    energy (locked 9)=14 ∧ energy (unlocked 9)=72 ∧ (14+97-72)%97=39 := by decide
theorem zero_off_support :
    energy (locked 2)=36 ∧ energy (unlocked 2)=36 := by decide
theorem offset_cancellation_retained :
    energy (locked 6)=72 ∧ energy (unlocked 6)=72 := by decide
theorem second_harmonic_alias :
    mean (locked 12)=0 ∧ mean (unlocked 12)=0 ∧
    energy (locked 12)=36 ∧ energy (unlocked 12)=11 := by decide
theorem dc_alias_means_not_zero :
    mean (locked 24)=12 ∧ mean (unlocked 24)=12 ∧
    energy (locked 24)=7 ∧ energy (unlocked 24)=7 := by decide

#print axioms normalization
#print axioms faithful_root
#print axioms paired_det
#print axioms unpaired_det_not_constant
#print axioms hidden_prefix
#print axioms proper_moment_means
#print axioms locked_nontrivial_seam
#print axioms second_nontrivial_seam
#print axioms zero_off_support
#print axioms offset_cancellation_retained
#print axioms second_harmonic_alias
#print axioms dc_alias_means_not_zero

end BGS.PressureBalancedScar
