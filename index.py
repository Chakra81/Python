# This is a single-line comment
#print("Hello, World!") #hello world comment

# name="Raju" #variable is a name that refers to a value
# age=20
# student_name="ravi"
# print(name)
# print(age)
# x=10
# x=20
# print(x==20)
# x=10
# x=20
# print(id(x))

# x=10
# y=20
# print(x+y)

# print(10+20)
# print(2*3)
# print(10-5)

# name="Raju"
# age="20"
# print(name)

# student=True
# working=False
# print(student)
 

# name=["Raju","Ravi","Ramesh"]
# print(type(name))

# student={"name":"Raju","age":20}
# print(student["age"])

# students=("ravi","raju","ramesh")
# print(type(students))

# set={10,20,30,40,10,20}
# print(set)

# fruits = {"apple", "banana", "mango"}
# fruits.add("orange")
# fruits.remove("banana")
# print(fruits)

# student = {"name": "Ravi","age": 20,"marks": 85 ,"name1":"Ravi"}
# student["marks"] = 90
# student["age"] = 21
# print(student)


# print("Hello world") #This is my first python code
# x=10.1
# print(x)

# name="Seetha"
# y="20"
# print(name)

# students=("raju","ravi","ramu")

# students(1)="Ramesh"
# students.append("Rani")
# print(students)
# numbers=(10,20,30,10,20)
# print(numbers)
# set={10,20,30,10,20}
# print(set)
# dict={"name":"Raju","age":20, "marks":85}
# print(dict)


#Arithmetic Operators
# a=10
# b=3
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)

#Relational (Comparison) Operators
# a=10
# b=5
# print(a==b)
# print(a!=b)
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)

#Assignment Operators
# x=10
# print(x)
# x+=5 # x=x+5
# print(x)
# x-=5 # x=x-5
# print(x)
# x*=5 # x=x*5
# print(x)

#logical operators
# age=22
# print(age<18 and age<60)
# print(age>18 or age>60)
# print(not age>18)

#identity operators
# a=[1,2,3]
# b=a
# c=[1,2,3]
# print(a is b)
# print(a is c)
# print(a == c)


#Membership Operators
# fruits = ["apple", "banana", "mango"]
# print("apple" in fruits)
# print("grapes" in fruits)
# print("grapes" not in fruits)



# And operator:

# True=True and True
# False=False and False
# False=True and False
# False=False and True

# Or operator:
# True=True or True
# True=False or True
# True=True or True
# False=False or False

# not True=False
# not False=True


# rain = False
# if rain:
#     print("Take an umbrella")
    
# marks = 20
# if marks >= 35:
#     print("Pass")
# else:
#     print("Fail")

# marks = 85
# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 50:
#     print("Grade C")
# else:
#     print("Fail")

# username = "admin"
# password = "1234"

# if username == "admin":
#     if password == "12345":
#         print("Login successful")
#     else:
#         print("Incorrect password")
# else:
#     print("Incorrect username")


# a = int(input("Enter a value: "))
# b = int(input("Enter b value: "))
# c = int(input("Enter c value: "))

# if a > b and a > c:
#     print("a is big")

# if b > a and b > c:
#     print("b is big")

# if c:
#     print("c is big")


# a = int(input("Enter a value: "))
# b = int(input("Enter b value: "))
# c = int(input("Enter c value: "))

# if a > b and a > c:
#     print("a is big")
# elif b > c:
#     print("b is big")
# else:
#     print("c is big")


# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("The given number is Even")
# else:
#     print("The given number is Odd")


# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote !!")
# else:
#     print("Sorry! You have to wait !!")


# user = "ram"
# passs = "Ram@123"

# user_name = input("Enter the User Name: ")
# password = input("Enter the Password: ")

# if user == user_name or passs == password:
#     print("Success")
# else:
#     print("Try again")


# '''
# A company gives a 5% bonus to male employees 
# and 10% to female employees.
# If salary < 15000, an extra 3% bonus is added.
# '''

