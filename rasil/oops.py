# class employee:
#     compony="abc corp"
#     def __init__(self,name,position):
#         self.name=name
#         self.position=position

# emp1=employee("razil","manager")
# emp2=employee("john","boss")
# print(emp1.name)
# print(emp2.name,emp2.position)       


# class Employee:
#  class Company:
#    def __init__(self, cname, location):
#     self.cname = cname
#     self.location = location
#  def __init__(self, name, salary, cname, location):
#   self.name = name
#   self.salary = salary
#   self.company = Employee.Company(cname, location)
#  def display_employee(self):
#   print(f"Name: {self.name}, Salary: {self.salary}, Company: {self.company.cname}, Location: {self.company.location}")
# emp = Employee("John", 50000, "XYZ Corp", "London")
# emp.display_employee()


# class employee:
#     def __init__(self,cname,salary):
#         self.name=cname
#         self.salary=salary
#     def employee_details(self):
#         print(f"name:{self.name},salary:{self.__salary}")
#     def  updated_salary   (self,new_salary):
#         self.__salary=new_salary
# emp=employee("razil",200000) 



# class animal:
#     def __init__(self,name):
#         self.name=name
#     def sound(self):
#         print(f"name:{self.name}make sound")

# class dog(animal):
#      def  sound(self):
#          print(f"{self.name} say woof")
# a=dog("dubby")
# a.sound()



# class engine:
#     def start_engine(self):
#         print("engine started")
# class wheels:
#     def rotate(self):
#         print("wheels are rotating")
# class car(engine,wheels):
#     def drive (self):
#         print("car is driving")

# car=car()
# car.start_engine()
# car.rotate()
# car.drive()       
#


# class animal:
#     def speak(self):
#        return "some sound"
# class dog(animal):
#     def  speak(self):
#         return "woof"
# class cat(animal):
#     def  speak(self):
#         return "meow"
# def animal_sound(animal:animal):
#     return animal.speak()

# dog=dog()
# cat=cat()
# print(animal_sound(dog))
# print(animal_sound(cat))
    
#duck 

# class dog:
#     def speak(self):
#         print("woof")
# class cat:
#     def speak(self):
#         print("meow")
# class human :
#     def speak(self):
#         print("hello")
# def make_it_speak(obj):
#     obj.speak()
# for creature in [dog(),cat(),human()]:
#      make_it_speak(creature)                     
# dog=dog()
# print(make_it_speak(dog))


#abstract method

# from abc import ABC,abstractmethod
# class shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class  rectangle(shape):
#     def __init__(self,width,height):
#         self.width=width
#         self.height=height
#     def area(self):
#         return self.width*self.height
# rectangle=rectangle(10,20)        
# print(rectangle.area())



