'''
Python has two primitive loop commands:
 - while loops
 - for loops
'''

# i = 1
# while i < 6:
#   print(i)
#   i += 2

# i = 1
# while i < 6:
#   print(i)
#   if i == 3:
#     break
#   i += 1

# i = 1
# while i < 6:
#   i += 1
#   if i == 3:
#     continue
#   print(i)


# greeting = "Hello"
# name = "Python"
# message = greeting + " " + name + "!"
# print (message)

# star = "*"
# line = star * 10
# print (line)

# line = star * 10
# print (line)
# s = "Python"
# first_char = s[0]    # 'P'
# last_char = s[-1]    # 'n'

# s = "Programming"
# sub1 = s[0:4]   # 'Prog' (from index 0 up to, but not including, 4)
# sub2 = s[4:]    # 'ramming' (from index 4 to the end)
# sub3 = s[:3]    # 'Pro' (from the start up to index 3)
# reverse = s[::-1] # 'gnimmargorP' (step of -1 reverses the string)

# original_text = "ThIs Is A mIxEd cAsE sTrInG and a TITLE"
# print(f"Original Text: '{original_text}'\n")
# # upper 
# uppercase_text = original_text.upper()
# print(f"1. .upper():   '{uppercase_text}'")
# # lower
# lowercase_text = original_text.lower()
# print(f"2. .lower():   '{lowercase_text}'")
# # capitalize
# sentence_text = original_text.capitalize()
# print(f"3. .capitalize(): '{sentence_text}'")
# # title
# title_text = original_text.title()
# print(f"4. .title():   '{title_text}'")
# # verify original tex 
# print(f"\nOriginal Text after operations: '{original_text}'")

# text = "apple,banana,cherry"
# result = text.split(",")
# print(result)  # Output: ['apple', 'banana', 'cherry']
# print(type(result))  # Output: <class 'list'>   

# result = ", ".join(["apple", "banana", "cherry"])
# print(result)  # Output: "apple, banana, cherry"
# print(type(result)) 
#  # Output: <class 'str'>  

# age = 30
# name = "Alice"
# formatted = f"My name is {name} and I am {age} years old."
# # formatted is now "My name is Alice and I am 30 years old." 

# formatted = f"My name is {name} and I am {age} years old.".format("Bob", 25)
# # formatted is now "My name is Bob and I am 25 years old."

# list syntax 
# mylist = ["apple", "banana", "cherry"]
# # Allow Duplicates
# thislist = ["apple", "banana", "cherry", "apple", "cherry"]
# print(thislist)
# # List Length
# thislist = ["apple", "banana", "cherry"]
# print(len(thislist))
# # List Items - Data Types
# list1 = ["abc", 34, True, 40, "male"]
# # type()
# mylist = ["apple", "banana", "cherry"]
# print(type(mylist))
# # The list() Constructor
# thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
# print(thislist)

# Initial List
# my_list = ["Apple", "Banana", "Cherry"]
# # .append(item) 
# my_list.append("Date")
# print(f"List after append(): {my_list}")
# # .insert(index, item) 
# my_list.insert(1, "Grape")
# print(f"List after insert(): {my_list}")
# # .extend(iterable)
# new_fruits = ["Kiwi", "Mango"]
# my_list.extend(new_fruits)
# print(f"List after extend(): {my_list}")

# # Initial List
# my_list = ["Red", "Green", "Blue", "Yellow", "Green", "Orange"]
# print(f"Initial List: {my_list}\n")
# # .remove(value)
# my_list.remove("Green")
# print(f"List after remove(): {my_list}")
# #.pop([index])
# removed_item_by_index = my_list.pop(2)
# print(f"Removed item (index 2): '{removed_item_by_index}'")
# print(f"List after pop(2): {my_list}")
# # .pop() without an argument
# removed_last_item = my_list.pop()
# print(f"Removed last item: '{removed_last_item}'")
# print(f"List after pop(): {my_list}")
# # .clear() 
# my_list.clear()
# print(f"List after clear(): {my_list}")

# Initial List for demonstration, containing some duplicates
# data_list = ["apple", "banana", "cherry", "apple", "date", "banana", "fig"]
# # Count the number of times "banana" appears
# count_banana = data_list.count("banana")
# print(f"   Count of 'banana': {count_banana}")
# # Find the index of the first "banana"
# index_first_banana = data_list.index("banana")
# print(f"   Index of first 'banana': {index_first_banana}")


# list_a = [10, 20, 30]
# list_b = [40, 50, 60]

# list_a_copy = list_a.copy()
# list_a_copy[0] = 99
# print(f"Copy (list_a_copy): {list_a_copy}") 
# # Concatenation (+)
# combined_list = list_a + list_b
# print(f"Concatenation (A + B): {combined_list}")
# # Repetition (*)
# repeated_list = list_a * 2
# print(f"Repetition (A * 2): {repeated_list}")

# lst = ['a', 'b', 'c', 'd', 'e']

# lst[1:4]     # ['b', 'c', 'd'] – from index 1 to 3
# lst[:3]      # ['a', 'b', 'c'] – first 3 elements
# lst[2:]      # ['c', 'd', 'e'] – from index 2 to end
# lst[::2]     # ['a', 'c', 'e'] – every 2nd element
# lst[::-1]    # ['e', 'd', 'c', 'b', 'a'] – reverse the listCopied!

