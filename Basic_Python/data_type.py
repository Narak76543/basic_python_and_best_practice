# text type = str
# numeric type = int , float , complex 
# sequence type = list , tuple , range
# mapping type = dict 
# set type = set , frozenset
# boolean type = bool
# binary type = bytes , bytearray , memoryview 
# none type = NoneType  

#getting the data type 
x = 5 
print (type(x))

#str
x = "Hello wrold"
print (type(x))

#int 
x = 3
print (type(x))

#float 
pi = 3.14
print (type(pi))

#comlex 
x = 3j
print (type(x))

#list
x = ["Apple" , "Banana" , "Cherry"]
print (x)

#tuple 
x = ("Apple" , "Banana" , "Cherry")
print (x)

#range
x = range(7)
print (x)

#dict 
x = { "name" : "Rakk" , "age": 20}
print ( x )

#set 
x = {"Apple" , "Banana" , "Cherry"}
print (x)

#frozenset 
x = frozenset({"Apple" , "Banana" , "Cherry"})
print (type(x))

#bool 
x = True
y = False
print (x, y)

#byte
x = b"Hello Python"
print (x)

#bytearray
x = bytearray(5)
print (x)

#memoryview
x = memoryview(bytes(5))
print (x)

#none
x = None
print (x)

# int is a whole number, positive or negative, without decimals, of unlimited length.
x = 1
y = 3274817632985176296276587639
z = -111
print (x , y , z)

#float 
x = 1.1
y = -2.34
z = 1.0

print ( x , y , z)

#be scientific numbers
x = 3e5
y = 12E4
z = -12.7e100
print (x , y, z)

#complex 
x = 3j
y = 3+5j
z = -7j
print (type (x))
print (type(y))
print (type(z))

