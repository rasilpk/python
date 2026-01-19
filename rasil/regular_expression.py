import re
text = "Hello world"
print(re.search(r"world", text))

text = "Hello world"
print(re.match(r"Hello", text))
# <re.Match object> → Found "Hello"
print(re.match(r"world", text))
# None → "world" not at start

text = "I have 2 apples and 5 oranges."
print(re.findall(r"\d+", text))
# ['2', '5']
text = "The price is 45 dollars, 30 cents, and 50 rupees."
print(re.findall(r"\d+", text))

text = "I have 2 apples and 5 oranges."
for match in re.finditer(r"\d+", text):
 print(match.group(), "at", match.start())

 ext = "Hello 123, welcome 456!"
print(re.sub(r"\d+", "number", text)) 


text = "apple, orange; banana, grape"
print(re.split(r"[;,]", text)) 


