# Finite moving stable-wall controls (12 December 2026)

From the repository root run `python computations/verification/replay_native_triangle_movable_wall.py`
without optimized Python. The recorded `model.txt` includes 7,488 exact
rational density-action identities, 1,872 exact interval packings, 192
endpoint seams, 936 moving walls and 22 floor crossings. The 120 nonlinear
vertical Jacobian checks and carrier integral values are ordinary numerical
model checks, not interval certificates or physical orbit simulations.
The physical stable-wall asymptotic is supplied by the separate proof.