# salary = int(input("Enter the salary: "))
# gender = input("Enter your gender (m/f): ")

# if gender == "m":
#     bonus = 0.05 * salary
# else:
#     bonus = 0.10 * salary

# if salary <= 15000:
#     bonus = bonus + 0.03 * salary

# salary = salary + bonus

# print("Salary after bonus:", salary)


# a = int(input("Enter A value: "))
# b = int(input("Enter B value: "))

# print("Press the following:")
# print("+ to add\n- to sub\n* to mul\n/ to div")

# choice = input("Enter your choice: ")

# if choice == '+':
#     print("Result:", a + b)
# elif choice == '-':
#     print("Result:", a - b)
# elif choice == '*':
#     print("Result:", a * b)
# elif choice == '/':
#     print("Result:", a / b)
# else:
#     print("Please select a valid operation.")

# marks = 20
# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 50:
#     print("Grade C")
# else:
#     print("Fail")

# username = "admin"
# password = "1234"

# if username == "admin":
#     if password == "12345":
#         print("Login successful")
#     else:
#         print("Incorrect password")
# else:
# #     print("Incorrect username")

# # x=10
# # y=20
# # sum=x+y
# # print(sum)


# x = ["apple", "banana"]
# y = ["apple", "banana"]
# z = x

# print(x is z)
# # returns True because z is the same object as x

# print(x is y)
# # returns False because x and y are different objects in memory, even though they look identical

# print(x == y)
# # demonstrates the difference between "is" and "==":
# # returns True because x and y have equal content

# num = int(input("Enter a value (-1 to stop): "))
# pn = 0
# nn = 0
# zn = 0

# while num != -1:
#     if num > 0:
#         pn += 1
#     elif num < 0:
#         nn += 1
#     else:
#         zn += 1
#     num = int(input("Enter a value (-1 to stop): "))

# print("Number of positives:", pn)
# print("Number of negatives:", nn)
# print("Number of zeros:", zn)

# x = [1, 2]
# y = [4, 5]
# i = 0
# while i < len(x):
#     j = 0
#     while j < len(y):
#         print(x[i], y[j])
#         j += 1
#     i += 1

# num = int(input("Enter a value (-1 to stop): "))
# pn = 0
# nn = 0
# zn = 0

# while num != -1:
#     if num > 0:
#         pn += 1
#     elif num < 0:
#         nn += 1
#     else:
#         zn += 1
#     num = int(input("Enter a value (-1 to stop): "))

# print("Number of positives:", pn)
# print("Number of negatives:", nn)
# print("Number of zeros:", zn)



# s1 = "Welcome to Python"
# print(s1[3])   # c
# print(s1[7])   # o
# print(s1[-1])  # n


# s1 = "welcometopython"
# print(s1.startswith("welcome"))   # True
# print(s1.endswith("python"))      # False
# print(s1.isalpha())               # False (spaces exist)
# print("Welcometopython".isalpha())# True
# print("1hellO".islower())         # True
# print("HELLo".isupper())          # True
# print("Hello world".istitle())    # True


# s = "welcome to python"
# print(s.upper())
# print(s.lower())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())


# s1 = "Hello World"
# print(len(s1))         # 11
# print(s1.count('o'))   # 2
# print(s1.count('o',9))# 1 (from index 6 onwards)
# s1 = "Hello World"
# b = s1.replace("World", "Rk")
# print(s1)   # Hello World (unchanged)
# print(b)    # Hello Rk


# s1 = "Hello World"
# print(s1.split())      # ['Hello', 'World']
# print(s1.split('l'))   # ['Hell', ' W', 'rld']

# s1 = "Hello World"
# print('#'.join(s1))               # H*e*l*l*o* *W*o*r*l*d

# words = ["Hello", "World"]
# print('*'.join(words))            # Hello*World

# tuple_words = ("Hello", "World")
# print('.'.join(tuple_words))      # Hello.World


