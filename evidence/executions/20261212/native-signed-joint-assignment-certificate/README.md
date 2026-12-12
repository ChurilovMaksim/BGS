# Joint soft chronology comparison exact replays

Run the following from the repository root with assertions enabled:

- `python computations/verification/replay_native_signed_joint_assignment_certificate.py`
- `python computations/verification/replay_native_orbit_assignment_lossy_communication.py`

The first exhaustively checks 59,049 ordered label lists, 69,535 arbitrary extensions, and the finite count identities. The second checks 99,852 compressed cases and independent deletion and long-gap controls. These are exact deterministic synthetic tests, not data from a physical trajectory. Independent proof audits check the Gibbs and relay transfer, the empty partial assignment convention, and the exact signed norm estimate separately.
