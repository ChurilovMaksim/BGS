import Lean

/-! Exact finite proof kernels for BGS-TRACE-2027. These formalize a
Bezout-image witness, Fourier and coset arithmetic on a full Z/4 tester,
independent-product factorization and uniqueness of zero-stratum pivots.
Native trace amplitudes, analytic splines and limits are not formalized. -/
namespace Bgs.StructuralPacketSignedFactorialFinite

/-- An explicit Bezout witness makes every multiple of d attainable in a
linear combination of carrier covectors (apply coordinatewise and reduce). -/
theorem bezoutImage4 (a b c d A B C D g x : Int)
    (h : a*A+b*B+c*C+d*D=g) :
    a*(A*x)+b*(B*x)+c*(C*x)+d*(D*x)=g*x := by
  rw [← h]
  grind

/-- Sum over all four non-normalized (complex) Fourier intensities of
four real amplitudes. Both imaginary Fourier terms have equal squared norm. -/
theorem parsevalFour (a b c d : Rat) :
    (a+b+c+d)^2+2*((a-c)^2+(b-d)^2)+(a-b+c-d)^2 =
       4*(a^2+b^2+c^2+d^2) := by grind

/-- A nonprimitive probe samples only characters 0 and 2, yielding
coset sums, not the uniform full-dual intensity. -/
theorem evenCosetIdentity (a b c d : Rat) :
    (a+b+c+d)^2+(a-b+c-d)^2 = 2*((a+c)^2+(b+d)^2) := by grind

/-- The factor 2 loss is the exact sum of squared within-coset differences.
Over a two-coordinate product the analogous loss is bounded by d^2. -/
theorem evenCosetSlack (a b c d : Rat) :
    2*(a^2+b^2+c^2+d^2)-((a+c)^2+(b+d)^2)=(a-c)^2+(b-d)^2 := by grind

/-- This witness refutes pretending a fourth power of a repeated draw
equals the product of independent square moment bounds. -/
theorem sharedProbeObstruction :
    (4:Nat)^4 / 4 > ((4:Nat)^2 / 4)^2 := by decide

theorem sumScale (a : Rat) (l : List Rat) :
    (l.map (fun x => a*x)).sum = a*l.sum := by
  induction l with
  | nil => simp
  | cons b t ih => simp only [List.map_cons, List.sum_cons, ih]; grind

def productRead (xs ys : List Rat) : Rat :=
  (xs.map (fun x => (ys.map (fun y => x*y)).sum)).sum

/-- Independent finite-shore averaging factors exactly (before normalization). -/
theorem independentRead (xs ys : List Rat) : productRead xs ys = xs.sum*ys.sum := by
  induction xs with
  | nil => simp [productRead]
  | cons x t ih =>
    simp only [productRead, List.map_cons, List.sum_cons] at *
    rw [sumScale, ih]
    grind

/-- After fixing the other coordinates, the pivot in every designated
zero block is unique. The global pivot outside these is then unique too. -/
theorem zeroPivotsUnique {ι : Type} (fixed p q : ι → Int)
    (b v w : Int) (hp : ∀ i, p i + fixed i = 0)
    (hq : ∀ i, q i + fixed i = 0) (hv : v+b=0) (hw : w+b=0) :
    p=q ∧ v=w := by
  constructor
  · funext i
    have := hp i
    have := hq i
    omega
  · omega

/-- All-zero strata are returned unchanged in every packet, so replication
over q bins must be divided by q to recover the original scalar. -/
theorem weightedReplicate (n : Nat) (x : Rat) :
    (List.replicate n x).sum = (n:Rat)*x := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [List.replicate_succ, List.sum_cons, ih]
    have h : ((n+1:Nat):Rat) = (n:Rat)+1 := by exact Rat.natCast_add n 1
    rw [h]
    grind

end Bgs.StructuralPacketSignedFactorialFinite
