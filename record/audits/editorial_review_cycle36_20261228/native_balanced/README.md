# Cycle36 complete actual finite balanced first-return refinement

Exact baseline a0aaeef504b186244062de381b6e85271d707827
tree 39a6d4b309ea4beed531f378debdb9f1a517d855, read-only verified.
Depends on recovered cycle35 package (seal
d2c74d3d724785361a33ec578e6fe1f20d853fa40786e7cb0bf943190542c18a).
The two portable cycle35 input scripts are copied so no lost cloud
path is needed. No repository files were written.

New proof: exact cancellation of the primitive centered Weyl
linear trace term on every 5-divisible date, quadratic hybrid
remainder for arbitrary displacement, independent rational/Arb
whole-circle quadrature, and complete true n32 signed/radial
refinement using improved same-center and cross-center mass bounds.
See source_patch_suggestion.md for all assumptions, exact units,
derivations and integration.

Run python balanced_taylor.py and -O, python n32_balanced.py and -O;
for Arb use python-flint 0.8.0, arb_redecision.py --bits 256 and -O
--bits 384, n32_arb_redecision.py likewise. The independent Arb
J quadrature has a 13-unit difference at scale 1e-12 between
precisions due cell enclosure rounding, but both certify the same
(indeed better) output guard endpoints than rational quadrature.
All other primary normal/-O outputs agree. Run verify_controls.py
after these outputs. The original source JS replay has been rerun.
The actual finite matrices at N=41^n are not diagonalized; the
mathematical proof controls the full actual inverse and clock
via the original exact conjugations and signed gap law.

No claim for n>=33, primitive physical matrix inverse, selected
angular mark, complete signed canonical residual or BGS limit.
