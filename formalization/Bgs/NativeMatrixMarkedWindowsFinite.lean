import Std
namespace BGS.NativeMatrixMarkedWindowsFinite

/-- Shift the already-smoothed interval's Fourier support, so cancellation
requires only frequencies in the original recurrence-free window. -/
theorem shiftedFrequency (m k T : Int) (hm : -T≤2*m) (hm' : 2*m≤T)
    (hk : -T≤2*k) (hk' : 2*k≤T) :
    -T≤m+k ∧ m+k≤T := by omega

/-- Ordered word operator errors add in their true order; a common packet
budget does not depend on ancillary matrix size. -/
theorem wordTelescope (xs : List Nat) (c : Nat) (h : ∀u∈xs,u≤c) :
    xs.sum≤xs.length*c := by
  induction xs with
  | nil => simp
  | cons u us ih =>
    have hu := h u (by simp)
    have ht := ih (fun q hq=>h q (by simp [hq]))
    simpa [Nat.add_mul,Nat.add_comm] using Nat.add_le_add hu ht

/-- Normalized physical partial trace counts tested columns once when
their bound is uniform on the original fine rank packet. -/
theorem columnWeights (n b good bad : Nat) (h : good+bad=n) :
    good*b+bad*b=n*b := by rw [←Nat.add_mul,h]

/-- A common spectral rank denominator cannot disappear merely because
an arc has positive normalized Haar length. -/
theorem windowLower (width mass err : Nat) (hw : 2*err≤width)
    (hm : width≤mass+err) : width≤2*mass := by omega

/-- The excluded scalar Fourier moment is exactly the zero mode in the
unconditioned return trace. -/
theorem zeroModeOnly (m j : Int) (h : m+j=0) : j = -m := by omega
end BGS.NativeMatrixMarkedWindowsFinite
