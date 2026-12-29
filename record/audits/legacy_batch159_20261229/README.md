# Portable TRACE1985–1986 review
- Run python independent.py and python -O independent.py; finite outputs agree.
- Run the two original registered verifiers from exact repository root, normal pass and optimized rejection.
- From lean/ compile both *Finite.lean modules under Lean 4.33.1 then LEAN_PATH="$PWD" lean ImportCheck.lean for named axioms.
- Optional subcritical_spectator_clarification.patch (source and reached TeX, git apply --check passed): the κ=0 arbitrary spectator proof explicitly combines 1981 and 1982 with sharp Fourier bound. No registry state change. Historical sources untouched; root recomputes final snapshot hashes.
- sha256sum -c SHA256SUMS verifies package.
