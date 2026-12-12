# Joint reconstruction and the finite two-angle phase menu

Run `python computations/verification/replay_native_dense_phase_two_angle_sumsets.py`
from the repository root with assertions enabled. It tests the exact
finite cyclic phase-menu arithmetic, including arbitrary shared baseline
phases, the Cartesian witness injection, and complete coverage by
repeated sums. This is not a numerical experiment on the nonlinear map
or the rare-event pressure exponents.

Independent reviews separately verified the symbolic crop closure and
centralizer correction, the conditioned rare-trial moments in the
unrestricted bootstrap, and the genuine-sector collation of local
phase modules with the labelled perfect-matching constraint.
