# Portable TRACE1971–1972 independent review
- Run python independent.py and python -O independent.py; outputs must agree.
- From immutable repository root run the two registered Python verifiers in source-scope-hashes.json; normal pass, optimized intentionally raises.
- From lean/ compile each *Finite.lean with Lean 4.33.1, then run LEAN_PATH="$PWD" lean ImportCheck.lean to check named axioms.
- sha256sum -c SHA256SUMS verifies all retained files.
This package does not edit the repository. Registry and snapshot candidates for root only; recompute on exact integrated tree.