# s1 = "  Rama  "
# print(len(s1))          
# print(len(s1.rstrip()))  
# print(s1.strip())       


# s1 = "Rama"
# print(s1.zfill(8))   # 0000Rama


# s1 = "Rama"
# print(s1.rjust(10))          # "    Rama"
# print(s1.rjust(8, "*"))     # "****Rama"
# print(s1.ljust(8, "*"))     # "Rama****"


# s1 = "Rama"
# for i in enumerate(s1):
#     print(i)

# T6 = (input("Enter tuple elements: "))  # Example: [10, 20, 30]
# print(type(T6))
# print(T6)

# names = ["John", "David", "James", "Jonathan"]

# # For-each style
# for name in names:
#     print(name)

# # Using index via range()
# for i in range(len(names)):
#     print(names[i])

# # While loop traversal
# i = 0
# while i < len(names):
#     print(names[i])
#     i += 1

# lst = [10, 20, 30]
# n = len(lst)
# for i in range(n):
#     print(f"{lst[i]} is present at index {i}/{i-n}")


# lst = [1, 2, 3, 4, 5,6, 7]

# # Indexing (0-based)
# print(lst[0])   # 1
# print(lst[3])   # 4
# print(lst[-1])  # last element -> 7

# # Slicing
# print(lst[0:])   # 6 elements 0..5
# print(lst[:])      # full copy
# print(lst[:5])    # elements 2..4
# print(lst[1:6:2])  # step slicing: indices 1,3,5
# print(lst[-3:])    # last 3 elements
# print(lst[:-1])    # all except last
# print(lst[-3:-1])  # slice from -3 up to -2

# names = ["John", "David", "James", "Jonathan"]

# # For-each style
# for name in names:
#     print(name)

# # Using index via range()
# for i in range(len(names)):
#     print(names[i])

# # While loop traversal
# i = 0
# while i < len(names):
#     print(names[i])
#     i += 1

# L = [1, 2, 3, 4, 10, 20, 30]
# L.insert(2, 24)      # insert 24 at index 3
# # L.insert(100, 84)    # index > len -> appends at end
# # L.insert(-100, 88)   # index <-len treated as start

# # Insert multiple elements at an index:
# # use slice assignment or extend with a slice
# L[3:3] = [100, 200]  # inserts before index 3
# print(L)

# lst = [1, 2, 3]

# # append - adds one element at the end
# lst.append(4)  # [1,2,3,4]

# # extend - merges another iterable
# lst.extend([5, 6])  # [1,2,3,4,5,6]

# # pop - remove and return by index (default last)
# last = lst.pop()    # last element
# third = lst.pop(2)  # element at index 2

# # remove - remove by value (first occurrence)
# lst.remove(2)

# # # index - returns index of first occurrence
# idx = lst.index(3)

# # count - number of occurrences
# cnt = lst.count(10)

# # clear - empties the list
# lst.clear()

# # copy - shallow copy of the list
# l_copy = lst.copy()

# # sort - in-place sort
# lst = [8, 2, 3, 5, 8, 9]
# lst.sort()               # ascending
# lst.sort(reverse=True)   # descending

# # reverse - in-place reverse
# lst.reverse()

# # sum, len, min, max
# # total = sum([1, 2, 3])
# # length = len(lst)
# minimum = min([10, 30, 4])
# maximum = max([10, 30, 4])
# print(lst)

# a=100
# b="100"
# print(a)
# print(b)
# print(type(a))
# print(type(b))

# print(100+50)
# print("100"+"50")

# s1 = "welcometopython"
# print(s1.startswith("welcome"))   # True
# print(s1.endswith("python"))      # False
# print(s1.isalpha())               # False (spaces exist)
# print("Welcometopython".isalpha())# True
# print("1hello".islower())         # True
# print("HELLO".isupper())          # True
# print("Hello World".istitle())    # True


# s = "Welcome to python"
# print(s.upper())
# print(s.lower())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())


# s1 = "Rama"
# for i in enumerate(s1):
#     print(i)



