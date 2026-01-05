#list

#1)

a=[1,2,3]
a.append(4)
print(a)

#2)

b=[10,20,30]
b.remove(20)
print(b)

#3)

c=[5,3,9,1]
c.sort()
print(c)

#4)

d=[1,2,3,4,5]
part=d[1:4]
print(part)

#5)

e=[1,2,3,4]
rev=e[::-1]
print(rev)

#6)

f=[1,2]
g=[3,4]
i=f+g
print(i)

#7)

j=[7,8]
k=j*2
print(k)

#8)

l=[1,2,3,4]
print(3 in l)

#9)

m=[1,2,2,3,2]
print(m.count(2))

#10)

n=["a","b","c","c"]
n.pop()
print(n)

#11)

lst = ["a", "b", "c"]
lst.insert(1, "x")
print(lst)

lst = [10, 20, 30, 40]
lst[2] = 99
print(lst)

print(list(range(5)))

lst = [1, 2, 3, 4, 5, 6]
print(lst[1::2])

lst = [1, 2, 3]
lst.clear()
print(lst)

lst = [4, 5, 6]
copy_lst = lst[:]
print(copy_lst)

lst = [1, 2, 3]
nested = [lst]
print(nested)

lst = [1, 3]
lst.extend([4, 5])
print(lst)

lst = ["hello"] * 3
print(lst)

lst = [10, 20, 30, 40]
lst.pop(2)
print(lst)