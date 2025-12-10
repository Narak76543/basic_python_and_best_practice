# - is a block of code which only runs when it is called
# - function can return data as a result
# - function helps avoiding code repetition

def display_text ():
    print("Testing ")
display_text()

#def farenhiet to celsius

def farenhiet_to_celsius (farenheit):
    return (farenheit - 32) * 5/9
print (farenhiet_to_celsius(77))
print (farenhiet_to_celsius(32))

# Return Values 
def get_greeting ():
    return ("welcome")
message = get_greeting() 

print (message)

#If a function doesn't have a return statement, it returns None by default

def my_function(fname):
  print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")

def my_function(name): # name is a parameter
  print("Hello", name)

my_function("Emil") # "Emil" is an argument

# Number of Arguments
def display_fname (fname , lname):
   print (fname + " " + lname)

display_fname("rakk" , "narak")


#======================================default paramater value 
def my_function(country = "Norway"):
  print("I am from", country)

my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")

# Keyword Arguments
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)

my_function(name = "Buddy", animal = "dog")

# Passing Different Data Types
def my_def (fruits):
   for fruit in fruits:
      print(fruit)
my_fruits = ["apple" , "banan" ,"kiwi" ]
my_def(my_fruits)

# Sending a dictionary as an argument 

def my_person (person):
   print ("Name :" , person["name"])
   print ("Age :" , person["age"])

person_def = {"name" : "rakk" , "age" : 20}
my_person(person_def)

#Return Values

def return_value (x ,y):
   return x + y
print (return_value(3,5))

#Returning Different Data Types
def my_function():
  return (10, 20)

x, y = my_function()
print("x:", x)
print("y:", y)

'''
The *args parameter allows a function to accept any number of positional arguments.

Inside the function, args becomes a tuple containing all the passed arguments:
'''

def my_function(greeting, *names):
  for name in names:
    print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")


# Practical Example with *args
def my_function(*numbers):
  if len(numbers) == 0:
    return None
  
  max_num = numbers[0]
  for num in numbers:
    if num > max_num:
      max_num = num
  return max_num

print(my_function(3, 7, 2, 9, 1))

'''
Arbitrary Keyword Arguments - **kwargs
 - do not know how many keyword arguments will be passed into your function, add two asterisks ** before the parameter name.
'''

def my_function(**kid):
  print("His last name is " + kid["lname"])

my_function(fname = "Tobias", lname = "Refsnes")
'''
What is **kwargs?
The **kwargs parameter allows a function to accept any number of keyword arguments.

Inside the function, kwargs becomes a dictionary containing all the keyword arguments:
'''

def my_function(**myvar):
  print("Type:", type(myvar))
  print("Name:", myvar["name"])
  print("Age:", myvar["age"])
  print("All data:", myvar)

my_function(name = "Tobias", age = 30, city = "Bergen")

# **kwargs with Regular Arguments 
def my_function(username, **details):
  print("Username:", username)
  print("Additional details:")
  for key, value in details.items():
    print(" ", key + ":", value)

my_function("emil123", age = 25, city = "Oslo", hobby = "coding")

#Combining *args and **kwargs
def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")
