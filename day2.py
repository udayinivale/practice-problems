#Sequence of instructions
n=int(input("enter a number:"))
sum=n+10
result=sum*2
result1=result-5
result2=result1/3
print(result2)
#type conversions
x=int("25")
y=int(4.5)
z=10
print(x+z)
print(x*2)
print(y+z)
#logical operators+conditions
id=input("do you have an ID?").lower()
age=int(input("enter your age?"))
if id=="yes" and age>=18:
     print("allowed")
else:
     print("not allowed")
    
#logical operators
a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
if a>b and b>c or a==c:
     print(True)
else:
     print(False)
#loops
n=int(input("enter a number:"))
for i in range(1,n+1):
  if i%3==0 and i%5==0:
      print(i)
#loops+arithmetic
n=int(input("enter a number:"))
sum=0
for i in range(1,n+1):
   if i%2==0:
      sum+=i
print(sum)
#loops+conditions
number=input("enter a number")
count=0
for num in number:
    if int(num)%2==0:
        count+=1
print(count)
#8.string methods
sentence=input()
words=sentence.split()
count=(len(words))
print(count)
print(sentence.lower().replace("easy","powerful"))
#string comparision
a="banana apple mango cherry"
words=a.split()
lowest=a[0]
for word in words:
    if word<lowest:
        lowest=word
print(lowest)    
#string methods+loops
a=input()
vc=0
cc=0
dc=0
for i in a:
    if i in "aeiouAEIOU" :
        vc+=1
    elif 48 <= ord(i) <= 57:
    #elif i.is digit()
        dc+=1
    else:
        cc+=1 
print("vowel count=",vc)
print("consonant count=",cc)
print("digit count=",dc)
#loop control
sum = 0
while True:
    n = int(input("Enter a number: "))
    if n == 0:
        break
    sum += n
print(sum)
#loop control-continue
n=int(input("enter a number"))
for i in range(1,n):
    if(i%3==0):continue
    print(i)
#lits
numbers = [12, 5, 8, 21, 4, 15, 10]
largest = numbers[0]
smallest = numbers[0]
total = 0
for i in numbers:
    if i > largest:
        largest = i
    if i < smallest:
        smallest = i
    total += i
print("Largest:", largest)
print("Smallest:", smallest)
print("Sum:", total)
#list+loop
result=[]
a=[4,15,8,21,3,17]
for i in a:
    if i>10:
        result+=[i]
print(result)
#lists+conditions
numbers = [1, 2, 3, 2, 4, 1, 2, 5]
repeated = 0
checked = []
for i in numbers:
    if i not in checked:
        count = 0
        for j in numbers:
            if i == j:
                count += 1
        if count > 1:
            repeated += 1
        checked.append(i)
print(repeated)
#list methods
students = ["rahul", "aman", "priya", "neha"]
# Add karan at last
students.append("karan")
# Add sneha at index 2
students.insert(2, "sneha")
# Remove aman
students.remove("aman")
# Sort the list
students.sort()
# Reverse the list
students.reverse()
print(students)
#nested lists
numbers=[
    [1,2,3]
    [4,5,6]
    [7,8,9]
]
total=0
for row in numbers:
    for num in row:
        total+=num
print(total)
#lists+strings
words = ["apple", "banana", "kiwi", "orange", "grape"]
new_list = []
for word in words:
    if len(word) > 5:
        new_list.append(word)
print(new_list)
#combined question
sentence = "Python is easy and Python is powerful"
words = sentence.split()
count = 0
for word in words:
    if word == "Python":
        count += 1
print(count)
#combined challenge
numbers = [10, 25, 30, 45, 50, 75, 90, 100]
new_list = []
for num in numbers:
    if num > 30 and num % 5 == 0 and num != 75:
        new_list.append(num)
print(new_list)