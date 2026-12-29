# Recovered cycle35 finite literal native comparison

The original cycle35 directory and seal were lost when cloud reset.
Reconstructed and rerun from the mathematical and program context on
exact recovered public baseline a0aaeef504b186244062de381b6e85271d707827
(tree 39a6d4b309ea4beed531f378debdb9f1a517d855). This is not a byte
recovery of the original seal. The new source manifest binds exact
current source bytes, plus registry snapshot.

Pure rational normal/-O and Arb 256/384 normal/-O reproduce all final
guard endpoints and all exact disjoint layer sums identically.
The mathematical derivations and TeX integration suggestion are in
source_patch_suggestion.md. The directed tests concern actual finite
comparison inequalities, not direct giant matrix diagonalizations.
No new full limit or Lean result follows.

Run:
  python verify_sources.py --repo /path/to/BGS
  python rational_crosscheck.py
  python -O rational_crosscheck.py
  python directed_angular.py --bits 256
  python -O directed_angular.py --bits 384

Arb needs python-flint 0.8.0. On this reattached cloud it is installed
in /tmp/bgs-flint-recovered.
