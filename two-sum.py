"""
Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

Do not use the same element twice
Assume that each input would have exactly one solution

"""

nums = [2, 7, 11, 15, 12, 16, 18, 21, 10, 3, 300]
target = 302


# brute force
def get_target(nums: list[int], target: int = target) -> tuple[int, int]:
    for k, v in enumerate(nums):
        for j, i in enumerate(nums[k + 1 :], start=k + 1):
            if v + i == target:
                return (k, j)
    return (-1, -1)


# Hash map to store element sums


def find_sum(nums: list[int], target: int = target) -> tuple[int, int]:
    values = {}

    for idx, item in enumerate(nums):  # gets value and index
        if values.get(item) is not None:
            return (values[item], idx)

        complement = target - item
        values[complement] = idx


# Tests
# print(get_target(nums, target))
print(find_sum(nums, target))
