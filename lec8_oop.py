# # class contain attribute and function for instance (object)
# # class contain attribute and function for class
# class Person :
#     length = 180
#     count = 0
#     def __init__(self , name , age , gender):
#         self.name = name
#         self.age = age
#         self.gender = gender
#         Person.count +=1
    
#     def info(self):
#         return f"My name is{self.name} , age is {self.age} and gender is {self.gender}"

#     @classmethod
#     def change_length(cls , val):
#         return cls.length - val
    
#     @classmethod
#     def chow_counter(cls) :
#         return f"Total number of instance is {cls.count}"
    
#     @staticmethod
#     def wellcome():
#         print("Elcome in Person class")

# class Employee(Person) :
#     def __init__(self , name , age , gender , salary):
#         Person.__init__(self , name , age , gender)
#         # super().__init__(name , age , gender)
#         self.salary = salary
#     # override 
#     def info(self):
#         return f"My name is{self.name} , age is {self.age} and gender is {self.gender} and salary is : {self.salary}"
    
# p1 = Person("yahya" , 25 , "male")
# p2 = Person("mohammed" , 27 , "male")
# print(p1.info())
# print(p2.info())
# print(Person.change_length(-20))
# print(Person.chow_counter())
# Person.wellcome()
# employee1 = Employee("samar" , 25 , "Female" , 2000)
# person1 = Person("yahya" , 25 , "male")
# polymorphesim "تعدد الأوجه "
# print(employee1.info())
# print(person1.info())
# x = "xx"
# y = "yy"
# print(type(y))
# print( x + y)
# abstract class "الكلاس المجرد "
from abc import ABCMeta , abstractmethod
class Programming(metaclass = ABCMeta):
    @abstractmethod 
    def has_oop(self):
        pass

class Python(Programming):
    def __init__(self , oop):
        super().__init__()
        self.oop = oop
    def has_oop(self):
        if self.oop == True : 
            return True
        else : 
            return False

class CSharp(Programming):
    # _name = "yahya" #protected
    __age = 25 # private 
    def __init__(self , oop):
        super().__init__()
        self.oop = oop
    def has_oop(self):
        if self.oop == True : 
            return True
        else : 
            return False
    # Getter
    @classmethod
    def get_age(cls) :
        return cls.__age
    # Setter
    def set_age(cls , new_age):
        cls.__age = new_age
python1 = Python(True)
csharp = CSharp(False)
print(csharp.has_oop())
# public , protected , private