# Generated-status and active native census review

The exact initial PR617 head omitted regeneration of root RESULTS.md after
the last two finite native-evaluation replacements. Root identified the
generated census drift before merging, regenerated through the dedicated
generator, verified exact corrected tree e5cc56aeaa1baa22668b4724196db4714e984c07,
and advanced the PR and separate working refs by an ordinary fast-forward
to 6a8e7a30b23d312e360028725ffbb2863d0b3c35; all of its CI must be rerun.
The complete scientific-registry command sequence passed locally.

Two narrowly scoped maintenance changes prevent recurrence: render_status.py
now includes the separate root RESULTS.md generator in its generated surfaces
(check and write); and render_results.lean_stats scans every active file for
native_decide, including Bgs.lean, while retaining the historical module count
excluding that import aggregator. The prior count could miss invocations in
the aggregator. The regression fixture has one live root invocation along
with commented and string occurrences; counts include exactly the intended
live tokens. Normal and optimized unit tests pass; the lexical tally remains
distinct from compiled axiom trust and does not prove semantic correspondence.
