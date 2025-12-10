#Tuple is one of 4 built-in data types in Python
this_tuple = ("applle" , "banana" , "magno")
print (this_tuple)
print (type(this_tuple))

#Tuple items are ordered, unchangeable, and allow duplicate values
# allow duplicate 
this_is_tuple = ("Testing" , "Testing" , "Apple" , "Mango")
print (this_is_tuple)

#tuple length 
print (len(this_tuple))

# one item tuple 
# Note :: remember the comma 
one_item_tuple = ("One Itemm Tuple" ,)
print (one_item_tuple)
print ( type(one_item_tuple))

#Tuple item - Data type 
# Tuple can be any data type 
any_data_type_tuple = ("Rak" , 20 , 1.70 , "male")
print (any_data_type_tuple)

# Tuple constructor()

#Note :: The double_round braketes
tuple_constructor = tuple(("Rakk" , 20 , "PreyVeng"))
print (tuple_constructor)


''''Python Collection 
  - List 
  - Tuple 
  - Set 
  - Dictionary 
'''

#Accese Tuple Item 
# by refering to index number insise square braket
#this_tuple = ("applle" , "banana" , "magno")
print (this_tuple[1])

#negative indexing 
print (this_tuple[-1])

#range of index 
#tupel_range[start:stop] not include [stop] index 

range_of_index = ("apple" , "banana" , "Cherry" , "Mango" , "Corn" , "Water Melon")
print (range_of_index[2:5])

#if don't set [start<is emty>] it start from index 0
print (range_of_index[:4])

#if [stop<is emty>] it count the last index 
print (range_of_index[1:])

#Negative index of Tuple 
#range_of_index = ("apple" , "banana" , "Cherry" , "Mango" , "Corn" , "Water Melon")
print (range_of_index[-4:-1])

#check if item exists
#this_tuple = ("applle" , "banana" , "magno")
if "apple" in this_tuple:
    print("Yes 'apple' is in tuple")

#tuple are Unchnageable or Immuteable 
#but can convert tuple into list and chnage the list and then convert list into tuple again 
x = ("apple" , "banana" , "mango")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print (x)

#add item to tuple 
'''
1 - convert tuple into list 
2 - append() the list to add item 
3 - convert the list to tuple agian
'''
append_tuple = ("apple" , "banan" , "chhery")
tuple_into_list = list(append_tuple)
tuple_into_list.append("Orange")
append_tuple = tuple(tuple_into_list)
print(append_tuple)

#add tuple into tuple 
#this_tuple = ("applle" , "banana" , "magno")
another_tuple = ("Orage" , )
this_tuple += another_tuple
print (this_tuple)

#remove item from tuple 
'''
1 - convert tuple into list 
2 - use remove() to the list
3 - convert list into tuple 
4 - print tuple again
'''
#this_tuple = ("applle" , "banana" , "magno")
remove_tuple = list(this_tuple)
remove_tuple.remove("applle")
this_tuple = tuple(remove_tuple)
print(this_tuple)

# unpacking tuple 
# when we assign value to it , this is call "packing"
# but in python allow to extract the value in tuple back to virable , call "unpacking"
fruit_tuple = ("apple" , "banana" , "cherry")
(green , yellow , red ) = fruit_tuple 
print (green)
print (yellow)
print (red)

#Use Asterisk
# "*" call Asterisk 
#If the number of variables is less than the number of values

fruits_tuple = ("applle" , "banana" , "kiwi" , "mango" , "cherry")
(green , *tropic , red) = fruits_tuple
print (green)
print (tropic)
print (red)

#loop tuple 
#this_tuple = ("applle" , "banana" , "magno")
for x in this_tuple :
    print(x)

#Loop Through the Index Numbers
#this_tuple = ("applle" , "banana" , "magno")
for i in range (len(this_tuple)):
    print(this_tuple[i])

#Using a While Loop
#this_tuple = ("applle" , "banana" , "magno")
player_tuple = ("messi" , "mbappe" , "neymar")
i = 0 
while i < len(player_tuple):
    print(player_tuple[i])
    i +=1

#Join Tuple 
# join two tuple 
tp1 = ("a" , "b" , "c")
tp2 = (1 , 2 , 3)
tp3 = tp1 + tp2

print (tp3)

#mutiply tuple 
#fruit_tuple = ("apple" , "banana" , "cherry")
multipy_tuple = fruit_tuple * 3
print (multipy_tuple)

#tuple method 
#count() , index()

 







