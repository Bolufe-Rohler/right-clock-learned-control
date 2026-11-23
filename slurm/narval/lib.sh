#!/bin/bash
# Shared preamble of every Narval job and script of the analytics campaign (2026-11-16).
# Sourced, never executed. Mirrors uescmaes-rl/experiments/slurm/narval/lib.sh.
#
# Layout:
#   $PROJECT_ROOT                 this repository, e.g. ~/right-clock-learned-control
#   $VENV                         ~/venvs/mhrl_portfolio (own venv; CPU only; no PyTorch)
#   $MHRL_RUN                     $SCRATCH/mhrl-analytics: results/, models/, state/, campaign/, logs/
#
# Batch scripts run from Slurm's spool copy, so PROJECT_ROOT must come from the environment
# (submit.sh exports it); dirname of this file is only a fallback for login-node use.

PROJECT_ROOT="${PROJECT_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
VENV="${VENV:-$HOME/venvs/mhrl_portfolio}"
PYVER="${PYVER:-3.12}"            # the desktop runs Python 3.12
MHRL_RUN="${MHRL_RUN:-${SCRATCH:-$HOME/scratch}/mhrl-analytics}"
export PROJECT_ROOT VENV PYVER MHRL_RUN
export MHRL_RESULTS="$MHRL_RUN/results" MHRL_MODELS="$MHRL_RUN/models" MHRL_STATE="$MHRL_RUN/state"

# Task shape per cluster (2026-11-17). Every task is 64 cores (the shape the slices and the
# preflight were built for: two 32-worker lines at a time). Narval nodes have 64 cores, so a task
# is a whole node (--mem=0 = all of its memory). Fir, Nibi and Rorqual nodes have 192 cores and
# ~750 GB: a task asks for 64 cores and 128 GB, three to a node; --mem=0 there would take a whole
# node's memory for a third of its cores. CC_CLUSTER is set on every Alliance cluster.
# NODE_CORES / MEM in the environment override these.
MHRL_CLUSTER="${CC_CLUSTER:-unknown}"
case "$MHRL_CLUSTER" in
    narval) _cores=64; _mem=0 ;;
    *)      _cores=64; _mem=128G ;;
esac
NODE_CORES="${NODE_CORES:-$_cores}"
MEM="${MEM:-$_mem}"
export MHRL_CLUSTER NODE_CORES MEM

mhrl_activate() {
    if [[ -n "${MHRL_LOCAL_TEST:-}" ]]; then
        echo "  MHRL_LOCAL_TEST=1: no module load, no venv activation"
    else
        module purge
        module load StdEnv/2023
        module load python/"$PYVER"
        # isolation: a stale PYTHONPATH or ~/.local package silently shadows the venv
        unset PYTHONPATH
        export PYTHONNOUSERSITE=1
        source "${VENV:?}/bin/activate"
    fi
    export CUDA_VISIBLE_DEVICES=""
    # one thread per process: every job runs a pool of single-threaded workers, one per core
    export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
    export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1 TF_CPP_MIN_LOG_LEVEL=2
    export PYTHONUNBUFFERED=1
    cd "$PROJECT_ROOT"
}

mhrl_banner() {
    echo "=== $(date -Is) ==="
    echo "  host    : $(hostname) (cluster $MHRL_CLUSTER)"
    echo "  job     : ${SLURM_JOB_ID:-none} task ${SLURM_ARRAY_TASK_ID:-none}"
    echo "  cpus    : ${SLURM_CPUS_PER_TASK:-?}"
    echo "  python  : $(command -v python3)"
    echo "  commit  : $(git -C "$PROJECT_ROOT" rev-parse --short HEAD 2>/dev/null || echo unknown)"
    echo "  run dir : $MHRL_RUN"
}

# seconds in a Slurm time limit: M, M:S, H:M:S, D-H, D-H:M, D-H:M:S
mhrl_seconds() {
    local t="$1" d=0 h=0 m=0 s=0
    if [[ "$t" == *-* ]]; then d="${t%%-*}"; t="${t#*-}"
        IFS=: read -r h m s <<<"$t"
    else
        local n; n=$(awk -F: '{print NF}' <<<"$t")
        case "$n" in
            1) m="$t" ;;
            2) IFS=: read -r m s <<<"$t" ;;
            *) IFS=: read -r h m s <<<"$t" ;;
        esac
    fi
    echo $(( 10#${d:-0}*86400 + 10#${h:-0}*3600 + 10#${m:-0}*60 + 10#${s:-0} ))
}
