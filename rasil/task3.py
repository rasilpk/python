#1)
d = {"name": "Nik", "age": 20}
print(d)

#2)
d = {"name": "Nik", "age": 20}
print(d["name"])

#3)
d = {"name": "Nik", "age": 20}
d["city"] = "Delhi"
print(d)

#4)
d = {"name": "Nik", "age": 20}
d["age"] 
print(d)
#5)
d = {"name": "Nik", "age": 20}
del d["age"]
print(d)

#6)
d = {"name": "Nik", "age": 20}
print("email" in d)

#7
d = {"name": "Nik", "age": 20}
print(list(d.keys()))

#8)
d = {"name": "Nik", "age": 20}
print(list(d.values()))

#9)
d = {"a": 1, "b": 2}
print(list(d.items()))

#10)
keys = ["name", "age"]
values = ["Nik", 20]
d = dict(zip(keys, values))
print(d)

#11)
d = {"a": 1, "b": 2, "c": 3}
print(len(d))

#12)
d1 = {"a": 1}
d2 = {"b": 2}
d1.update(d2)
print(d1)

#13)
d = {"a": 1, "b": 2}
d.clear()
print(d)

#14)
d = {"x": 10, "y": 20}
copy_d = d.copy()
print(copy_d)

#15)
d = {"name": "Nik", "age": 20}
print(d.get("salary"))

#16)
d = {"a": 1, "b": 2, "c": 3}
d.popitem()
print(d)

#17)
student = {"name": "Rahul", "marks": {"math": 90, "science": 85}}
print(student["marks"]["science"])

#18)
student = {"name": "Rahul", "marks": {"math": 90, "science": 85}}
student["marks"]["math"] = 95
print(student)

#19)
student = {"name": "Rahul", "marks": {"math": 90, "science": 85}}
student["marks"]["english"] = 88
print(student)

#20)
student = {"name": "Rahul", "marks": {"math": 90, "science": 85}}
del student["marks"]["science"]
print(student)