# class Students:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def display(self):
#         print("Name:",self.name)
#         print("Marks:",self.marks)
# s1=Students("dinesh",88)
# s1.display()

# class car():
#     def __init__(self,name):
#         self.name=name
#     def display(self):
#         print("Name:",self.name)
# sl=car("This is a car")
# sl.display()

# class mobiles:
#     def __init__(self,brands):
#         self.brands=brands
#     def display(self):
#         print("Brands:",self.brands)
# s1=mobiles("vivo,apple,1+,realme")
# s1.display()


# class books:
#     def __init__(self,name):
#         self.name=name
# s1=books("python")
# s2=books("java")
# print(s1.name)
# print(s2.name)

# class A:
#     def __init__(self,name ,salary):
#         self.name=name
#         self.salary=salary
#     def display(self):
#         print("name:",self.name)
#         print("salary:",self.salary)
# s1=A("dinesh",35000)
# s1.display()


# class A:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
# s1=A("dinesh",35000)
# print(s1.name)        
         
# ss

# class student():
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         return self.marks>40
# s1=student("dinesh",41)
# s2=student("dh",77)
# if s1.is_passed:
#     print(s1.name,"has passed")
# else:
#     print(s1.name,"his failed")
# if s2.is_passed:
#     print(s2.name,"his passed")
# else:
#     print(s2.name,"his failed")

# class employe():
#     companyname="infosys"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_companyname(cls,new_name):
#         cls.companyname=new_name
# el=employe("dinesh")
# e2=employe("reddy")
# print("Before changing compay")
# print(e1)
        
        

# def fun(x):
#     while True:
#         yield x 
#         yield x>x
# k=fun([3,5,6,7,8])
# print(next(k))
# print(next(k))
# k=[1,2,5,9,4,5,6]
# def gen():
#     m=-8
#     for i in k:
#         if m<i:
#             m=i
#         yield m
# g=gen()
# print(list(g))
        



# class Students:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         return self.marks >40
# s1=Students("Dinesh",35)
# s2=Students("Pulendar",70)
# s1.is_passed()
# s2.is_passed()
# if s1. is_passed():
#     print(s1.name,"has passed")
# else:
#     print(s1.name,"has failed")
# if s2. is_passed():
#     print(s2.name,"has passed")
# else:
#     print(s2.name,"has failed")


# class Students():
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         return self.marks > 40
# s1=Students("dinesh",5)
# s2=Students("puli",75)
# if s1.is_passed():
#     print(s1.name,"has passed")
# else:
#     print(s1.name,"failed")



# class Employe:
#     company_name="tech corp"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_company(cls,new_name):
#         cls.company_name=new_name
# e1=Employe("dinesh")
# e2=Employe("jrf")
# print("BEFORE CHANGE COMPANY")
# print(e1.name,e1.company_name)
# print(e2.name,e1.company_name)
# Employe.change_company("infosys")
# print("AFTER CHANGE")
# print(e1.name,e1.company_name)
# print(e2.name,e1.company_name)
        
        
        
        
# class Student():
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def is_passed(self):
#         return self.marks > 40
# s1=Student("dinesh",33)
# s2=Student("Reddy",75)
# s1.is_passed()
# s2.is_passed()
# if s1.is_passed():
#     print(s1.name,"his passed")
# else:
#     print(s1.name,"his failed")

# class Employe():
#     company_name="TECH CORP"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_company(cls,new_name):
#         cls.company_name=new_name
# E1=Employe("dinesh")
# E2=Employe("reddy")
# print("BEFORE CHANGE COMPANY")
# print(E1.name,E1.company_name)
# print(E2.name,E2.company_name)
# Employe.change_company("INFOSYS")
# print("AFTER CHANGE COMPANY")
# print(E1.name,E1.company_name)
# print(E2.name,E2.company_name)


# class Car:
#     wheels=4
#     def __init__(self,mileage):
#         self.mileage=mileage
#     def display(self):
#         print("mileage:",self.mileage)
#         print("wheels:",Car.wheels)
#     @classmethod
#     def change_wheels(cls,new_wheels):
#         cls.wheels=new_wheels
# c1=Car("20")
# c2=Car("25")
# print("BEFORE CHANGE")
# c1.display()
# c2.display()
# Car.change_wheels("8")
# c1.display()
# c2.display()


# class Mathop:
#     @staticmethod
#     def is_even(num):
#         return num%2==0
# print(Mathop.is_even(10))
# m=Mathop()
# print(m.is_even(7))



# class Mathop:
#     @staticmethod
#     def is_even(num):
#         return num%2==0
# print(Mathop.is_even(22))
# m=Mathop()
# print(m.is_even(12))

# class Temperature:
#     def __init__(self,celsius):
#         self.celsius=celsius
#     @staticmethod
#     def to_fahrenheit(celsius):
#         return(celsius*9/5)+32
#     def show_conversion(self):
#         fahrenheit=Temperature.to_fahrenheit(self.celsius)
#         print("celsiud:",self.celsius)
#         print("fahrenheit:",fahrenheit)
# t=Temperature(50)
# t.show_conversion()   