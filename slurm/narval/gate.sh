#!/bin/bash
# Gate of one round of a stage (afterany on the stage's array; submitted by submit.sh).
# Complete -> submit the first stage of THEN (if any). Incomplete -> resubmit what is left as
# round ROUND+1, up to MAX_ROUNDS. Compute nodes may submit jobs on the Alliance clusters.
set -uo pipefail
source "${PROJECT_ROOT:?}/slurm/narval/lib.sh"
mhrl_activate
mhrl_banner
THEN="${THEN:-}"; THEN="${THEN//+/ }"
echo "gate: stage ${STAGE:?} round ${ROUND:?} of at most ${MAX_ROUNDS:?}; then: '${THEN:-}'"
if python -m mhrl.cluster status --stage "$STAGE"; then
    echo "stage $STAGE complete"
    if [[ -n "${THEN:-}" ]]; then
        NEXT="${THEN%% *}"; REST="$(echo "${THEN#"$NEXT"}" | xargs)"
        THEN="$REST" ROUND=1 bash "$PROJECT_ROOT/slurm/narval/submit.sh" "$NEXT"
    fi
    exit 0
fi
if (( ROUND >= MAX_ROUNDS )); then
    echo "stage $STAGE still incomplete after $ROUND rounds; stopping (see status above)" >&2
    exit 1
fi
ROUND=$(( ROUND + 1 )) bash "$PROJECT_ROOT/slurm/narval/submit.sh" "$STAGE"
