# units=int(input("Enter the units:"))
# if units <=100:
#     bill=units*1
# elif units<=200:
#     bill=(100 * 1)+(units - 100)*2 
# else:
#     bill=(100 *1) + (100 *2)+(units-200)*3
# print(bill)

# # units=int(input("Enter the units:"))
# if units <=100:
#     bill=units*1
# elif units<=200:
#     bill=(100*1)+(units-100)*2
# else:
#     bill=(100*1)+(100*2)+(units-200)*3
# print(bill)

# user_name=input("Enter the name:")
# password=int(input("Enter the password:"))
# if user_name=="dinesh" and password==123:
#     print("login sucessfully")
# else: 
#     print("failed")
# num=123
# if num .isalpha():
#     print("names")
# elif num.isdigit():
#     print("digit")
# else:
#     print("special ")


# n=int(input("Enter the Number:"))
# for i in range(1,n+1):
#     print(i)

# for i in range(2,51,2):
#     print(i)


# n=int(input("Enter the number:"))
# total=0
# for i in range(1,n+1):
#     total+=i
# print(total)


# list=[1,2,3,4,5,6,7]
# even=odd=0
# for i in list:
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(even)
# print(odd)


# num=1234
# count=0
# while num>0:
#     count+=1
#     num//=10
# print(count)

#  


# num="dinesh"
# tep=num
# d=num[::-1]
# if tep==d:
#     print("fibonanic")
# else:
#     print("not a f")

# num=1234
# temp=num
# num.rev()
# print(num)



# v=[1,3,4,2,5,6,7,8,9]
# # plist=[1,22,44,45,67,8,"dinesh"]rint(v[-2])
# # print(v[0:5:2]) 


# list.append("reddy")
# print(list)

# list=[1,22,44,1,45,67,8,"dinesh"]
# list.extend([1,2,3,4,5,])
# print(list)
# print(list.count(1))
# list.remove(22)
# print(list)
# list.pop(1)
# print(list)
# list.index(45)
# print(list.index([2,1]))

# dinesh=[]
# dinesh=list()
# print(type(dinesh))
# dinesh=[1,2,3,44,5,33,65,"dinesh"]


# dinesh=[2,2.2,3,5.6,6,7,8]
# # print(dinesh[2])
# # print(dinesh[-1])

# dinesh_reddy=[22,44,55,65,77,23,56,78,99,"dinesh"]
# print(dinesh_reddy[-2])
 
# print(dinesh_reddy[0:5:2])

# print(dinesh_reddy[-8:-1:-2]) 
# 

dinesh=[22,44,55,65,77,23,55,78,99,55,"dinesh"]
# dinesh.append("reddy")
# print(dinesh)
# dinesh.append([122,4])
# print(dinesh)
# dinesh.extend([122,33,44])
# print(dinesh)
# print(dinesh.count(55))
# print(dinesh.index(77))
# print(len(dinesh))
# print(dinesh.index[3:][55])
# for i in range(len(dinesh)):
#     if dinesh[i]==55:
#         print(i+55)
# count=0
# for i in range(len(dinesh)):
#     if dinesh[i]==55:
#         count+=1
#         if count==2:
#             print(i)
#             break

# count=0
# for i in range(len(dinesh)):
#     if dinesh[i]==55:
#         count+=1
#         if count==3:
#             print(i)
# count=0
# for i in range(len(dinesh)):
#     if dinesh[i]==55:
#         count+=1
#         if count==3:
#             print(i)


# first_index=dinesh.index(55)
# third_index=dinesh.index(55,first_index+1)
# second_index=dinesh.index(55,third_index+1)
# print(second_index)

# first_index=dinesh.index(55)
# second_index=dinesh.index(55,first_index+1)
# third_index=dinesh.index(55,second_index+1)
# print(third_index)

# count=0
# for i in range(len(dinesh)):
#     if dinesh[i]==55:
#         count+=1
#         if count==3:
#             print(i)


# dinesh.clear[3:7]
# print(dinesh)

# a=dinesh
# print(a==dinesh)
# print(id(dinesh))

# list=[121]
# temp=list
# d=list.reverse()
# if temp==list:
#     print("amstrong")
# else:
#     print("not")


# l=[1,2,3.4,5,1,4,6,1]
# first_index=l.index(1)
# second_index=l.index(1,first_index+1)
# third_index=l.index(1,second_index+1)
# print(third_index)

# l=[1,2,3,4,1,5,6,7,1]
# count=0
# for i in range(len(l)):
#     if l[i]==1:
#         count+=1
#         if count==3:
#             print(i)
    
# list=[1,2,3,4]
# rev=[]
# for i in list:
#     rev=[i] + rev
# print(rev)

# list=[1,2,3,4]
# list.reverse()
# print(list)

#list=[1,2,3,4,5,6,7,8,7,6]
# dup=[]
# for i in list:
#     if list.count(i)>1 and i not in dup:
#         dup.append(i)
# print(dup)

# num=1221
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num//=10
# print(rev)

# list=[1,2,3,1,1,1]
# dup=[]
# for i in list :
#     if list.count(i) > 1 and i not in list :
#         dup.append(i)
# print(dup)


# def add(a,b):
#     return a+b
# print(add(5,6))

# def even_odd(num):
#     if num%2==0:
#         return "EVEN"
#     else:
#         return "ODD"
# num=int(input("Enter thr number:"))
# result=even_odd(num)
# print(result)

# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#     return fact
# print(factorial(5))
# def add(a,b):
#     print(a+b)

# def dinesh(**name):
#     print(name)
# dinesh(name="dinesh",age="22")
# def add(a,b):
#     print(a+b)
# def sub(a,b):
#     print(a-b)
# def mul(a,b):
#     print(a*b)

add=lambda a,b:a+b
print(list(5,6))