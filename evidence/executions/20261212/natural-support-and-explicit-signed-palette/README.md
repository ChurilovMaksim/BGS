# Natural support tests and explicit incidence-only signed palettes

Run the following with assertions enabled:

- `python computations/verification/replay_native_natural_support_hall.py`
- `python computations/verification/replay_native_dense_phase_maximal_runs_inverse.py`
- `python computations/verification/replay_native_dense_phase_double_wall_fresnel.py`

These check small labelled Hall instances, exact bare maximal-run
patterns including reversed schedules, and a directed rational bound
for the negative double-wall Fresnel factor. None is a simulation of
the true fixed-coupling asymptotic. Independent analytic reviews
separately checked the reserve, relative signed transfer, phase sign
and deterministic packing.
