# create a class
class my_class :
    x = 5
my_class_obj = my_class()
print(my_class_obj.x)

# delets obj 
# del obj 

# Multiple object 
# p1 = my_class_obj()
# p2 = my_class_obj()
# p3 = my_class_obj()

#Note: Each object is independent and has its own copy of the class properties.

#__init__() Method

class Person :
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
person1 = Person("rakk" , 20)
print (person1.name)
print (person1.age)

# Default Values in __init__()

class Super_person :
    def __init__(self, name , age = 20):
        self.name = name
        self.age = age
first_person = Super_person("rakk")
second_person = Super_person("neymar", 23)

print (first_person.name , first_person.age)
print (second_person.name , second_person.age)

# class method 
class Human :
    def __init__(self, name):
        self.name = name 
    def greeting (self):
        print ("Hello , " + self.name)

human1 = Human("rakk")
human1.greeting()

print(human1.greeting)


# Methods with Parameters 
class Calculator :
    def add (self , a , b ):
        return a +b 
    def multiply (self , a , b ):
        return a * b
calc = Calculator()
print (calc.add(1, 2))
print (calc.multiply(3,3))

# Methods Accessing Properties
class All_Human :
    def __init__(self , name , age):
        self.name = name 
        self.age = age
    def get_info (self):
        return f"{self.name} is {self.age} year old "
    
all_human1 = All_Human("rakk" , 20)
print (all_human1.get_info())

# Methods Modifying Properties 

class modify_method :
    def __init__(self, name , age):
        self.name = name 
        self.age = age
    def celebrate_bithday (self):
        self.age +=1 
        print (f"Happy birthday {self.name} you'are now {self.age}")
modify_obj = modify_method("rakk" , 19)
print (modify_obj.celebrate_bithday)

# The __str__() Method 
class Car :
    def __init__(self , brand , year):
        self.brand = brand
        self.year = year
    def __str__(self):
        return f"{self.brand} {self.year}"
c1 = Car ("bmw", 2002)
print(c1)

# Multile method 
class Playlist :
    def __init__(self ,name):
        self.name = name 
        self.songs = []

    def add_song (self,song):
        self.songs.append(song)
        print (f"added song {song}")
    def remove_song (self, song):
        if song in self.songs:
            self.songs.remove(song)
            print (f"removed : {song}")

    def show_song (self):
        print ( f" playlist '{self.songs}': ")
        for song in self.songs :
            print (f" -{song}")

my_playlist = Playlist("favorite")
my_playlist.add_song("Die with a smile")
my_playlist.add_song("Until i found you ")
my_playlist.show_song()
my_playlist.remove_song("Die with a smile")
print (my_playlist)

# Delete Methods 
# del class_name.method_name 




    
