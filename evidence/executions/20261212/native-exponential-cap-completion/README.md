# Growing cap/completion exact and high-precision interfaces

Run `python computations/verification/replay_native_exponential_cap.py`
without optimized Python, with the pinned Python dependencies, and compare
its output to `model.txt`. It checks 87,380 Gaussian-integer Boolean
patterns, 8 exact cancellation products, 24 rooted packing counts, the
finite flat cap and scalar size bounds, plus 414 model complete turns at
65 digits around 27 ceiling seams. The synthetic density used in the
vertical model is not the physical unstable density. No numerical
quadrature certificate or full trace limit is asserted.
