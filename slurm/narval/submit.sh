#!/bin/bash
# Submit one stage of the analytics campaign (from a login node; the gate job also calls it).
#
#     ACCOUNT=<cpu-account> bash slurm/narval/submit.sh A            # stage A only
#     ACCOUNT=<cpu-account> THEN="B C D" bash slurm/narval/submit.sh A   # A, then B, C, D
#     ACCOUNT=<cpu-account> bash slurm/narval/submit.sh B            # B (needs A complete)
#     DRY=1 ... bash slurm/narval/submit.sh A                        # print, submit nothing
#     ACCOUNT=<cpu-account> THEN="B2 C2 D2" bash slurm/narval/submit.sh A2  # campaign 2
#
# Campaign 2 (2026-11-18): A2 (X4 tuning + trainings, X3 trainings) needs a preflight passed
# after the campaign-2 commit; B2 needs A2; C2 needs B2 and campaign 1's C; D2 = analysis of
# both campaigns (python -m mhrl.analytics --campaign2).
#
# A, B, C: the stage's manifest (built once, never rewritten), cost-balanced slices of the lines
# still to do, one array of whole-node tasks (TIME, default 3:00:00, which keeps every node
# eligible), and a gate job (afterany) that checks completion. Incomplete -> the gate resubmits
# what is left (ROUND+1, at most MAX_ROUNDS; trainings resume from their checkpoints; a line that
# fails twice for a reason other than the deadline is stuck and reported, not retried).
# Complete -> the gate submits the first stage of THEN. D: the aggregation, one small job.
# A stage refuses to start before its predecessor is complete (stage A: before a passed
# preflight), unless FORCE=1.

set -euo pipefail
STAGE="${1:?usage: submit.sh A|B|C|D|A2|B2|C2|D2|A3|B3|C3|D3|C4|D4}"
: "${ACCOUNT:?set ACCOUNT=<cpu account>}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "$HERE/lib.sh"
TIME="${TIME:-3:00:00}"
ROUND="${ROUND:-1}"
MAX_ROUNDS="${MAX_ROUNDS:-8}"
# NODE_CORES (64) and MEM (Narval: 0 = whole node; 192-core clusters: 128G) come from lib.sh
THEN="${THEN:-}"; THEN="${THEN//+/ }"   # travels through --export as B+C+D
run() { if [[ -n "${DRY:-}" ]]; then echo "DRY: $*" >&2; echo 0; else "$@"; fi; }

if [[ -z "${SLURM_JOB_ID:-}" ]]; then mhrl_activate >/dev/null; fi  # the gate is already active
cd "$PROJECT_ROOT"
mkdir -p "$MHRL_RUN/logs/$STAGE"
EXPORTS="ALL,PROJECT_ROOT=$PROJECT_ROOT,MHRL_RUN=$MHRL_RUN,VENV=$VENV,PYVER=$PYVER,ACCOUNT=$ACCOUNT,NODE_CORES=$NODE_CORES,MEM=$MEM"

# ---------------------------------------------------------------- predecessor
if [[ -z "${FORCE:-}" ]]; then
    case "$STAGE" in
        A) python - <<PY || { echo "stage A needs a passed preflight (FORCE=1 to override)" >&2; exit 1; }
import json, sys
r = json.load(open("$MHRL_RUN/campaign/preflight/report.json"))
sys.exit(0 if r.get("ok") else 1)
PY
           ;;
        B) python -m mhrl.cluster status --stage A >/dev/null || { echo "stage A is not complete" >&2; exit 1; } ;;
        C) python -m mhrl.cluster status --stage B >/dev/null || { echo "stage B is not complete" >&2; exit 1; } ;;
        D) python -m mhrl.cluster status --stage C >/dev/null || { echo "stage C is not complete" >&2; exit 1; } ;;
        A2) python - <<PY || { echo "stage A2 needs a preflight passed with the campaign-2 smoke (FORCE=1 to override)" >&2; exit 1; }
import json, sys
r = json.load(open("$MHRL_RUN/campaign/preflight/report.json"))
sys.exit(0 if r.get("ok") and "C2" in (r.get("smoke") or {}).get("stages", {}) else 1)
PY
           ;;
        B2) python -m mhrl.cluster status --stage A2 >/dev/null || { echo "stage A2 is not complete" >&2; exit 1; } ;;
        C2) { python -m mhrl.cluster status --stage B2 >/dev/null && python -m mhrl.cluster status --stage C >/dev/null; } || { echo "stage C2 needs B2 and C complete" >&2; exit 1; } ;;
        D2) python -m mhrl.cluster status --stage C2 >/dev/null || { echo "stage C2 is not complete" >&2; exit 1; } ;;
        A3) python - <<PY || { echo "stage A3 needs a preflight passed with --campaign3 (FORCE=1 to override)" >&2; exit 1; }
