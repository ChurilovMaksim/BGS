# Fixed-model bottleneck-threshold checks

Run `python computations/verification/replay_native_assignment_bottleneck_threshold.py` from the repository root with assertions enabled. It checks the fixed Hessian multiplier, Fourier coefficient bounds, and the explicit outward arithmetic for the interval between 31 and 32 times the literal coupling. The separate analytic proof uses genuine periodic sampling and an independently audited positive relay, not numerical fit.
