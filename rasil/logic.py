#1)
# s=int(input ("enter a number"))
# words={1:"one",2:"two",3:"three",4:"four",
#        5:"five",6:"six",7:"seven",8:"eight",9:"nine"}
# if 1<=s <=9:
#   print(words[s])
# else:
#   print("greater than 9")  

#2)

n=int(input("enter a number:"))
for i in range (1,n+1):
  if i %3==0 and i%5==0:
    print("fizzbuzz")
  elif i %  3==0:
    print("fizz")
  elif i %  5==0: 
    print("buzz")
  else:
    print(i)  