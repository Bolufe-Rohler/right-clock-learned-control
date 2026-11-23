"""Tests run in a throw-away results/models/state tree at a mini budget, never the repository's
results and never a cluster campaign's (slurm/narval/lib.sh exports MHRL_RESULTS etc.; the tests
override them unconditionally). The environment must be set before mhrl is imported
(mhrl.config reads it once)."""
import os
import tempfile

_TMP = tempfile.mkdtemp(prefix="mhrl_tests_")
os.environ["MHRL_RESULTS"] = os.path.join(_TMP, "results")
os.environ["MHRL_MODELS"] = os.path.join(_TMP, "models")
os.environ["MHRL_STATE"] = os.path.join(_TMP, "state")
os.environ["MHRL_BUDGET_FACTOR"] = "200"
os.environ["MHRL_WORKERS"] = "1"
os.environ.pop("MHRL_RUN", None)
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