# lst = [1, 2, 3]

# # # append - adds one element at the end
# # lst.append(4)  # [1,2,3,4]

# # # extend - merges another iterable
# # lst.extend([5, 6])  # [1,2,3,4,5,6]

# # # pop - remove and return by index (default last)
# # last = lst.pop()    # last element
# # third = lst.pop(2)  # element at index 2

# # # remove - remove by value (first occurrence)
# # lst.remove(2)


# # # # index - returns index of first occurrence
# # # idx = lst.index(2)

# # # # count - number of occurrences
# # cnt = lst.count(1)
# # print(cnt)
# # # # clear - empties the list
# # # lst.clear()

# # copy - shallow copy of the list
# # l_copy = lst.copy()
# # print(1_copy)

# # # sort - in-place sort
# # lst = [8, 2, 3, 5, 8, 9]
# # lst.sort()               # ascending
# # lst.sort(reverse=True)   # descending
# # print(lst)

# # # reverse - in-place reverse
# # lst.reverse()
# # print(lst)
# sum, len, min, max
# total = sum([1, 2, 3])
# length = len(lst)
# minimum = min([10, 30, 4])
# maximum = max([10, 30, 4])
# print(total)
# print(length)
# print(minimum)
# print(maximum)

# lst = [10, 20, 30, 40, 50, 10, 20, 30, 40]

# # Using while
# i = 0
# count = 0
# search = 10
# while i < len(lst):
#     if lst[i] == search:
#         print(f"The value {search} is present at index {i}")
#         count += 1
#     i += 1
# print(f"{search} is present {count} times")

# # Using for to collect all indices
# indices = []
# for i in range(len(lst)):
#     if lst[i] == search:
#         indices.append(i)
# print(f"All indices of {search}: {indices}")

# Build a list with n integers from user (safe approach)
# n = int(input("Enter the number of elements: "))
# lst = []
# for k in range(n):
#     ele = int(input(f"Enter element {k}: "))
#     lst.append(ele)
# print(lst)

# # Create a list of 20 zeros
# zeros = [0] * 20
# print(zeros)



# L1 = [20, 30, 40]
# S1 = ['Ram', 'Priyanka', 40]
# C1 = L1 + S1         # concatenation
# Rep = L1 * 5         # repetition
# print(C1)
# print(Rep)


# L1 = [10, 20, 30, 40, 50, 60]
# choice = int(input("Enter your Lucky Number: "))
# while True:
#     if choice in L1:
#         print("Yes, your number is present")
#         break
#     else:
#         print("The number is not present")
#         choice = int(input("Enter your Lucky Number: "))

# Manual reverse using while (index based)
# lst = [10, 20, 40, 50, 60]
# n = len(lst) - 1
# while n >= 0:
#     print(lst[n])
#     n -= 1

# # Using sort(reverse=True)
# lst.sort(reverse=True)
# for i in lst:
#     print(i)

# l = [10, 20, 30, 40, [41, 42, 43], 50, 60]
# print(l[2])     # 30
# print(l[4][1])  # 42

# Matrix example
# x = ('apple', 'banana', 'cherry')
# print(list(enumerate(x)))   # [(0,'apple'), (1,'banana'), (2,'cherry')]

# # # Common usage in loops
# l1 = [10,20,30,40]
# for i, v in enumerate(l1):
#     print(i, v)


# T = (input("Enter tuple elements: "))  # Example: (10, 20, 30)
# print(type(T))
# print(T)

# T8 = (40, {"name": "Ram"}, (10, 20, 30))
# T9 = 40, {"name": "Ram"}, "Raj", 50  # Tuple without parentheses also valid
# print(type(T8))
# print(T8)
# # print(T9)

# a = "Welcome to Python world"
# T1 = (a)
# print(type(T1))
# print(a)


# my_tuple = ('p', 'e', 'r', 'm', 'i', 't')
# print(my_tuple[0])   # 'p'
# print(my_tuple[-4])   # 't'

