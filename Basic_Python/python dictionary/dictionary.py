this_dict = {
    "brand" : "ford",
    "model" : "Raptor",
    "year" : 1997
}
print(this_dict)

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict["brand"])

''''
Ordered or Unordered 
Changeable
Duplicates Not Allowed
'''
#dict length 
print(len(this_dict))

#Dictionary Items - Data Types : can be any data type 
thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}
print (thisdict["colors"])

#type : dict
# The dict() constructor 
dict_constructor = dict( name = "rakk" , age = 20 , country = "Cambodia")
print (dict_constructor)

#Access Dictionary Items 
#access the items of a dictionary by referring to its key name, inside square brackets
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]
print(x)

#also can use get()
y = thisdict.get("model")
print (y)

#use to keys() to get Key
z = thisdict.keys()
print (z)

#use values() to get value 
w = thisdict.values()
print(w)

# use items() to return each items in dict as tuple 
i = thisdict.items()
print (i)

#Check if Key Exists 
if "model" in thisdict :
    print("yes this model is in dict")

# change the value of a specific item by referring to its key name 
chnage_value_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
chnage_value_dict ["year"] = 2025
print (chnage_value_dict)

#Update Dictionary
update_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
update_dict.update({"year" : 2002})
print (update_dict)

#Adding Items 
#Adding an item to the dictionary is done by using a new index key and assigning a value
adding_to_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
adding_to_dict ["color"] = "black"
print (adding_to_dict)

#Update Dictionary 
update_items_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
update_items_dict.update({"color" : "black"})
print (update_items_dict)

#Remove Dictionary Items 
# pop() method removes the item with the specified key name
pop_items_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
# pop_items_dict.pop("year")
print(pop_items_dict)

#popitem() method removes the last inserted item
pop_items_dict.popitem()
print (pop_items_dict)

# del keyword removes the item with the specified key name
del_keyword_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
del del_keyword_dict ["brand"]
print (del_keyword_dict)

# Loop dict 
# for loop dict 
loop_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
# print key in dict
for x in loop_dict:
    print (x)
# print value in dict 
for y in loop_dict:
    print(loop_dict[y])

#use the values() method to return values of a dict
for z in loop_dict.values():
    print (z)

# use keys() method to return key of dict
for w in loop_dict.keys():
    print (w)

# Copy Dictionaries
copy_dict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
copied_dict = copy_dict.copy()
print (copied_dict)

# built-in function dict()
build_in_cp_dict = dict(copied_dict)
print (build_in_cp_dict)

'''
Nested Dictionaries 
 -> dictionary can contain dictionaries, this is called nested dictionaries.
'''
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

print (myfamily)

# to add three dictionaries into a new dictionary 
child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
} 
my_family ={
    "child1" : child1,
    "child2" : child2,
    "child3" : child3
}
print (my_family)

# Access Items in Nested Dictionaries 
# To access items from a nested dictionary,use the name of the dictionaries, starting with the outer dictionary

print (my_family["child1"]["name"])

# Loop Through Nested Dictionaries
for x , obj in my_family.items():
    print(x)
    for y in obj:
        print (y + ':' , obj[y])

'''
Dictionary Methods 
- clear()	Removes all the elements from the dictionary
- copy()	Returns a copy of the dictionary
- fromkeys()	Returns a dictionary with the specified keys and value
- get()	Returns the value of the specified key
- items()	Returns a list containing a tuple for each key value pair
- keys()	Returns a list containing the dictionary's keys
- pop()	Removes the element with the specified key
- popitem()	Removes the last inserted key-value pair
- setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
- update()	Updates the dictionary with the specified key-value pairs
- values()	Returns a list of all the values in the dictionary
'''