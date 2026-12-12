# Natural occupation twists and adaptive Hall-count masks

Run
`python computations/verification/replay_native_occupation_interaction_adaptive.py`
and `python computations/verification/replay_native_natural_support_hall.py`
from the repository root with assertions enabled.

The finite checks verify exact mixed histogram identities and the
adaptive transcript encoding for exact row and subset-count queries.
They do not estimate the physical analytic mixing, phases, or rare
probabilities. The signed transfer and selective query projection
were verified independently in their analytic scopes.
