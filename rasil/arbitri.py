# def abc(*args):
#     return (args)
# result=abc(9,8,65,65)
# print(result)

def my_function(*args):
  total = 0
  for num in args:
    total += num
  return total

print(my_function(1, 2, 3))
print(my_function(48,67,68,78))
    