# my_tuple = (4, 2, 3, [6, 5])
# my_tuple[3][0] = 9   # Allowed: list element inside tuple can change
# print(my_tuple)      # (4, 2, 3, [9, 5])

# my_tuple[2] = 4 

# x = ("apple", "banana", "cherry",10,40)
# y = list(x)
# y[3] = 50
# x = tuple(y)
# print(x)

# thistuple = ("apple", "banana", "cherry")
# y = list(thistuple)
# y.append("orange")
# thistuple = tuple(y)
# print(thistuple)

# print((1, 2, 3) + (4, 5, 6))     # (1, 2, 3, 4, 5, 6)
# print(("Repeat") * 3)           # ('Repeat', 'Repeat', 'Repeat')


# t = (10, 20, 30, 40, 50)

# print(t)

# t = (10, 20, 30, 40, 50)
# i = 0
# while i < len(t):
#     print(t[i])
#     i += 1

# t1 = (50, 60, 70, 80)
# t2 = (50, 60, 76, 80)
# print(t1 == t2)  # False
# print(t1 < t2)   # True

# seq = [50, 60, 70, 80]
# result = tuple(seq)
# print(result)


# a = 10
# b = 20
# c = 30
# d = 40
# e = "ram"
# pack = a, b, c, d, e
# print(pack)
# print(type(pack))


# pack = ("Ram", 10, 20, 30, 40)
# a, b, c, d = pack
# print(a, b, c, d)

# t = tuple(i for i in range(5))
# print(t)
# # Output: (0, 1, 2, 3, 4)

# # Empty list
# L1 = []

# # Literal creation
# L2 = ["John", 102, "USA", 10, "20"]

# # Using the list() constructor
# L3 = list([1, "Ram"])

# # Using range()
# L4 = list(range(0, 11))  # [0,1,2,...,10]

# # List can hold complex types
# L5 = [40, {"name": "Ram"}, list((10, 20, 30))]
# print(L5)

# T6 = (input("Enter tuple elements: "))  # Example: [10, 20, 30]
# print(type(T6))
# print(T6)

# lst = [1, 2, 3, 4, 5, 6, 7]

# # Indexing (0-based)
# print(lst[0])   # 1
# print(lst[3])   # 4
# print(lst[-1])  # last element -> 7

# # Slicing
# print(lst[0:6])   # elements 0..5
# print(lst[:])      # full copy
# print(lst[2:5])    # elements 2..4
# print(lst[1:6:2])  # step slicing: indices 1,3,5
# print(lst[-3:])    # last 3 elements
# print(lst[:-1])    # all except last
# print(lst[-3:-1])  # slice from -3 up to -2

# names = ["John", "David", "James", "Jonathan"]

# # For-each style
# for name in names:
#     print(name)

# # Using index via range()
# for i in range(len(names)):
#     print(names[i])

# # While loop traversal
# i = 0
# while i < len(names):
#     print(names[i])
#     i += 1

# lst = [10, 20, 30]
# n = len(lst)
# for i in range(n):
#     print(f"{lst[i]} is present at index {i}/{i-n}")


# lst = [30, 40, 50, "Ram", 1, "Gopal", 80]
# for i in range(len(lst)):
    
#         print(lst[i])   # prints element at index 2

# s = {}
# print(s)
# print(type(s))  # Creates a dictionary, not a set!

# # Correct way to create an empty set
# s = set()
# print(s)
# print(type(s))

# s = [30, "Ram", 65.4, True]
# print(s)
# l1 = [10, 20, 30, 40, 50]
# s1 = set(l1)
# print(l1)

# T6 = (input("Enter set elements: "))   # Example: {10, 20, 30}
# print(type(T6))
# print(T6)

# s = {10, 20, 30, 40, 50}
# print(30 in s)
# print(60 not in s)

# my_set = {1, 3}
# my_set.add(2)
# print(my_set)

# my_set = {2,5,9, 3}
# my_set.update((2, 4, 4))
# print(my_set)

