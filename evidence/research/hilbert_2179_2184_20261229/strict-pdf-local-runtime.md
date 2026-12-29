# Exact local strict PDF build

All three pdflatex calls used the maintained builder and exact input bytes. Local CPU allowance 360 seconds instead of 90 seconds only; no change to repository build script, engine args, warning/source-hash gate, or proof. Final build PASS; all 136 committed source hashes match. Hosted manuscript CI still runs the repository build normally and must separately pass.