# x = ("apple", "banana", "cherry")
# y = list(x)
# y[1] = "kiwi"
# x = tuple(y)

# print(x)

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict["brand"]) 
# output : Ford

# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# x = thisdict["model"]
# print (x)

# for i in range(3):
#     print(i)  # Output: 0, 1, 2 

# count = 0
# while count < 3:
#     print(count)
#     count += 1  # Output: 0, 1, 2

# # break 
# search_numbers = [1, 3, 5, 7, 9, 11]
# for number in search_numbers:
#     if number == 5:
#         break  
#     print(f"Checking number: {number}")
# # continue
# all_numbers = [1, 2, 3, 4, 5, 6, 7]

# for number in all_numbers:
#     if number % 2 != 0:
#         continue 
#     print(f"Found even number: {number}") 
# # pass
# items = ["Setup", "Processing", "Cleanup"]

# for item in items:
#     if item == "Processing":
#         # add complex logic here later, but for now, we use 'pass'.
#         pass 
#         print(f"Item {item} encountered (Using 'pass' as placeholder).")
#     else:
#         print(f"Item {item} executed normally.")

# print("Loop finished.")

# break 
# search_numbers = [1, 3, 5, 7, 9, 11]
# for number in search_numbers:
#     if number == 5:
#         break  
#     print(f"Checking number: {number}")
# # continue
# all_numbers = [1, 2, 3, 4, 5, 6, 7]

# for number in all_numbers:
#     if number % 2 != 0:
#         continue 
#     print(f"Found even number: {number}") 
# # pass
# items = ["Setup", "Processing", "Cleanup"]

# for item in items:
#     if item == "Processing":
#         # add complex logic here later, but for now, we use 'pass'.
#         pass 
#         print(f"Item {item} encountered (Using 'pass' as placeholder).")
#     else:
#         print(f"Item {item} executed normally.")

# print("Loop finished.")
# def my_function():
#   print("Hello from a function")

# my_function()

# def greet(name, age):
#     print(f"Hello {name}, you are {age}")

# greet("Alice", 25)  # "Alice" → name, 25 → age

# def greet(name, age):
#     print(f"Hello {name}, you are {age}")

# greet(age=25, name="Alice")  # Order doesn't matter


# def greet(name, age):
#     print(f"Hello {name}, you are {age}")

# greet(age=25, name="Alice")  # Order doesn't matter

# def add(a, b):
#     return a + b

# result = add(3, 5)  # result = 8

# add = lambda x, y: x + y
# print(add(5, 3))  # Output: 8


# class Dog:
#     def __init__(self, name):
#         self.name = name

#     def bark(self):  # Instance method
#         return f"{self.name} says woof!"

# d = Dog("Fido")
# print(d.bark())  # Output: Fido says woof!

# # class Dog:
# #     species = "Canis lupus"

# #     @classmethod
# #     def get_species(cls):  # Class method
# #         return cls.species

# # print(Dog.get_species())  # Output: Canis lupus


# # class Animal:
# #     def speak(self):
# #         print("Animal speaking")

# # class Dog(Animal):  # Dog inherits Animal
# #     def bark(self):
# #         print("Dog barking")

# # d = Dog()
# # d.speak()  # Inherited method
# # d.bark()   # Own method


# class Bird:
#     def fly(self):
#         return "Flying high"

# class Penguin(Bird):
#     def fly(self):
#         return "Can't fly, but can swim!"

# def make_fly(bird):
#     print(bird.fly())

# b = Bird()
# p = Penguin()
# make_fly(b)  # Flying high
# make_fly(p)  # Can't fly, but can swim!


# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance  # Private attribute

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def get_balance(self):
#         return self.__balance

# acc = BankAccount(100)
# acc.deposit(50)
# print(acc.get_balance())  # 150
# # print(acc.__balance)  # Error: can't access directly


# import math
# math.sqrt(16)  # 4.0

# from math import sqrt
# sqrt(16)  # 4.0


# # Reading
# with open('file.txt', 'r') as f:
#     content = f.read()

# # Writing
# with open('file.txt', 'w') as f:
#     f.write("Hello, World!")


# try:
#     with open('data.txt', 'r') as f:
#         content = f.read()
# except FileNotFoundError:
#     print("File not found.")
# except PermissionError:
#     print("Permission denied.")
# except Exception as e:
#     print(f"An error occurred: {e}")

# try:
#     x = 10 / 0
# except ZeroDivisionError:
#     print("Cannot divide by zero!")
# finally:
#     print("Done.")

# # Defining the Iterable 
# data_list = ["Alpha", "Beta", "Gamma"]
# print(f"Original Iterable (List): {data_list}")
# # Creating an Iterator with iter()
# list_iterator = iter(data_list)
# print(f"Type of List Iterator: {type(list_iterator)}")
# # Manually Advancing with next()
# # First call
# item1 = next(list_iterator)
# print(f"   First call: {item1}")
# # Second call
# item2 = next(list_iterator)
# print(f"   Second call: {item2}")
# # Third call
# item3 = next(list_iterator)
# print(f"   Third call: {item3}") #.for variable in list_name

# def my_generator():
#     yield 1
#     yield 2
#     yield 3

# gen = my_generator()
# print(next(gen))  # 1
# print(next(gen))  # 2


import json
json_str = '{"name": "Alice", "age": 30}'
x = json.loads(json_str)
y = json.dumps(x)

print (x)
print (y)
print (x["age"])
