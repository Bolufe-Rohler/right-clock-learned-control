#!/bin/bash
# RUN ONCE, ON A NARVAL LOGIN NODE (compute nodes have no internet).
#
#     cd ~/right-clock-learned-control
#     bash slurm/narval/00-setup.sh
#
# Builds ~/venvs/mhrl_portfolio the way uescmaes-rl does (Alliance wheelhouse first, PyPI
# downloads on the login node only), pinned to the desktop's versions where they matter
# (tensorflow-cpu 2.20.0, cma 4.5.0, ioh 0.4.0, numpy 2.5.4), proves it works, checks the seed
# ledger and creates the run tree on scratch with the repository's tuned configurations.
# FORCE=1 rebuilds the venv. No PyTorch: TensorFlow and PyTorch clash in one process.

set -euo pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/lib.sh"
WHEELS="${WHEELS:-$HOME/wheels/mhrl_portfolio}"

if [[ -n "${SLURM_JOB_ID:-}" ]]; then
    echo "ERROR: login-node script; you are inside job $SLURM_JOB_ID (no internet here)." >&2
    exit 1
fi
echo "repo    : $PROJECT_ROOT ($(git -C "$PROJECT_ROOT" rev-parse --abbrev-ref HEAD) @ $(git -C "$PROJECT_ROOT" rev-parse --short HEAD))"
echo "venv    : $VENV"
echo "run dir : $MHRL_RUN"
echo
echo "Accounts available to $USER (use the CPU one):"
sacctmgr -n show assoc where user="$USER" format=Account%-24 2>/dev/null | awk 'NF' | sort -u | sed 's/^/  /' || true
echo

module purge
module load StdEnv/2023
module load python/"$PYVER"
unset PYTHONPATH
export PYTHONNOUSERSITE=1
echo "python  : $(python3 --version)"

if [[ -d "$VENV" && -z "${FORCE:-}" ]]; then
    echo "venv exists (FORCE=1 to rebuild)"
else
    rm -rf "$VENV"; mkdir -p "$(dirname "$VENV")"
    virtualenv --no-download "$VENV"
fi
source "$VENV/bin/activate"
python -m pip install --no-index --upgrade pip >/dev/null

mkdir -p "$WHEELS"
install() {  # wheelhouse first; otherwise download here (login node) and install from the download
    local spec="$1"
    if python -m pip install --no-index "$spec" >/dev/null 2>&1; then
        echo "  $spec: Alliance wheelhouse"
    else
        echo "  $spec: not in the wheelhouse, downloading to $WHEELS"
        python -m pip download --no-cache-dir --only-binary=:all: -d "$WHEELS" "$spec" >/dev/null
        python -m pip install --no-index --find-links="$WHEELS" "$spec"
    fi
}
echo "Installing ..."
install "numpy==${NUMPY_VERSION:-2.5.4}"
for p in scipy pandas pytest gymnasium; do install "$p"; done
install "cma==4.5.0"
install "ioh==0.4.0"
install "tensorflow-cpu==2.20.0"

echo
python -m pip check && echo "pip check: clean"
mkdir -p "$MHRL_RUN"/{results,models,state,campaign,logs}
python -m pip freeze > "$MHRL_RUN/requirements-lock.txt"
echo "lock: $MHRL_RUN/requirements-lock.txt"

echo
echo "Verifying ..."
mhrl_activate >/dev/null
python - <<'PY'
import sys
from importlib.metadata import version
want = {"numpy": "2.5.4", "cma": "4.5.0", "ioh": "0.4.0", "tensorflow-cpu": "2.20.0"}
for name, v in want.items():
    got = version(name)
    print(f"  {name:15s} {got}{'' if got == v else '   (desktop: ' + v + ')'}")
try:
    import torch  # noqa: F401
    sys.exit("FATAL: PyTorch is installed in this venv; remove it (TF/PyTorch clash)")
except ImportError:
    pass
import tensorflow as tf
print(f"  TensorFlow devices: {[d.device_type for d in tf.config.get_visible_devices()]}")
from mhrl import jobs, ues_bridge  # noqa: F401
ues_bridge._ensure_path()
from uescmaes_rl.cmaes import default_local_optimizer
name = type(default_local_optimizer()).__name__
print(f"  UES local optimizer backend: {name}")
if name != "PyCMAAdapter":
    sys.exit(f"FATAL: UES backend is {name}, not PyCMAAdapter (pycma missing)")
from mhrl.suites import make_problem
import numpy as np
for fid in (15, 1004):
    p = make_problem(fid, 1 if fid < 1000 else 0, 20)
    print(f"  f{fid}: f(0) = {float(p(np.zeros((1, 20)))[0]):.6f}")
PY
python -m mhrl.ledger --check
python -m mhrl.cluster init

cat <<EOF

Environment OK. Next (the account is the CPU one printed above, e.g. def-bolufe or def-bolufe_cpu):

  1. preflight, one whole node, about 45 minutes:
       ACCOUNT=<cpu-account> bash slurm/narval/01-preflight.sh
     then read $MHRL_RUN/campaign/preflight/report.md

  2. the campaign, stages A -> B -> C -> D chained (each starts when the previous is complete):
       ACCOUNT=<cpu-account> THEN="B C D" bash slurm/narval/submit.sh A
EOF
