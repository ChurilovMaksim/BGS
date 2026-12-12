# Finite checks for connected relinking and winding circulation

Run `python computations/verification/replay_native_general_relinking_winding.py`
without optimized Python. Compare stdout to `exact.json`. Integer tests
cover 867 relinking orders, 2,601 schedules and 10,404 lifted fixtures,
including 35 cases of nonzero circulation without a change of parity.
Exact primitive large-cycle fixtures reach period 89,309. These checks
are arithmetic, not estimates of positive asymptotic mass or signed traces.
