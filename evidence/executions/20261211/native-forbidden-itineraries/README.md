# Native forbidden itinerary finite controls

Exact replay enumerates 823,543 label words, checks the padded obstruction and cyclic sliding seams, and proves selected literal finite sharp traces are nonzero. Dense diagnostics and scoped Lean guards do not formalize the analytic count-sector asymptotics.

```sh
python computations/verification/physical_native_sharp_itinerary_replay.py
python computations/verification/physical_native_sharp_itinerary_numeric.py
cd formalization
lake env lean Bgs/NativeSharpItineraryGuard.lean
```
