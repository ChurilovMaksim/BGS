# Exact local strict PDF build

All three pdflatex calls used the maintained builder and exact input bytes. In this shared cloud CPU-constrained environment, the unchanged 90-second deadline initially expired, so the local invocation extended only subprocess timeout to 360 seconds (no change to repository build script, engine args, warning/source-hash gate or any proof). Final build status PASS; all 135 committed source hashes match. Hosted manuscript CI still runs the repository build normally and must separately pass.
