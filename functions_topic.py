# a,b,c=12
# print(a)

# print(2**3**2)
# print("5"+5)

# def suresh():
#     print("this is function") 
# suresh()

# def dinesh(aa):
#     print("this is function",aa)
# dinesh(100)

# def dinesh(*a):
#     print(a)
# dinesh(100,200)


# def dinesh(a,b):
#     print(a+b)
# dinesh(2,3)
# dinesh(3,4)
    
# def dinesh(name):
#     print("hii",name)
# n=input("Enter the name:")
# dinesh(n)

# def dinesh(*name):
#     print("hii",name)
# dinesh(1,2,3,4,5,)    

# # def dinesh(**name):
#     print("hii",name)
# dinesh(name="ram",age=20)  
    
    
# def outer_function():
#     print("this is outer function")
#     def inner_function():
#         print("this is inner function")
#     inner_function()
# outer_function()

# def add(a,b):
#     result=(a+b)
#     return(result)
# def sub(a,b):
#     print(a-b)
# def mul(a,b):
#     print(a*b)
# add (5,6)

# def sum(a,b):
#     d=a+b
#     print(d)
#     return d
# sum (5,6)
# sum (8

# def cal_sum(a,b):
#     return a+b
# sum=cal_sum(1,2)
# print(sum)



# def print_hello():
#     print("hello")
# output=print_hello()
# print(output)  

# def cal_ave(a,b,c):
#     sum=a+b+c
#     avg=sum /3
#     print(avg)
#     return avg
# cal_ave(20,30,50)

# print("dineshreddy",end="")
# print("gangireddy")


# cites=["delhi","mumbai","pune"]
# c
# def print_len(list):
#     print(len(list))
# print_len(cites)
# print_len(heroes)

# ites=["delhi","mumbai","pune"]
# heroes=["aa","pb","rc"]
# def print_len(list):
#     print(len(list))
    
# def print_list(list):
#     for i in list:
#         print(i,end=' ')
# print_list(heroes)

# n=5

# def cal_fact(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact *=i
#     print(fact)
# cal_fact(5)

# def convert(usd_valid):
#     inr_valid= 83* usd_valid
#     print(usd_valid ,"usd=",inr_valid)
# convert(100)

# d=int(input("enter the value:"))
# for i in range(1,11):
#     print(d,"x",i,"=",d*i)
    
    
# def value(a):
#     for i in range(1,11):
#         print(a,"x",i,"=",a*i)
# value(5)

# def function(a):
#     function=a%2
#     if function==0:
#         print("even")
#     else:
#         print("odd")
# function(8)

# def add(a,b):
#     sum=a+b
#     return a+b
# a=int(6)
# b=int(5)
# print(add(a,b))

# a= input("DINESH REDDY'S CALCULATOR")
# s='''
#   1.add
#   2.suB
#   3.mul
#   4.div
# '''
# def calculator(a,b):
#     while True:
#         print(s)
#         option=int(input("enter the option:"))
#         if option ==1:
#             print(a+b)
#         elif option==2:
#                     print(a-b)
#         elif option==3:
#                     print(a*b)
#         elif option==4:
#                     print(a/b)
#         elif option==5:
#                     print(a%b)
#         elif option==6:
#             print("incorrect")    
#         else:
#             break
# calculator(200,50)
    
    
    
# def add(a,b):
#     return a+b
# def sub(a,b):
#     return a-b
# def mul(a,b):
#     return a*b
# def div(a,b):
#     if b==0:
#         return 'error'
#     return a/b
# print("simple calculator")
# print("select operation:")
# print("1,add")
# print("2,sub")
# print("3,mul")
# print("4,div")

# choice=input("enter choice(1/2/3/4): ")
# num1=float(input("enter the num1:"))
# num2=float(input("enter the num2:"))

# if choice == '1':
#     print("result:",add(num1,num2))
# elif choice == '2':
#     print("result:",sub(num1,num2))
# elif choice == '3':
#     print("result:",mul(num1,num2))
# elif choice== '4':
#     print("result:",div(num1,num2))
# else:
#     print("not valid")
    
# a=[13,13,14,16,18,19,20]
# def my_function(x):
#     if x<18:
#         return False
#     else:
#         return True
# adults=filter(my_function,a)
# print(list(adults))

