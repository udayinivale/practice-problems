# #problem1
# s=input("enter a variable")
# if s[0].isalpha() or s.startswith ("_"):   
#     print(True)
# else:
#     print(False)

# #problem2
# n = int(input("Enter no of lines: "))
# for i in range(n-1, 0, -1):
#     print(" " * i + "$" * n)
 

#problem3
# s=input("enter a sentence").lower()
# words=s.split()
# words.sort()
# print(words[0])

#problem3
s=input("enter a sentence").lower()
words=s.split()
smallest=words[0]
for word in words:
    if word<smallest:
        smallest=word
print(smallest)
