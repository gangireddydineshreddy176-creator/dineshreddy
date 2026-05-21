# python program to check if a number positive ,negative or zero
# +,-,0

# num=float(input("Enter the num:"))
# if num>0:
#     print("positive number")
# elif num==0:
#     print("zero")
# else:
#     print("negative")


# check if the number is even or odd 

# num=int(input("Enter the number:"))
# if num%2==0:
#     print("{0} is Even".format(num))
# else:
#     print("{0} is odd".format(num))


# leap year

# def check_year(year):
#     return (((year %4==0) and (year %100!=0)) or (year %400==0))
# mum=int(input("enter the number:"))
# if (check_year(mum)):
#     print("this is leap year")
# else:
#     print("not a leap year")


# num=float(input("enter the num:"))
# if num>0:
#     print("this is a positive number")
# elif num==0:
#     print("this is zero")
# else:
#     print("this is negative number")

# num=int(input("enter the num:"))
# if num%2==0:
#     print("{0} is even".format(num))
# else:
#     print("{0} is odd".format(num))

# def check_year(year):
#     return (((year %4==0) and (year %100 !=100)) or (year%400==0))
# num=int(input("Enter the year:"))
# if (check_year(num)):
#     print("this is leap year")
# else:
#     print("this is not a leap year")



# check the positive number
 
# num=float(input("Enter the number:"))
# if num >0 :
#     print("{} is positive".format (num))
# elif  num==0:
#     print("{} is zero". format(num))
# else:
#     print("{} is negative".format(num))

# even or odd

# num=int(input("Enter the num:"))
# if num%2==0:
#     print("{} is Even".format(num))
# else:
#     print("{} is ODD".format (num))
    

# def check_year(year):
#     return (((year%4==0) and(year%100!=0)) or (year%400==0))
# year=int(input("Enter the year:"))
# if (check_year(year)):
#     print("its a leap year")
# else:
#     print("not a leap year")


# l=[1,2,3,4,5]
# print(max(l))

# num1=float(input("Enter the number:"))
# num2=float(input("Enter the number:"))
# num3=float(input("Enter the number:"))

# if (num1>num2) and (num1>num3):
#     largest=num1
# elif (num2>num1) and (num2>num3):
#     largest=num2
# else:
#     largest=num3
# print(largest)
# def get_permutation(string,i=0):
#     if i==len(string):
#        print("".join(string))
#         for j in range(i,len(string)):
#         words=[c for c in string]
#         words=[i],words[j]=words[j],[i]
#         get_permutation(words,i+1)
# get_permutation('run')


# def get_permutation(string,i=0):
#     if i==len(string):
#         print("".join(string))
#     for j in range(i,len(string)):
#         words=[c for c in string]
#         words[i],words[j]=words[j],words[i]
#         get_permutation(words,i+1)
# get_permutation('run')
        
        
        
# def get_permutation(string,i=0):
#     if i ==len(string):
#         print("".join string)
    
    
    
    
# def get_permutations(string,i=0):
#     if i==len(string):
#         print("".join(string))
#         for j in range(i,len(string)):
#             words=[c for c in string]
#             words[i],words[j]=words[j],words[i]
#             get_permutations(words,i+1)
# get_permutations('run')

        
        
# def get_permutation(string,i=0):
#     if i==len(string):
#         print("".join(string))
#      for j in range(i,len(string)):
#          words=[c for c in string]
#          words[i],words[j]=words[j],words[i]
#             get_permutation(words,i+1)
# get_permutation('run')


def get_permutation(string,i=0):
    if i ==len(string):
        print("".join(string))
    for j in range (i,len(string)):
        words=[c for c in string]
        words[i],words[j]=words[j],words[i]
        get_permutation(words,i+1)
get_permutation('run')
