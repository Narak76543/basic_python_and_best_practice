# Set item are unchangeable but can remove and add new item 
this_set = {"mbappe" , "neymar" , "guler"}
print (this_set)

''''
Set Items :
 - are unordered, unchangeable, and do not allow duplicate values
Unordered :
 - Unordered means that the items in a set do not have a defined order
 - Set items can appear in a different order every time you use them, and cannot be referred to by index or key
Unchangeable :
 - are unchangeable, meaning that we cannot change the items after the set has been created
 - Once a set is created, you cannot change its items, but you can remove items and add new items
Duplicates Not Allowed :
'''

# Note : True and 1 are consider the same value in set 
# True and 1  treated as duplicates
nd_set = {"a","mbappe","messi","guler",True,1,2}
print (nd_set)

# get lenhth of a set 
#nd_set = {"a","mbappe","messi","guler",True,1,2} 
print (len(nd_set))

# str , bool , int in Set
set1 = {"a" , "b" , "c"}
set2 = {1 , 2 , 3}
set3 = {True , False , True}

# contain different data types
set4 = {"rakk" , 20 , True , 170}
print (set4)

#note the double round-brackets
# use set() to make constructor 
set_constructor = set(("rakk" , 20 , True , 170))
print(set_constructor)

# accese to Set item by : for loop and "in" keyword 

set_loop = {"banana" , "mango" , "apple"}
for x in set_loop:
    print(x)
print ("banana" in set_loop)
print ("kiwi" not in set_loop)

# add items to set 
#set_loop = {"banana" , "mango" , "apple"}
set_loop.add("orange")
print(set_loop)

# add Set 
# use update() to add set to set 

s1_set = {"a" , "b" , "c"}
s2_set = {1, 2 , 3}
s1_set.update(s2_set)
print(s1_set)

#Add Any Iterable list , tuple and dictionary 

l1_list = ["fruit" , "Car" , "Bike"]

s1_set.update(l1_list)
print(s1_set)


'''
To : remove set items 
 - remove() : identify by specifect value : will rais error when items is not exist
 - discard () : identify by specifect value : will no rais error when items is not exist
 - pop() : remove ramdom items in set 
'''
rm_set = {"a" ,"b" , "c" , "d"}
# rm_set.remove("a")
print (rm_set)
# rm_set.discard("b")
# print(rm_set)
# rm_set.pop()
# rm_set.clear()
print(rm_set)

#loop set 
# for loop 

loop_set = {"mbppe" , "neymar" , "messi"}
for x in loop_set:
    print(x)

# Join Set 
# union ()
join_set1 = {"a" , "b" , "c"}
join_set2 = {1,2,3}
# join_set3 = join_set1.union(join_set2)
# print (join_set3)
# use |

# join_set3 = join_set1 | join_set2

# To : Join multtiple set 
join_set3 = join_set1 | join_set2 | s1_set | s2_set
print (join_set3)

'''
Update : 
 - insert all items from set into another 
 - chane the original set and not return new set 
'''
update_set1 = {"a" , "b" , "c"}
update_set2 = {1,2,3}
update_set1.update(update_set2)
print (update_set1)

# Note : union() and update() will exclude any duplicate items.

# intersection () or "&" method will return a new set, that only contains the items that are present in both sets
# Note : & operator only allows you to join sets with sets
intersection_set1 = {"samsung" , "apple" , "microsoft"}
intersection_set2 = {"tesla" , "apple" , "bmw"}
intersection_set3 = intersection_set1.intersection(intersection_set2)
print (intersection_set3)

# intersection_update () :method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set
intersection_set1.intersection_update(intersection_set2)
print (intersection_set1)

'''
 - True and 1
 - False and 0
 Are consider the same value
'''

'''
difference () :
 - return new set 
 - contain only the items from first set that not present in other set 

The difference_update() :
method will keep the items from the first set that are not in the other set, but it will change the original set instead of returning a new set.
'''
dif_set1 = {"bmw" , "mazda" , "toyota"}
dif_set2 = {"mazda" , "ford" , "lambogini"}
dif_set3 = dif_set1.difference(dif_set2)
print (dif_set3)

# Symmetric Differences
# symmetric_difference() or "^" method will keep only the elements that are NOT present in both sets.
sym_dif1 = {"apple", "banana", "cherry"}
sym_dif2 = {"google", "microsoft", "apple"}
sym_dif3 = sym_dif1.symmetric_difference(sym_dif2)
print (sym_dif3)

'''
The symmetric_difference_update() 
method will also keep all but the duplicates, 
but it will change the original set instead of returning a new set.
'''
sym_dif1.symmetric_difference_update(sym_dif2)
print (sym_dif1)
