# 1. Create a set with values {1, 2, 3, 4}
s = {1, 2, 3, 4}
print(s)

# 2. Add the value 5 to the set {1, 2, 3, 4}
s = {1, 2, 3, 4}
s.add(5)
print(s)

# 3. Remove the value 3 from the set {1, 2, 3, 4}
s = {1, 2, 3, 4}
s.remove(3)
print(s)

# 4. Check if 2 exists in the set {1, 2, 3, 4}
s = {1, 2, 3, 4}
print(2 in s)

# 5. Convert the list [1, 2, 2, 3, 4, 4] into a set
lst = [1, 2, 2, 3, 4, 4]
print(set(lst))

# 6. Convert the tuple (10, 20, 30) into a set
t = (10, 20, 30)
print(set(t))

# 7. Union of sets {1, 2, 3} and {3, 4, 5}
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))

# 8. Intersection of sets {1, 2, 3} and {3, 4, 5}
print(a.intersection(b))

# 9. Difference between sets {1, 2, 3, 4} and {3, 4}
x = {1, 2, 3, 4}
y = {3, 4}
print(x.difference(y))

# 10. Create a copy of the set {5, 6, 7}
s = {5, 6, 7}
copy_set = s.copy()
print(copy_set)

# 11. Remove all elements from the set {1, 2, 3}
s = {1, 2, 3}
s.clear()
print(s)

# 12. Check whether {1, 2} is a subset of {1, 2, 3}
a = {1, 2}
b = {1, 2, 3}
print(a.issubset(b))

# 13. Check whether {1, 2, 3} is a superset of {1, 2}
print(b.issuperset(a))

# 14. Symmetric difference between {1, 2, 3} and {3, 4, 5}
a = {1, 2, 3}
b = {3, 4, 5}
print(a.symmetric_difference(b))

# 15. Add multiple elements {8, 9, 10} into {1, 2, 3}
s = {1, 2, 3}
s.update({8, 9, 10})
print(s)

# 16. Remove a random element from the set {1, 2, 3}
s = {1, 2, 3}
print(s.pop())
print(s)

# 17. Check if two sets {1, 2, 3} and {3, 2, 1} are equal
a = {1, 2, 3}
b = {3, 2, 1}
print(a == b)

# 18. Extract unique values from list [1, 2, 2, 3, 4, 4, 5]
lst = [1, 2, 2, 3, 4, 4, 5]
unique = set(lst)
print(unique)

# 19. Convert the set {1, 2, 3} into a list
s = {1, 2, 3}
print(list(s))

# 20. From {1, 2, 3, 4, 5}, remove {2, 4}
s = {1, 2, 3, 4, 5}
s.difference_update({2, 4})
print(s)