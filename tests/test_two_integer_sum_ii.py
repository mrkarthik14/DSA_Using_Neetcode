import pytest

from conftest import load_solution_class, submission_files

PROBLEM = "two-integer-sum-ii"


@pytest.fixture(params=submission_files(PROBLEM))
def solution(request):
    return load_solution_class(PROBLEM, request.param)()


@pytest.mark.parametrize(
    "numbers,target,expected",
    [
        ([1, 2, 3, 4], 3, [1, 2]),
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1, 2]),
        ([1, 2, 3, 4, 5], 9, [4, 5]),
        ([1, 1], 2, [1, 2]),
        ([-5, -3, 0, 2, 4], -1, [1, 5]),
    ],
)
def test_two_sum_ii(solution, numbers, target, expected):
    assert solution.twoSum(numbers, target) == expected
