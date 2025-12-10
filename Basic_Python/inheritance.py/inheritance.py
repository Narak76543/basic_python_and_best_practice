class Person :
    def __init__(self,fname , lname):
        self.fname = fname
        self.lname = lname
    def print_name (self):
        print (self.fname, self.lname)
        
class Student (Person):
    def __init__(self, fname, lname , year):
        super().__init__(fname, lname)
        self.graduateday = year 
    def welcome (self):
            print ("welcome ," , self.fname , self.lname , "to the class of" , self.graduateday)

x = Student("na" , "rakk" , 2027)
print (x.welcome())
