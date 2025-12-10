fruits = ["apple", "banana", "cherry"]
# for x in "banana":
#   print(x)

#  the break statement we can stop the loop before it has looped through all the items
for x in fruits :
  if x == "banana":
    break
  print(x)
 
# the continue statement we can stop the current iteration of the loop, and continue with the next:
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    continue
  print(x)

# The range() Function
for x in range(6):
  print(x)

# Else in For Loop 
for x in range(6):
  print(x)
else:
  print("Finally finished!")

for x in range(7):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")

# Nested Loops
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)
'''
for loops cannot be empty, but if you for some reason have a for loop with no content,
put in the pass statement to avoid getting an error.
'''
for x in [0, 1, 2]:
  pass
'''
- break statement is used to exit or terminate a loop immediately.
- continue statement is used to skip the current iteration of a loop 
and proceed to the next one. When continue is encountered, the code remaining in the loop body for that iteration is skipped
- pass statement is a null operation
'''