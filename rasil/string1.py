# def greet(name):
#     print("hello")

# greet("def")    

# def greet(name):
#     print(f"hello {name}")
# greet("jabbar")    
# greet("ali") 
# greet("razil") 


# def greet(name,age):    ##position argument
#     print(f"hello my name {name}age is {age}")
# greet("rasil",21)


# def greet(name="rasil",age="21"):         #default
#     print(f"hello my name {name} age is {age}")
# greet()



# def greet(name,age):    #keyword
#     print(f"hello my name {name} age is {age}")
# greet(name="rasil",age=21)


# def greet():
#     # print("hello my name {name}")
#     """this is docstring"""
# print(greet.__doc__)


#lambda function


# numbers = [1, 2, 3, 4, 5]
# doubled = list(map(lambda x: x * 2, numbers))
# print(doubled)

# x = lambda a, b : a * b
# print(x(5, 6))


# numbers = [1, 2, 3, 4, 5]
# doubled = list(map(lambda x: x ** 2, numbers))
# print(doubled) 

#filter

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
# print(odd_numbers)


# numbers=[x for x in range(1,21) if x% 2!=0]
# print(numbers)
