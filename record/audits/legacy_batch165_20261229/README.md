# Portable TRACE1999–2000 independent review
- Run python independent.py and python -O independent.py and compare outputs. The rational a*=44 is a calibration algebra surrogate only.
- Run the two original registered Python verifiers from exact repository root; normal pass, optimized intentionally rejected.
- Compile each lean/*Finite.lean with Lean 4.33.1 and run LEAN_PATH="$PWD" lean ImportCheck.lean to inspect named axioms.
- sha256sum -c SHA256SUMS validates all retained files.
No repo edit; root recomputes final integrated source hashes.
