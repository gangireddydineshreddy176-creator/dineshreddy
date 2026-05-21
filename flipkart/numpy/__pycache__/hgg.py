# num=int(input("Enter the number:"))
# if num>0:
#     print("positive number")
# elif num==0:
#     print("ZERO")
# else:
#     print("negative")


# num=int(input("Enter the number:"))
# if num%2==0:
#     print("{}is EVEN".format(num))
# else:
#     print("{} is odd".format(num))

# def check_leap(year):
#     return(((year%4==0)and(year%100!=0))or(year%400==0))
# num=int(input("Enter the year:"))
# if(check_leap(num)):
#     print("leap year")
# else:
#     print("not a leap year")

# l=[55,66,44,55]
# print(max(l))

# num1=float(input("Enter the num:"))
# num2=float(input("enter the num:"))
# num3=float(input("Enter the num:"))
# if (num1> num2) and(num1>num3):
#     largest=num1
# elif (num2>num1)and(num2>num3):
#     largest=num2
# else:
#     largest=num3
# print(largestdef_get

def get_permutation(string,i=0):
    if i==len(string):
        print("".join(string))
    for j in range(i,len(string)):
        words=[c for c in string]
        words[i],words[j]=words[j],words[i]
        get_permutation(words,i+1)
get_permutation("run")

# def get_permutation(string,i=0):
#     if i ==len(string):
#         print("".join(string))
#     for j in range (i,len(string)):
#         words=[c for c in string]
#         words[i],words[j]=words[j],words[i]
#         get_permutation(words,i+1)
# get_permutation('run')   




def get_permutations(string,i=0):
    if i ==len(string):
        print("".join(string))
    for j in range(i,len(string)):
        words=[c for c in string]
        words[i],words[j]=words[j],words[i]
        get_permutation(words,i+1)
get_permutation('run')
        
    
    
