import pytest

from conftest import load_solution_class, submission_files

PROBLEM = "three-integer-sum"


@pytest.fixture(params=submission_files(PROBLEM))
def solution(request):
    return load_solution_class(PROBLEM, request.param)()


def normalize(triplets):
    return sorted(sorted(t) for t in triplets)


@pytest.mark.parametrize(
    "nums,expected",
    [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([0, 1, 1], []),
        ([0, 0, 0], [[0, 0, 0]]),
        ([0, 0, 0, 0], [[0, 0, 0]]),
        ([-2, 0, 1, 1, 2], [[-2, 0, 2], [-2, 1, 1]]),
        ([1, 2, 3], []),
        ([-1, -1, -1, 2], [[-1, -1, 2]]),
    ],
)
def test_three_sum(solution, nums, expected):
    assert normalize(solution.threeSum(nums)) == normalize(expected)


def test_three_sum_no_duplicate_triplets(solution):
    result = solution.threeSum([-1, 0, 1, 2, -1, -4, -1, 0, 1])
    normalized = normalize(result)
    assert len(normalized) == len(set(map(tuple, normalized)))
    assert all(sum(t) == 0 for t in normalized)
