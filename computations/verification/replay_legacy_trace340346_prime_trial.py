if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from pathlib import Path
import tempfile,subprocess
root=Path(__file__).resolve().parents[2]
with tempfile.TemporaryDirectory(prefix="trial-replay-") as d:
 exe=Path(d)/"trial"
 subprocess.run(["g++","-O2","-std=c++17",str(root/'record/audits/legacy_batch19_20261227/trace340346_prime_trial.cpp'),"-o",str(exe)],check=True)
 subprocess.run([str(exe)],check=True)
