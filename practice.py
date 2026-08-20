
s=input("enter a variable")
if s[0].isalpha() or s.startswith ("_"):   
    print(True)
else:
    print(False)


n = int(input("Enter no of lines: "))
for i in range(n-1, 0, -1):
    print(" " * i + "$" * n)
        