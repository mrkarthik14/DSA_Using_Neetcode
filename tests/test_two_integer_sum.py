import pytest

from conftest import load_solution_class, submission_files

PROBLEM = "two-integer-sum"


@pytest.fixture(params=submission_files(PROBLEM))
def solution(request):
    return load_solution_class(PROBLEM, request.param)()


@pytest.mark.parametrize(
    "nums,target,expected",
    [
        ([3, 4, 5, 6], 7, [0, 1]),
        ([4, 5, 6], 10, [0, 2]),
        ([5, 5], 10, [0, 1]),
        ([2, 7, 11, 15], 9, [0, 1]),
        ([-3, 4, 3, 90], 0, [0, 2]),
        ([0, 4, 3, 0], 0, [0, 3]),
    ],
)
def test_two_sum_found(solution, nums, target, expected):
    assert solution.twoSum(nums, target) == expected


def test_two_sum_not_found(solution):
    assert solution.twoSum([1, 2, 3], 100) == []


def test_two_sum_empty(solution):
    assert solution.twoSum([], 5) == []
