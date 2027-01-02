
# ---- First code
  
# print("hello world")
# print(5)

# a = 10
# b = 20
# print("Sum =", a + b)

# print('Hey I am \'a \"good girl\"\nand this viewer is also a good  girl/boy')

# print("Hey", 6,7, sep="~", end="009")
# print("PriyaVerma")

# variables and data types

# a=12
# print(a)
# b="priya"
# print(b)
# print("The types of a is ", type(a))
# print("The types of b is ", type(b))

# # data types

# list1 = [8, 2.3, [-4, 5], ["apple", "banana"]]
# print(list1)

# tuple1 = (("parrot", "sparrow"), ("lion", "tiger"))
# print(tuple1)

# dict1 = {"name":"Priya", "age":20, "canVote":True}
# print(dict1)

# Operators

# Arithmetic operators

# print(5+6)
# print(12-6)
# print(12*6)
# print(12/6)
# print(12%6)

# Right Angle Triangle pattern

# for i in range(1, 6):
#     print("* " * i)


# Check Data Type

# name = "Priya"
# age = 20
# height = 5.4

# print(type(name))
# print(type(age))
# print(type(height))

# # varables and print

#  name = "Alice
# age = 25
# print(f"Name: {name}, Age: {age}")


# User input

# name = input("Enter your name: ")
# print(f"Hello, {name}!")

# Swap two variables

# a, b = 10, 20
# a, b = b, a
# print(f"a={a}, b={b}")

# check variable type

# x = 3.14
# # <class 'float'>
# print(type(x))
# # true
# print(isinstance(x, float))

# # Multiple Assignment

# x = y = z = 100
# a, b, c = 1, 2, 3
# print(x, y, z, a, b, c)

# typecasting in python

# a = "1"
# a = 1
# b = "2"
# b = 2
# print(a + b)

# # Implicit TypeCasting

# c = 1.9
# d = 8

# print(c + d)


# # User input

# a = input("Enter your name: ")
# print("My name is", a)


# x = input("Enter first number: ")
# y = input("Enter second number: ")
# # print(x + y)

# print(int(x) + int(y))


# strings problems

# name = "Priya"
# friend = "Chhavi"
# anotherfriend = "Nancy"
# apple = ''' He said, 
# Hi Priya
# hey i am good
# "I want to eat an apple'''
# print(name)
# print(apple)
# print("Hello, " + name)
# print(name[0])
# print(name[1])
# print(name[2])
# print(name[3])

# print(apple[1])
# print(apple[0])
# print(apple[3])

# print("Let use a for loop\n")
# for character in apple:
#      print(character)


 #  strings day 12

# fruit = "Mango"
# mangoLen = len(fruit) 
# print(mangoLen)
# print(fruit[0:4])
# print(fruit[1:4])
# print(fruit[:5])
# print(fruit[2:5])
# print(fruit[1:])
# print(fruit[0:-3])
# print(fruit[-5:-2])
# print(fruit[:len(fruit)-3])
# print(fruit[-1:len(fruit)-3])
  
# Number Guessing Game
# import random

# print("Welcome to Number Guessing Game!")

# secret_number = random.randint(1, 100)
# attempts = 0

# while True:
#     guess = int(input("Guess a number between 1 and 100: "))
#     attempts += 1

#     if guess == secret_number:
#         print("Congratulations! You guessed it correctly.")
#         print("Total attempts:", attempts)
#         break

#     elif guess < secret_number:
#         print("Too low! Try again.")

#     else:
#         print("Too high! Try again.")
  

# Even or Odd Number
# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")
  


# Python Error Handling

# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))

#     result = num1 / num2

# except ZeroDivisionError:
#     print("Error: Cannot divide by zero!")

# except ValueError:
#     print("Error: Please enter valid numbers.")

# else:
#     print("Result:", result)

# finally:
#     print("Program execution completed.")



# Python Dictionary Methods

# my_dict = {"name": "Priya", "age": 20}

# # update()
# my_dict.update({"city": "India"})
# print("Update:", my_dict)

# # get()
# print("Get:", my_dict.get("name"))

# # pop()
# my_dict.pop("age")
# print("Pop:", my_dict)

# # keys()
# print("Keys:", my_dict.keys())

# # values()
# print("Values:", my_dict.values())

# # items()
# print("Items:", my_dict.items())

# # setdefault()
# my_dict.setdefault("course", "B.Tech")
# print("Setdefault:", my_dict)

# # copy()
# new_dict = my_dict.copy()
# print("Copy:", new_dict)

# # clear()
# new_dict.clear()
# print("Clear:", new_dict)


# Positive, Negative or Zero8

# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive Number")
# elif num < 0:
#     print("Negative Number")
# else:
#     print("Zero")

