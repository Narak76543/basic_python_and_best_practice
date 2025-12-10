# 1 . indexing 
# postive indexing start from 0 for the first charactor 
# negative indexing start from -1 for the last charactor 
s = "PYTHON"
first_index = s[0]
last_index = s[-1]

print (first_index)
print (last_index)

# 2 . slicing 
# Slicing exstarct sub string using formart string[start:stop:step]

s = "Programming"

sub1 = s[3:7]
sub2 = s [:4]
sub3 = s[::2]
print (sub3)

# string Manipulation 
#lower()
str_text = "HELLO"
print (str_text.lower())

#upper()
print (str_text.upper())

#capitalize ()
print (str_text.capitalize())

#title()
print (str_text.title())


# searching and Checking 
# find (sub) return index of sub
str_text_test = "banana"
print (str_text_test.find("an"))

#replace(old,new) 
print (str_text_test.replace("banana","Mango"))

#split ()


