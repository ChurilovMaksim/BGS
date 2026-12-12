# Conditional distinguished-row finite controls

From the repository root, with the pinned Python dependencies, run
`python computations/verification/replay_native_distinguished_row.py`
without optimized Python. The high-precision moving-anchor model at 70 digits
checks 896 samples and 112 complete turns, while exact finite mutations
check conditional law and recursive independence. This is a finite model
check, not physical finite-N trace data or certified numerical quadrature.
Compare the recorded output to `model.txt` using the pinned environment.
