#!/bin/bash
# One array task of stages A-C (submitted by submit.sh; whole node). Runs its slice of the
# manifest with mhrl.cluster run, which stops resumable work before the time limit so that a
# resubmitted task resumes it. Exit 0 = every line of the slice done, 3 = some left.
set -uo pipefail
source "${PROJECT_ROOT:?}/slurm/narval/lib.sh"
mhrl_activate
mhrl_banner
export MHRL_TASK_SECONDS="$(mhrl_seconds "${TIME:?}")"
export MHRL_DEADLINE="$(( $(date +%s) + MHRL_TASK_SECONDS - 120 ))"
python -m mhrl.cluster run --stage "${STAGE:?}" --task "${SLURM_ARRAY_TASK_ID:?}"
