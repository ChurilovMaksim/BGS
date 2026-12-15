import Lean

/-!
Exact integer phase identities in the signed relative-deck cutoff.
The Fourier L1 estimate, weighted analytic bounds, and Heisenberg
asymptotics are not formalized.
-/
namespace Bgs.NativePinnedRelativeDeckGuard

def aliasExp (N aq ap wq wp : Int) : Int :=
  aq*wp + ap*wq + N*wq*wp

def omega2 (cq cp wq wp : Int) : Int := cp*wq-cq*wp

/-- The extra ordinary alias and raw sine rebase differ by an even
integer. The statement is exact before taking phases. -/
theorem rebase (N aq ap cq cp wq wp tq tp : Int) :
    aliasExp N (aq+cq-N*tq) (ap+cp-N*tp) (wq+tq) (wp+tp) =
      aliasExp N (aq+cq-N*tq) (ap+cp-N*tp) tq tp +
      aliasExp N aq ap wq wp + omega2 cq cp wq wp + 2*cq*wp := by
  unfold aliasExp omega2
  grind

/-- Moving a bare step to the finite fiber transposes the character. -/
theorem transposeDrift (tq tp wq wp : Int) :
    tq*(3*wq+2*wp)+tp*(4*wq+3*wp) =
        (3*tq+4*tp)*wq+(2*tq+3*tp)*wp := by
  grind

/-- The relative mask is an ordinary Fourier character product.
The first shore uses the transposed reflection; the second is conjugated. -/
theorem relativeCharacter (e tq tp xq xp yq yp : Int) :
    tq*(yq-e*xq)+tp*(yp+e*xp) =
      (tq*yq+tp*yp)-(e*tq*xq-e*tp*xp) := by
  grind

/-- An even relative-deck offset does not contribute an alternating
ordinary alias phase between the two reflected shores. -/
theorem evenOffset (aq ap wq wp dq dp : Int) :
    aliasExp 1 aq ap wq wp +
      aliasExp 1 aq ap (wq+2*dq) (wp+2*dp) =
    2*(aliasExp 1 aq ap wq wp +
      (aq+wq)*dp+(ap+wp)*dq+2*dq*dp) := by
  unfold aliasExp
  grind

end Bgs.NativePinnedRelativeDeckGuard
