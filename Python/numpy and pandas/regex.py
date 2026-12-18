import re

# #extract no from text
# text = 'My contact no is 9876543210'
# res = re.findall(r'\d+',text)   #r-raw str, d+ - more than 1 digit
# print(res)

# text = 'python is powerful'
# print(re.findall('python',text))

# #understanding repeatation op
# text = 'a aa aaa aaaa b ab abb'
# print(re.findall(r'a*',text))   # mathches zero or more occurance 
# print(re.findall(r'a+',text))   # one or more
# print(re.findall(r'a?',text))   # zero or one

#character class
text = 'Python123 Java456 C++'
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]',text))

#Grouping and alteration
txt="I like Python and Java"

pattern=r"Python|Java|I"
print(re.findall(pattern,txt))

#Grouping example
txt="2025-12-16"

pattern=r"(\d{4})-(\d{2})-(\d{2})"
result=re.search(pattern,txt)

if result:
	print(result.group(0))
	print(result.group(1))
	print(result.group(2))
	print(result.group(3))

# word boudaries
text = 'cat scatter category cat'
print(re.findall(r'\bcat\b',text))  #matches only cat not scatter or category

# greedy and non greedy matching