import json, sys
r = json.load(open("$MHRL_RUN/campaign/preflight/report.json"))
sys.exit(0 if r.get("ok") and "C3" in (r.get("smoke") or {}).get("stages", {}) else 1)
PY
           ;;
        B3) python -m mhrl.cluster status --stage A3 >/dev/null || { echo "stage A3 is not complete" >&2; exit 1; } ;;
        C3) python -m mhrl.cluster status --stage B3 >/dev/null || { echo "stage B3 is not complete" >&2; exit 1; } ;;
        D3) python -m mhrl.cluster status --stage C3 >/dev/null || { echo "stage C3 is not complete" >&2; exit 1; } ;;
        C4) python - <<PY || { echo "stage C4 needs B2 complete and a preflight passed with --campaign4 (FORCE=1 to override)" >&2; exit 1; }
import json, subprocess, sys
r = json.load(open("$MHRL_RUN/campaign/preflight/report.json"))
ok = r.get("ok") and "C4" in (r.get("smoke") or {}).get("stages", {})
ok = ok and subprocess.run([sys.executable, "-m", "mhrl.cluster", "status", "--stage", "B2"],
                           capture_output=True).returncode == 0
sys.exit(0 if ok else 1)
PY
           ;;
        D4) python -m mhrl.cluster status --stage C4 >/dev/null || { echo "stage C4 is not complete" >&2; exit 1; } ;;
        *) echo "unknown stage $STAGE" >&2; exit 1 ;;
    esac
fi

# ---------------------------------------------------------------- stage D
if [[ "$STAGE" == "D" || "$STAGE" == "D2" || "$STAGE" == "D3" || "$STAGE" == "D4" ]]; then
    [[ "$STAGE" == "D2" ]] && EXPORTS="$EXPORTS,MHRL_ANALYTICS_ARGS=--campaign2"
    [[ "$STAGE" == "D3" ]] && EXPORTS="$EXPORTS,MHRL_ANALYTICS_ARGS=--campaign3"
    [[ "$STAGE" == "D4" ]] && EXPORTS="$EXPORTS,MHRL_ANALYTICS_ARGS=--campaign4"
    JID=$(run sbatch --parsable --account="$ACCOUNT" --job-name=mhrl-$STAGE --nodes=1 --ntasks=1 \
        --cpus-per-task=8 --mem=32G --time=1:00:00 --output="$MHRL_RUN/logs/$STAGE/%x-%j.out" \
        --export="$EXPORTS" "$HERE/stage-d.sh")
    echo "stage $STAGE: job $JID -> $MHRL_RUN/analysis/"
    exit 0
fi

# refuse to re-slice under a running round of the same stage
if [[ -z "${SLURM_JOB_ID:-}" ]] && squeue -h -u "${USER:-$(id -un)}" -o "%j" 2>/dev/null | grep -qx "mhrl-$STAGE"; then
    echo "stage $STAGE has jobs queued or running; wait for its gate (or scancel them first)" >&2
    exit 1
fi

# ---------------------------------------------------------------- manifest + slices
if [[ "$ROUND" == "1" ]]; then python -m mhrl.cluster manifest --stage "$STAGE"; fi
python -m mhrl.cluster slices --stage "$STAGE" --node-cores "$NODE_CORES" --walltime-hours "$(( $(mhrl_seconds "$TIME") / 3600 ))"
N=$(python -c "import json; print(len(json.load(open('$MHRL_RUN/campaign/$STAGE/slices.json'))['tasks']))")
if [[ "$N" == "0" ]]; then
    if python -m mhrl.cluster status --stage "$STAGE"; then
        echo "stage $STAGE is complete"
        if [[ -n "$THEN" ]]; then
            NEXT="${THEN%% *}"; REST="$(echo "${THEN#"$NEXT"}" | xargs)"
            THEN="$REST" ROUND=1 FORCE= bash "$HERE/submit.sh" "$NEXT"
        fi
        exit 0
    fi
    echo "stage $STAGE: only stuck lines are left (see status above); nothing resubmitted" >&2
    exit 1
fi

JID=$(run sbatch --parsable --account="$ACCOUNT" --job-name="mhrl-$STAGE" --array="0-$((N - 1))" \
    --nodes=1 --ntasks=1 --cpus-per-task="$NODE_CORES" --mem="$MEM" --time="$TIME" \
    --output="$MHRL_RUN/logs/$STAGE/%x-r${ROUND}-%A_%a.out" \
    --export="$EXPORTS,STAGE=$STAGE,TIME=$TIME" "$HERE/stage.sh")
GID=$(run sbatch --parsable --account="$ACCOUNT" --job-name="mhrl-gate-$STAGE" \
    --dependency="afterany:$JID" --nodes=1 --ntasks=1 --cpus-per-task=1 --mem=4G --time=0:30:00 \
    --output="$MHRL_RUN/logs/$STAGE/%x-r${ROUND}-%j.out" \
    --export="$EXPORTS,STAGE=$STAGE,TIME=$TIME,ROUND=$ROUND,MAX_ROUNDS=$MAX_ROUNDS,THEN=${THEN// /+}" \
    "$HERE/gate.sh")
echo "stage $STAGE round $ROUND: array $JID ($N tasks x $NODE_CORES cores, mem $MEM, $TIME, on $MHRL_CLUSTER), gate $GID${THEN:+, then: $THEN}"
