#!/bin/bash
# Stage D: aggregation (submitted by submit.sh D). Writes $MHRL_RUN/analysis/.
set -euo pipefail
source "${PROJECT_ROOT:?}/slurm/narval/lib.sh"
mhrl_activate
mhrl_banner
python -m mhrl.analytics ${MHRL_ANALYTICS_ARGS:-}
echo
echo "To bring the tables home (small files):"
DEST=results; [[ "${MHRL_ANALYTICS_ARGS:-}" == *--campaign2* ]] && DEST=results2
[[ "${MHRL_ANALYTICS_ARGS:-}" == *--campaign3* ]] && DEST=results3
[[ "${MHRL_ANALYTICS_ARGS:-}" == *--campaign4* ]] && DEST=results4
echo "  rsync -a $MHRL_RUN/analysis/ $PROJECT_ROOT/analytics/$DEST/ && cd $PROJECT_ROOT && git add analytics/$DEST && git commit -m 'Analytics campaign: stage D tables' && git push"