# my_set.update([4, 5], {1, 6, 8}, (9, 10))
# print(my_set)


# s = {10, 20, 30, 40, 50}
# s.remove(80)
# print(s)

# # s.remove(80) → KeyError

# s = {10, 20, 30, 40, 50}
# s.discard(70)   # No error
# print(s)

# s = {50, 20, 30, 40,80,90}
# removed = s.pop()
# print("Removed:", removed)
# # print(s)
# s1 = {10, 20, 30, 40, 50}
# s1.clear()
# print(s1)

# s1 = {10, 20, 30, 40, 50}
# s2 = s1.copy()
# print(s1, s2)
# print(id(s1), id(s2))


# s1 = {10, 20, 30, 40}
# s2 = {10, 50, 60}

# print(s1.union(s2))              # {10, 20, 30, 40, 50, 60}
# print(s1.intersection(s2))       # {10}
# print(s1.difference(s2))         # {20, 30, 40}
# print(s1.symmetric_difference(s2))  # {20, 30, 40, 50, 60}

# A = {1, 2, 3, 4, 5, 6, 7, 8}
# B = {2, 3, 4}

# print(B.issubset(A))   # True
# print(B.issuperset(A)) # True

# A = {1, 2, 3}
# B = {4, 5}
# print(A.isdisjoint(B)) # True

# s = set()
# for i in range(11):   
#     print(s)

# s = {i for i in range(11)}
# print(s)

# s = {i*2 for i in range(11)}
# print(s)

# l = [10, 20, 30]
# s = {i*i for i in l}
# print(s)

# # Divisible by 4
# s = {i for i in range(20, 41) if i % 4 == 0}
# print(s)

# names = ["Rama", "Banti", "Chanti"]
# s = {i for i in names}
# print(s)

# s = {i[0] for i in names}
# print(s)

# s = {i.upper() for i in names}
# print(s)

# names = ["Raj", "Rama", "Raghu"]
# s = {i if i != 'Raj' else 'Ram' for i in names}
# print(s)

# s = {10, 20, 30, 40}
# fs = frozenset(s)
# print(fs)
# print(type(fs))


# s1 = {10, 20, 30, 40}
# s2 = {50, "Rama"}
# s3 = {*s1, *s2}
# print(s3)

# names = ["John", "David", "James", "Jonathan"]

# # For-each style
# for name in names:
#     print(name)

# # Using index via range()
# for i in range(len(names)):
#     print(names[i])

# # While loop traversal
# i = 0
# while i < len(names):
#     print(names[i])
#     i += 1


# lst = [10, 20, 30]
# n = len(lst)
# for i in range(n):
#     print(f"{lst[i]} is present at index {i}/{i-n}")


# L = [1, 2, 3, 4, 10, 20, 30]

# # Single element assignment
# L[2] = 30       # replace index 2
# L[2:4] = [50, 40]  # slice assignment (replace slice)
# print(L)

# # Build a list with n integers from user (safe approach)
# n = int(input("Enter the number of elements: "))
# lst = []
# for k in range(n):
#     ele = int(input(f"Enter element {k}: "))
#     lst.append(ele)
# print(lst)

# # Create a list of 20 zeros
# zeros = [0] * 20
# print(zeros)


# L1 = [10, 20, 30, 40, 50, 60]
# choice = int(input("Enter your Lucky Number: "))
# while True:
#     if choice in L1:
#         print("Yes, your number is present")
#     else:
#         print("The number is not present")
#         choice = int(input("Enter your Lucky Number: "))


# lst = [50, 30, 10, 40, 20]
# for i in range(len(lst)):
#     for j in range(i + 1, len(lst)):
#         if lst[i] > lst[j]:
#             lst[i], lst[j] = lst[j], lst[i]
#     # optional: print intermediate step to show progress
# print("Final List is:", lst)



# l = [10, 20, 30, 40, [41, 42, 43], 50, 60]
# print(l[2])     # 30
# print(l[4][1])  # 42