# Find the Largest of Two Numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# if a > b:
#     print("Largest:", a)
# else:
#     print("Largest:", b)

# Check Voting Eligibility
# age = int(input("Enter your age: "))

# if age >= 18:
#     print("Eligible to Vote")
# else:
#     print("Not Eligible")


# Multiplication Table
# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)


# Calculate Factorial
# num = int(input("Enter a number: "))
# fact = 1
# for i in range(1, num + 1):
#     fact = fact * i
# print("Factorial:", fact)

# Check Leap Year
# year = int(input("Enter year: "))
# if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
#     print("Leap Year")
# else:
#     print("Not a Leap Year")

# Reverse a Number
# num = input("Enter a number: ")
# reverse = num[::-1]
# print("Reversed Number:", reverse)

# Count Digits in a Number
# num = int(input("Enter a number: "))
# count = len(str(abs(num)))
# print("Total Digits:", count)

# Find the Square of a Number
# num = int(input("Enter a number: "))
# square = num ** 2
# print("Square:", square)

# Check Divisibility by 5
# num = int(input("Enter a number: "))
# if num % 5 == 0:
#     print("Divisible by 5")
# else:
#     print("Not Divisible by 5")

# Check Vowel or Consonant
# ch = input("Enter a character: ").lower()
# if ch in "aeiou" and len(ch) == 1:
#     print("Vowel")
# elif ch.isalpha() and len(ch) == 1:
#     print("Consonant")
# else:
#     print("Invalid Input")

# Check Vowel or Consonant
# ch = input("Enter a character: ").lower()
# if ch in "aeiou" and len(ch) == 1:
#     print("Vowel")
# elif ch.isalpha() and len(ch) == 1:
#     print("Consonant")
# else:
#     print("Invalid Input")

# Calculate Simple Interest
# p = float(input("Enter principal: "))
# r = float(input("Enter rate: "))
# t = float(input("Enter time: "))
# si = (p * r * t) / 100
# print("Simple Interest:", si)

# Check Palindrome Number

# num = input("Enter a number: ")

# if num == num[::-1]:
    # print("Palindrome")
# else:
    # print("Not Palindrome")


# Find the Largest of Three Numbers
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a >= b and a >= c:
#     print("Largest:", a)
# elif b >= a and b >= c:
#     print("Largest:", b)
# else:
#     print("Largest:", c)

# Calculate Area of a Circle
# radius = float(input("Enter radius: "))

# area = 3.14 * radius * radius

# print("Area of Circle:", area)

# duplicates value
# class Solution:
#     def deleteDuplicates(self, head):
#         current = head

#         while current and current.next:

#             if current.val == current.next.val:
#                 current.next = current.next.next

#             else:
#                 current = current.next

#         return head

# problem
# from typing import List

# def count_unique_subjects(teacher: List[List[int]]) -> List[List[int]]:
#     subjects = {}

#     for teacher_id, subject_id in teacher:
#         if teacher_id not in subjects:
#             subjects[teacher_id] = set()

#         subjects[teacher_id].add(subject_id)

#     result = []

#     for teacher_id, subject_ids in sorted(subjects.items()):
#         result.append([teacher_id, len(subject_ids)])

#     return result


# # Example
# teacher = [
#     [1, 101],
#     [1, 101],
#     [1, 102],
#     [2, 103],
#     [2, 104]
# ]

# print(count_unique_subjects(teacher))

# Simple Example


# # Python Basic Program
# name = input("Enter your name: ")
# print("Hello", name)
# print("Welcome to Python Programming!")


# Python Program
# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")


# Student Grade Calculator
# print("===== Student Grade Calculator =====")

# name = input("Enter student name: ")

# marks = []

# for i in range(1, 6):
#     m = float(input(f"Enter subject {i} marks: "))
#     marks.append(m)

# total = sum(marks)
# percentage = total / 5

# print("\n----- Result -----")
# print("Name:", name)
# print("Total Marks:", total)
# print("Percentage:", percentage, "%")

# if percentage >= 90:
#     print("Grade: A+")
# elif percentage >= 75:
#     print("Grade: A")
# elif percentage >= 60:
#     print("Grade: B")
# elif percentage >= 40:
#     print("Grade: C")
# else:
#     print("Grade: Fail")



# Salary Category Counter
salaries = [15000, 25000, 45000, 60000, 18000, 75000]

low = 0
average = 0
high = 0

for salary in salaries:
    if salary < 20000:
        low += 1
    elif salary <= 50000:
        average += 1
    else:
        high += 1

print("Salary Categories")
print("-----------------")
print("Low Salary:", low)
print("Average Salary:", average)
print("High Salary:", high)

