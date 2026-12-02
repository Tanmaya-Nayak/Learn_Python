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

ar1 = [1, 5, 10, 20, 40, 80]
ar2 = [6, 7, 20, 80, 100]
ar3 = [3, 4, 15, 20, 30, 70, 80, 120]
ar1 = set(ar1)
ar2 = set(ar2)
ar3 = set(ar3)
print(ar1&ar2&ar3)
