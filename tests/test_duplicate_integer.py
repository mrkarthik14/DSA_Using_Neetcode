import pytest

from conftest import load_solution_class, submission_files

PROBLEM = "duplicate-integer"


@pytest.fixture(params=submission_files(PROBLEM))
def solution(request):
    return load_solution_class(PROBLEM, request.param)()


@pytest.mark.parametrize(
    "nums,expected",
    [
        ([1, 2, 3, 3], True),
        ([1, 2, 3, 4], False),
        ([], False),
        ([1], False),
        ([0, 0], True),
        ([-1, -1], True),
        ([-1, 1], False),
        ([5, 4, 3, 2, 1, 5], True),
    ],
)
def test_has_duplicate(solution, nums, expected):
    assert solution.hasDuplicate(nums) is expected
