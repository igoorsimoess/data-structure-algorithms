# check if the two strings length are equal.
"""
Description: Given two strings s and t, return true if t is an anagram of s, and false otherwise.
An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase.

"""

# Thought Process

"""
1. Receive two strings
2. Check if strings are not empty
3. For each element of first string, put it on a hashmap with the count of appearance
4. For each char of second string, decrease the number on the hashmap.
5. If any element of the hashmap is different then zero, False
"""


def check_anagram(s, t):
    """
    Checks if two strings are anagrams
    """
    # define the s hashmap
    s_hashmap = {}
    if len(s) != len(t):
        return False

    for letter in s:
        if letter not in s_hashmap:
            s_hashmap[letter] = 1
        else:
            s_hashmap[letter] += 1

    for letter in t:
        if letter not in s_hashmap:
            return False
        else:
            s_hashmap[letter] -= 1
    # print(["True" if x == True else "False" for x in s_hashmap.values()])
    if any(s_hashmap.values()):  # returns True if any item evaluates to True
        return False
    else:
        return True


# Testing

s = str(input("Enter first string: \n"))
t = str(input("Enter second string: \n"))

result = check_anagram(s, t)
print(result)
