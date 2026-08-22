#1st problem
a=[1,3,6,7.2]
a.append(8)
print(a)

#2nd problem
a=["uday","nandu","vinnu","amul"]
a.insert(2,"mani")
print(a)

#3rd problem
a=[10,20,30,20,40,20]
a.remove(20)
print(a)

#4th problem
a=[5,2,8,1,9]
a.sort()
b=sorted(a,reverse=True)
print(a)
print(b)

#5th problem
a=[10,20,30,40,50]
b=a.pop()
print(b)

#6th problem
a=[1,2,2,3,2,4]
print(a.count(2))

#7th problem
a=["apple","banana","mango","orange"]
print(a.index("mango"))

#8th problem
a=[1,2,5,7,3.2]
b=[1,5,7,9]
a.extend(b)
print(a)

#9th problem
a=(10,20,10,30,10,40)
print(a.count(10))

#10th problem
a=("python","c++","java","javascript")
print(a.index("c++"))

#sets
#problem1
a = {10, 20, 30, 40, 50}
a.add(60)
print(a)

#problem2
a={10,20,30,40}
a.remove(30)
print(a)

#problem3
a={1,2,3}
b={3,4,5}
print("union:",a|b)

#problem4
a={1,2,3,4}
b={3,4,5,6}
print("interscetion:",a&b)

#problem5
a={1,2,3,4}
b={3,4,5}
print("difference:",a-b)

#problem6
a={1,2,3}
b={2,3,4}
print("symmetric diff:",a^b)

#problem7
a={1,2,4,3,5,3,6,3}
print(a)

#problem8
a = {10,20,30}
b = {30,40}
print(not a.isdisjoint(b))

#problem9
a={1,3,4,2,5,6}
print(a.clear())

#problem10
a={10,20,30,40}
print(20 in a)

#dictonary
#problem1
a={'name':'uday','age':'22','marks':'75'}
print(a)

#problem2
dict_a={'name':'rahul','age':'20'}
dict_a["city"]="goa"  #adding new element
print(dict_a)

#problem3
dict_a={'name':'rahul','age':'20'}
dict_a["age"]=25  
print(dict_a)

#problem4
dict_a={'name': 'rahul', 'age': '20', 'city': 'goa'}
dict_a.pop('city')
print(dict_a)

#problem5
student = {
    "name": "Rahul",
    "age": 20,
    "city": "Hyderabad"
}
if "city" in student:
    print("city exists")
else:
    print("city doent exist")

#problem6
a={"apple":50,"banana":30,"mango":40}
print(a.keys())

#problem7
a={"apple":50,"banana":30,"mango":40}
print(a.values())

#problem8
a={"apple":50,"banana":30,"mango":40}
print(a.items())

#problem9
dict_a={"a":10,"b":20,"c":30}
sum=0
for value in dict_a.values():
    sum=sum+value
print(sum)

#problem10
students={"uday":74,"vinnu":97,"nandu":82}
highest=0
for marks in students.values():
    if marks > highest:
        highest = marks
print(highest)

#pythonpracticeproblems
#basics and input/output
#1
a=int(input("enter a number:"))
b=int(input("enter a number:"))
sum=a+b
print(sum)
#2
a=input("enter your name:")
b=int(input("enter your age:"))
print(f"Hello {a},you are {b} years old.")
#3
num=int(input("enter a number:"))
if num>0:
    print("positive")
elif num<0:
    print("negative")
else:
    print("zero")
#4
a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
if a>b and a>c:
    print(a)
elif b>a and b>c:
    print(b)
else:
    print(c)


#strings
#5
word=input("enter a word:")
count=0
for ch in word:
    if ch in "aeiouAEIOU":
        count+=1
print(count)
#6
text = input("Enter a string: ")
reverse = ""
i = len(text) - 1
while i >= 0:
    reverse = reverse + text[i]
    i = i - 1
print(reverse)
#7
text=input("enter a string:")
rev=""
i=len(text)-1
while i>=0:
    rev=rev+text[i]
    i=i-1
