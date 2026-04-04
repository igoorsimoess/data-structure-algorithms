"""
Description: Given an integer array nums,
return true if any value appears at least twice in the array, and return false if every element is distinct.
"""

"""
Receives an arr of numbers

True if one value appears twice.

False if elements are distincts


Iterates through each elements. Stores the number of occurerences.

Brute force:
    for each element, compare with the other elements. If any is equal, returns True

"""


def contains_duplicate(arr: list) -> bool:
    for i in range(len(arr)):
        if i < (len(arr) - 1):
            if arr[i] == arr[i + 1]:
                # on first found
                return True
    return False


test = list(input("Enter a list of numbers: \n"))
result = contains_duplicate(test)
print(result)
