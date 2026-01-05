#tuple

# 1. Create a tuple (1,2,3,4) and access the element 3 using indexing.
t1 = (1, 2, 3, 4)
print(t1[2])   # 3


# 2. Convert the tuple (10,20,30) into a list.
print(list((10, 20, 30)))


# 3. Convert the list [1,2,3] into a tuple.
print(tuple([1, 2, 3]))


# 4. From the tuple ("a","b","c","d"), extract ("b","c") using slicing.
t2 = ("a", "b", "c", "d")
print(t2[1:3])   # ('b','c')


# 5. Check if "x" exists inside the tuple ("x","y","z").
print("x" in ("x", "y", "z"))  # True


# 6. Given (5,3,9,1), find the maximum value using a tuple function.
print(max((5, 3, 9, 1)))  # 9


# 7. Given (1,2,3), create (1,2,3,1,2,3) using tuple operations only.
t3 = (1, 2, 3)
print(t3 * 2)


# 8. Count how many times 2 appears in (1,2,2,3,2) using a tuple method.
print((1, 2, 2, 3, 2).count(2))  # 3


# 9. Find the index of "cat" in ("dog","cat","mouse").
print(("dog", "cat", "mouse").index("cat"))


# 10. Reverse (1,2,3,4,5) using slicing.
print((1, 2, 3, 4, 5)[::-1])


# 11. Combine (1,2) and (3,4) into (1,2,3,4) using tuple operations.
print((1, 2) + (3, 4))


# 12. Convert "hello" into a tuple of characters.
print(tuple("hello"))


# 13. Convert (1,2,3,4) into the list [1,4] (take only 1st & last).
t4 = (1, 2, 3, 4)
print([t4[0], t4[-1]])


# 14. Replace 30 with 99 in (10,20,30,40) -> convert to list then back.
t5 = (10, 20, 30, 40)
temp = list(t5)
temp[2] = 99
t5 = tuple(temp)
print(t5)  # (10,20,99,40)


# 15. Using unpacking, extract a=1, b=2, c=3 from (1,2,3).
a, b, c = (1, 2, 3)
print(a, b, c)


# 16. Create a nested tuple: turn (1,2,3) into ((1,2,3),).
t6 = (1, 2, 3)
print((t6,))


# 17. Merge ("a","b") with ("c","d") to get ("a","b","c","d").
print(("a", "b") + ("c", "d"))


# 18. Check if tuple (1,2,3) is equal to its reverse.
t7 = (1, 2, 3)
print(t7 == t7[::-1])   # False


# 19. Convert a tuple of lists ([1,2], [3,4]) into a single flat list [1,2,3,4].
t8 = ([1, 2], [3, 4])
flat = t8[0] + t8[1]
print(flat)


# 20. Given (1, [2,3], 4), add 5 into the inner list → (1, [2,3,5], 4).
t9 = (1, [2, 3], 4)
t9[1].append(5)
print(t9)