if rev==text:
    print("palindrome")
else:
     print("not a palindrome")
#8
sentence = input("Enter a sentence: ")
words = sentence.split()
longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print("Longest word:", longest)


#conditional statements
#9
for i in range(1,101):
    if i%3==0 and i%5==0:
      print(i)
#10
n=int(input("enter a number:"))
for i in range(1,11):
 print(f"{n}x{i}={n*i}")
#11
num = int(input("Enter a number: "))
sum = 0
while num > 0:
    digit = num % 10
    sum = sum + digit
    num = num // 10
print(sum)
#12
num = int(input("Enter a number: "))
if num < 2:
    print("Not a prime number")
else:
    prime = True
    for i in range(2, num):
        if num % i == 0:
            prime = False
            break
    if prime:
        print("Prime number")
    else:
        print("Not a prime number")
#13
n =int(input("enter a number:"))
for i in range(1, n + 1):
    print("*" * i, end=" ")
    print()

#lists
#14
numbers = [10, 25, 5, 40, 15]
greatest = numbers[0]
smallest = numbers[0]
for num in numbers:
    if num > greatest:
        greatest = num
    if num < smallest:
        smallest = num
print("Greatest:", greatest)
print("Smallest:", smallest)
#15
list_a=[1,3,6,8,5,9]
list_b=[]
for i in list_a:
    if i%2==0:
        list_b.append(i)
print(list_b)
#16
a = [10, 20, 10, 30, 20, 40, 30]
b = []
for i in a:
    if i not in b:
        b.append(i)
print(b)
#17
a = [10, 20, 30, 40, 50]
largest = a[0]
second = a[0]
for i in a:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i
print("Largest:", largest)
print("Second largest:", second)
#18
numbers = (10, 20, 5, 30, 15)
total = 0
largest = numbers[0]
smallest = numbers[0]
for i in numbers:
    total = total + i
    if i > largest:
        largest = i
    if i < smallest:
        smallest = i
print("Sum:", total)
print("Maximum:", largest)
print("Minimum:", smallest)

#19
numbers = (10, 20, 10, 30, 10, 40, 20)
count_10 = 0
count_20 = 0
for i in numbers:
    if i == 10:
        count_10 += 1
    if i == 20:
        count_20 += 1
print("10 occurs:", count_10)
print("20 occurs:", count_20)

#20
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print("Union:", set_a | set_b)
print("Intersection:", set_a & set_b)
print("Difference:", set_a - set_b)

#21
numbers = [1, 2, 3, 2, 4, 1, 5, 3]
seen = set()
duplicates = set()
for i in numbers:
    if i in seen:
        duplicates.add(i)
    else:
        seen.add(i)
print(duplicates)

#22
students_a = {"Rahul", "Priya", "Amit", "Sneha"}
students_b = {"Priya", "Karan", "Sneha", "Ravi"}
common = students_a & students_b
print(common)

#23
students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 95,
    "Karan": 88
}
highest = 0
student_name = ""
for name in students:
    if students[name] > highest:
        highest = students[name]
        student_name = name
print("Student:", student_name)
print("Marks:", highest)

#24
students = {
    "Rahul": 85,
    "Priya": 92,
    "Amit": 78,
    "Sneha": 95,
    "Karan": 88
}
total = 0
count = 0
for name in students:
    total = total + students[name]
    count = count + 1
average = total / count
print("Average:", average)

#25
sentence = input("Enter a sentence: ")
words = sentence.split()
frequency = {}
for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
print(frequency)

#26
dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}
combined = {}
for key in dict1:
    combined[key] = dict1[key]
for key in dict2:
    combined[key] = dict2[key]
print(combined)

#27
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(is_prime(7))
print(is_prime(10))

#28
def find_largest(numbers):
    largest = numbers[0]
    for i in numbers:
        if i > largest:
            largest = i
    return largest
numbers = [10, 25, 8, 40, 15]
print(find_largest(numbers))

#29
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(5))

#30
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)
print(sum_numbers(5))