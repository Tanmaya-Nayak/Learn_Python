# Q1: Write a program to find set of common elements in three lists using sets.
#
# Input : ar1 = [1, 5, 10, 20, 40, 80]
#         ar2 = [6, 7, 20, 80, 100]
#         ar3 = [3, 4, 15, 20, 30, 70, 80, 120]
#
# Output : [80, 20]

"""
ar1 = [1, 5, 10, 20, 40, 80]
ar2 = [6, 7, 20, 80, 100]
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]
ar4 = []
Set = set()

for i in ar1:
    for j in ar2:
        if i == j:
           for k in ar3:
               if i == k:
                   ar4.append(i)
               else:
                    continue
Set.update(ar4)
print(Set)
"""
"""
ar1 = [1, 5, 10, 20, 40, 80]
Len1 = len(ar1)
ar2 = [6, 7, 20, 80, 100]
Len2 = len(ar2)
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]
Len3 = len(ar3)
MinL = min(Len1,Len2)
ar4 = []
Set = set()

if Len1 <= Len2:
    for i in ar1:
        for j in range(len(ar2)):
            if i == ar2[j]:
                ar4.append(i)
            else:
                continue
elif Len2 < Len1:
    for i in ar2:
        for j in range(len(ar1)):
            if i == ar1[j]:
                ar4.append(i)
            else:
                continue

Len4 = len(ar4)
if Len3 <= Len4:
    for i in ar3:
        for j in range(len(ar4)):
            if i == ar4[j]:
                Set.add(i)
            else:
                continue
elif Len4 < Len3:
    for i in ar4:
        for j in range(len(ar3)):
            if i == ar3[j]:
                Set.add(i)
            else:
                continue
print(Set)
"""
"""
ar1 = [1, 5, 10, 20, 40, 80]
ar2 = [6, 7, 20, 80, 100]
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]
ar1 = set(ar1)
ar2 = set(ar2)
ar3 = set(ar3)
print(ar1&ar2&ar3)
"""


# Q2: Write a program to count unique number of vowels using sets in a given string. Lowercase and upercase vowels will be taken as different.
#
# Input:
#
# Str1 = "hands-on data science mentorship progrAm with live classes at affordable fee only on CampusX"
#
# Output:
#
# No of unique vowels-6

"""
Str1 = "hands-on data science mentorship progrAm with live classes at affordable fee only on CampusX"
Len = len(Str1) 
Set = set()

for i in range(Len):
    if Str1[i] in "AEIOUaeiou":
        Set.add(Str1[i])
    else:
        continue
print(len(Set))
"""

"""
Vowels = {i for i in Str1 if i in "AEIOUaeiou"}
"""

# Q3: Write a program to Check if a given string is binary string of or not.
#
# A string is said to be binary if it's consists of only two unique characters.
#
# Take string input from user.
#
# Input: str = "01010101010"
# Output: Yes
#
# Input: str = "1222211"
# Output: Yes
#
# Input: str = "Campusx"
# Output: No

"""
Str = input("Str = ")
Len = len(Str)
Set = set()

for i in range(Len):
    Set.add(Str[i])

if len(Set)== 2:
    print("Yes")
else:
    print("No")
"""
"""
Str = input("Str = ")

if len(set(Str)) == 2:
    print("Yes")
else:
    print("No")
"""

# Q4: find union of n arrays.
#
# Example 1:
#
# Input:
#
# [[1, 2, 2, 4, 3, 6],
#  [5, 1, 3, 4],
#  [9, 5, 7, 1],
#  [2, 4, 1, 3]]
#
# Output:
#
# [1, 2, 3, 4, 5, 6, 7, 9]

"""
I =  [[1, 2, 2, 4, 3, 6],[5, 1, 3, 4],[9, 5, 7, 1],[2, 4, 1, 3]]
Set = set()

for i in I:
    Set.update(i)
print(Set)
"""
"""
Result = set()

for i in I:
    Result = Result.union(i)
"""

# Q5: Intersection of two lists. 
# Intersection of two list means we need to take all those elements which are common to both of the initial lists and 
# store them into another list. Only use using list-comprehension.
#
# Example 1:
#
# Input:
#
# lst1 = {15, 9, 10, 56, 23, 78, 5, 4, 9}
# lst2 = {9, 4, 5, 36, 47, 26, 10, 45, 87}
#
# Output:
#
# [9, 10, 4, 5]
#
# Example 2:
#
# Input:
#
# lst1 = {4, 9, 1, 17, 11, 26, 28, 54, 69}
# lst2 = {9, 9, 74, 21, 45, 11, 63, 28, 26}
#
# Output:
#
# [9, 11, 26, 28]

"""
lst1 = {4, 9, 1, 17, 11, 26, 28, 54, 69}
lst2 = {9, 9, 74, 21, 45, 11, 63, 28, 26} 

Output = [i for i in lst1 for j in lst2 if i == j]
print(Output)
"""