# # Matrix example
# m = [[10,20,30],[40,50,60],[70,80,90]]
# print(m[0])      # row 0
# print(m[0][2])   # element at row 0, col 2
# for row in m:
#     print(row)

# my_set = {1, 3}
# my_set.update([2, 3, 4])
# print(my_set)

# my_set = {2,3,1,50}
# my_set.update([ 4])
# print(my_set)

# my_set.update([4, 75], {88,6,1}, (99, 10))
# print(my_set)

# d={"name":"Raju","age":20,"marks":85,"name":"Raju"}
# print(d)


# Empty dictionary
# my_dict = {}           # or my_dict = dict()
# print(my_dict)  
#        # {}
# # Adding key-value pair to empty dict
# my_dict['name'] = "Rama"
# print(my_dict)         # {'name': 'Rama'}

# # Dictionary with integer keys
# my_dict = {1: 'apple', 2: 'ball'}
# print(my_dict)         # {1: 'apple', 2: 'ball'}
# print(my_dict[1])      # 'apple'

# # Dictionary with mixed keys
# my_dict = {'name': 'John', 1: [2, 4, 3]}
# print(my_dict[1]) # [2, 4, 3]

# # Using dict() constructor
# my_dict = dict({1: 'apple', 2: 'ball'})
# print(my_dict)

# # From sequence of pairs
# my_dict =dict([(1, "Apple"), (2, "Raju"), ("Name", "Ravi")])
# print(my_dict)
# print(type(my_dict))  # <class 'list'>, because we didn't convert to dict

# Safe interactive creation (string keys)
# r = {}
# while True:
#     key = input("Enter the Key (or press Enter to stop): ")
#     if key == "":
#         break
#     value = int(input("Enter the value: "))
#     r[key] = value
# print(r)

# my_dict = {"name": "Rama", "age": 30}
# print(my_dict["age"])        # 30

# Accessing a non-existing key → KeyError
# print(my_dict["address"])  # KeyError

# Safer access using get()
# print(my_dict.get("address"))                     # None
# print(my_dict.get("address", "Not found"))        # "Not found"

# # Check if a key exists
# print("age11" in my_dict)   # True


# my_dict = {1: "Rama", 2: "Krishna"}

# # Delete by key
# del my_dict[1]
# print(my_dict)          # {2: 'Krishna'}

# # Delete entire dictionary variable
# del my_dict
# print(my_dict)        # NameError: my_dict is not defined      # {1: 'Gopal', 2: 'Krishna', 3: 'Seetha'}

# d = {1: "ram", 2: "Seetha"}
# val = d.pop(1)   # returns "ram"
# print(val, d)    # "ram", {2: "Seetha"}


# d = {1: "ram", 2: "Seetha"}

# # items() → view of (key, value) pairs
# print(d.items())    # dict_items([(1, 'ram'), (2, 'Seetha')])

# # keys() → view of keys
# print(d.keys())     # dict_keys([1, 2])

# # values() → view of values
# print(d.values())   # dict_values(['ram', 'Seetha'])

# setdefault(key, default)
# d = {1: "ram", 2: "Seetha"}
# print(d.setdefault(11, "Rama Krishna"))  # adds key 11 if missing
# print(d.setdefault(3, "Harini"))      
#    # returns existing value for 2
# print(d)  # {1: 'ram', 2: 'Seetha', 11: 'Rama Krishna'}
# update() merges another dict (overwrites existing keys)
# d1 = {1: "ram", 2: "Seetha"}
# d2 = {2: "Raju", 4: "Harini"}
# d2.update(d1)   # d1 becomes {1:'ram', 2:'Raju', 4:'Harini'}
# print(d2)  # {1: 'ram', 2: 'Raju', 4: 'Harini'}

# l = [10, 20, 30]
# print(dict.fromkeys(l))                # {10: None, 20: None, 30: None}

