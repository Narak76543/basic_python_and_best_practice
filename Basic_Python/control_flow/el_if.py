# The elif keyword is Python's way of saying "if the previous conditions were not true, then try this condition

x = 33 
y = 33
if x > y :
    print ("x is > than y")
elif x == y :
    print ("x == y")

# multiple stament 
score = 75 
if score >= 90 :
    print ("Grade A")
elif score >= 80:
    print ("Grade B ")
elif score >= 70 :
    print ("Grade C")
elif score >=60 :
    print ("Grade D")

#The Else Keyword  
a = 500
b = 20 
if a > b :
    print ("a is > than b ")
elif a==b :
    print ("a is = to b")
else :
    print ("a < than b ")

#Else Without Elif 
x = 200
y = 30 
if x > y :
    print ("x is > than y")
else :
    print ("y is > than x ")

# Else as Fallback

username = "rakk"

if len(username) > 0 :
    print(f"welcome, {username}")
else :
    print ("error ! username can not be emty")

# Short Hand If
a = 5 
b = 3 
if a > b : print ("a is greater than b ")

# Short Hand If ... Else
if a > b : print("a") if a >b else print ("'b")

# Assign a Value With If ... Else
w = 20 
v = 10 
bigger = w if w > v else v
print("bigger is :",bigger)

#Multiple Conditions on One Line
s = 330
o = 330 
print ("s") if s > o else print ("=") if s==o else print("o")

# Practical Examples
user_name = ""
diaplay_name = user_name if user_name else "guest"
print ("welcome, " ,diaplay_name)


# Logical Operator 
# and , or , not 
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or  has_discount_code:
  print("Discount applies!")

#  Nested If Works
age = 25
has_license = True

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")

# Multiple level Nesting 
score = 85
attendance = 90
submitted = True

if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")