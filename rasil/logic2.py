# 1.Valid Parentheses
# You are given a string containing only ( and ). Determine whether the string is balanced. Example Inputs and Outputs:
# Input: "((()))" Output: True
# Input: "(()" Output: False


a= input("enter a string")
count = 0
for i in a:
        if i == '(':
            count += 1
        else: 
            count -= 1
        if count < 0:
        
    
         count == 0








# 2.Longest Word
# You are given a sentence. Find the longest word in the sentence. If multiple words havethesame length, return the first one. Example Inputs and Outputs:
# Input: "Python programming is very powerful" Output: "programming"