# r = range(5)
# print(dict.fromkeys(r, "Helo"))       # {0: 'Hello', 1: 'Hello', ...}

# # If you pass a mutable default value, the same object is used for all keys:
# r = range(3)
# l = ["Ram", "Banti", "Chanti"]
# print(dict.fromkeys(r, l))   # {0: [...], 1: [...], 2: [...]}
# # NOTE: careful with mutable defaults

# Build dictionary at runtime
# d = {}
# while True:
#     key = input("Enter the Key (or press Enter to stop): ")
#     if key == "":
#         break
#     value = input("Enter the Value: ")
#     d[key] = value

# # Search loop
# while True:
#     name = input("Enter the name to get the place (or press Enter to stop): ")
#     if name == "":
#         break
#     place = d.get(name)
#     if place is None:
#         print(f"No entry found for {name}")
#     else:
#         print(f"Hi {name}, you are from {place}")

# students = {
#     1: {"name": "Rama Krishna", "place": "Kakinada"},
#     2: {"name": "Rajaram", "place": "Rajahmundry"}
# }

# for sid, info in students.items():
#     print("student id is:", sid)
#     for key in info:
#         print(f"{key} is: {info[key]}")
#     print('-' * 20)

# d1 = {"Name": "Rama"}
# d2 = {"Place": "Kakinada"}
# d3 = {**d1, **d2}
# print(d3)   # {'Name': 'Rama', 'Place': 'Kakinada'}

# print("Welcome to Python")
# print("Welcome to Python")
# print("Welcome to Python")
# print("Welcome to Python")


# dict={"Name": "Rama", "Place": "Kakinada", "Age": 30 ,"Name1": "Rama"}
# print(dict)
# Empty dictionary

# Safe interactive creation (string keys)

# my_dict = {"name": "Rama", "age": 30 ,"address": "Kakinada"}
# print(my_dict["age"])        # 30

# # Accessing a non-existing key → KeyError
# # print(my_dict["address"])  # KeyError

# # Safer access using get()
# print(my_dict.get("address"))                     # None
# print(my_dict.get("address", "Not found"))        # "Not found"

# # Check if a key exists
# print("age" in my_dict)   # True


# setdefault(key, default)
# update() merges another dict (overwrites existing keys)
# d1 = {1: "ram", 2: "Seetha"}
# d2 = {2: "Raju", 4: "Harini"}


# Build dictionary at runtime

# simple key -> value

# def sample(name, age=30):
#     print(name, age)

# sample(name="Rama Krishna")
# sample(age=25, name="Rama Krishna")
# sample(25, "Rama Krishna")  # Wrong position


# def variableargs(a):
#     print(a)


# def sample():
#     print("Welcome to Janahita\n")
#     print("Press 1 to call function again")
#     print("Press 0 to exit\n")
    
#     choice = int(input("Enter your choice: "))
#     if choice == 1:
#         sample()
#     else:
#         exit(0)

# sample()


# def sum_of_n_numbers(n):
#     if n <= 1:
#         return n
#     else:
#         return n + sum_of_n_numbers(n - 1)

# print(sum_of_n_numbers(5))

# def fib(n):
#     if n <= 1:
#         return n
#     else:
#         return fib(n - 1) + fib(n - 2)

# print(fib(6))  # 8

# for i in range(6):
#     print(fib(i))


# z = lambda a, b: [a, b]
# print(z(10, 20))


# ages = [10, 20, 30, 4, 5, 9]

# def sample(x):
#     if x > 18:
#         return True
#     else:
#         return False

# result = filter(sample, ages)
# print(list(result))   # [20, 30]


# print(list(filter(lambda x: x > 18, ages)))

# from itertools import accumulate
# result = list(accumulate([2, 3, 4, 5], lambda a, b: a + b))
# print(result)

# def simpleGeneratorFun(): 
#     yield 1
#     yield 2
#     yield 3

# x = simpleGeneratorFun()

# print(next(x))  # 1
# print(next(x))  # 2
# print(next(x))  # 3


