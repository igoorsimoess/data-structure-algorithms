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
    # stores the complement to the target
    values = {}

    for idx, item in enumerate(nums):
        if values.get(item) is not None:
            item = values.get(item)
            return (item, idx)

        complement = target - item
        # hashmap receives {complement: position} e.g.: {-6: 2}
        values[complement] = idx

    print(f"values: {values}")


# Tests
# print(get_target(nums, target))
print(find_sum(nums, target))
