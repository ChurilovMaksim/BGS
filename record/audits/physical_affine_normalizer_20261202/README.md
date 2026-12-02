# Integration review: physical affine normalizer sector

2 December 2026. Reviewed against main at
`03f187508cd1af32d336ad976860377dcb5a21a4`.

The [maintained proof](../../../mathematics/fixed-map/physical_affine_normalizer_partner_suppression_20261202.md)
excludes all seven nonidentity normalizer classes uniformly over periodic
translations, at the literal fixed nonzero coupling. Its exact bare comparison
counts primitive ordered orbit pairs only once. The classical affinity and
all-period Gaussian modulus arguments are separate from that finite arithmetic.
The exact replay can be run with
`python3 -B computations/verification/replay_physical_affine_normalizer_partner_20261202.py`;
it needs only the Python standard library. The replay covers the Fourier-slab
arithmetic and bare phases and multiplicities, not the physical asymptotic
tail. No standalone GitHub Actions step or Lean theorem is added here.

This sector result is not the sign or asymptotic value of the remaining
physical sum. BGS-TRACE-005 and BGS-BGS-001 remain open.

The maintained proof includes the separated-time concentration argument
needed for affine partners and points directly to the published stationary
kernel and Gibbs-coding proofs. This closes the supporting source links
without relying on a separate staged torsion manuscript.
