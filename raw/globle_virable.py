#create virable inside function will be local virable 
x = "Awsome"
def my_function ():
    print ("Python is " + x )
my_function()

#Create a variable inside a function, with the same name as the global variable
x = "awsome "
def my_function ():
    x = "fantastic"
    print ("Python is " + x )
my_function()

print ("Python is " + x )

#use globle keyword 

def my_function ():
    global x 
    x = "fantastic"
my_function()
print ("Python is " + x )