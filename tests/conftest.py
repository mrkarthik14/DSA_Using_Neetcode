import typing
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS_DIR = REPO_ROOT / "Data Structures & Algorithms"


def load_solution_class(problem_id, submission_file):
    """Execute a submission file and return its Solution class.

    Submission files use bare typing names (e.g. ``List``) without imports,
    so the typing namespace is injected before execution.
    """
    source = (SOLUTIONS_DIR / problem_id / submission_file).read_text()
    namespace = {
        "List": typing.List,
        "Dict": typing.Dict,
        "Optional": typing.Optional,
        "Set": typing.Set,
        "Tuple": typing.Tuple,
    }
    exec(compile(source, submission_file, "exec"), namespace)
    return namespace["Solution"]


def submission_files(problem_id):
    return sorted(p.name for p in (SOLUTIONS_DIR / problem_id).glob("submission-*.py"))
