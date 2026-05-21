# def divide_nums():
#     try:
#         num=int(input("enter the numerator:"))
#         num2=int(input("enter the denominator:"))
#         result=num/num2
#     except ZeroDivisionError:
#         print("error: cannot divided by zero")
#     except ValueError:
#         print("error: please enter valid integers")
#     else:
#         print("Result:", result)

# divide_nums()


# def mul_nums():
#     try:
#         num1=int (input("Enter the number:"))
#         num2=int(input("Enter the number2:"))
#         result=(num1*num2)
#     except ValueError :
#         print("error:please enter the valid number")
#     else:
#         print("Result:",result)
# mul_nums()


# file=open("demo.txt","a")
# c=file.write("this is my  apprnd function")
# file.close()

# with open ("demo.txt","r+") as fd:
#     print(fd.tell())
#     print(fd.read())
#     print(fd.tell())


# with open ("demo.txt","w+")as fd:
#     print(fd.tell())
#     c=fd.write("write w+")
#     print(fd.read())
#     print(fd.tell())

# with open ("demo.txt","r+") as fd:
#     fd.write("new text.")

# with open ("demo.txt","r") as fd:
#     print(fd.tell())
#     fd.read(3)
#     print(fd.tell())
#     fd.seek(0)
#     print(fd.tell())
#     fd.close

file=open("demo.txt","r+")       
con=file.read()
v=str(con)
print(v)
f=v.split()
print(f)
f.insert(2,"dinesh")
print(file.tell())
file.close()
file=open("demo.txt","w")
print(f)
for i in f:
    file.writelines ([i])
    