names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

for i in range(len(names)):
    print(names[i], scores[i])

for name, score in zip(names, scores):
    print(f"{name}: {score}")

temps = [18, 21, 35, 19]

# find is at least one > 30

# find if every value > 0

# Check if at least one item meets a condition
has_heatwave = any(t > 30 for t in temps)  # True

# Check if every item meets a condition
all_above_freezing = all(t > 0 for t in temps)  # True

'''
Problem: 
Given a string s, find the first non-repeating character in it and return its index. 
If it does not exist, return -1.
Example: s = "leetcode" → 0 (since 'l' appears only once)
'''
def first_uniq_char(s):
    counts = {}
    for char in s:
        counts[char] = counts.get(char, 0) + 1

    # for i, char in enumerate(s):
    #     if counts[char] == 1:
    #         return i
    for key, value in counts.items():
        if value == 1:
            return key
    return -1

print(first_uniq_char("eetcodae"))

'''
Problem: Given two strings s and t, determine if they are isomorphic. 
Two strings are isomorphic if the characters in s can be replaced to get t with a strict one-to-one mapping 
(no two characters may map to the same character, and a character may map to itself).
• Example 1: s = "egg", t = "add" → True
• Example 2: s = "foo", t = "bar" → False
'''