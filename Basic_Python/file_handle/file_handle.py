# import os 
# f = open("demofile.txt")
# print(f.read())

# with open("demofile.txt") as f:
#   for x in f:
#     print(x)
# with open("demofile.txt", "w") as f:
#   f.write("Woops! I have deleted the content!")

# #open and read the file after the overwriting:
# with open("demofile.txt") as f:
#   print(f.read())

import os
if os.path.exists("demofile.txt"):
  os.remove("demofile.txt")
else:
  print("The file does not exist")