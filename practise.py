# hemanth =20
# print(hemanth)

# 
# a=b=c=100
# print(a)
# print(a,b,c)

# a=1,2,3,4
# print(a)
# a,b,c=1
# print(a,b,c)

# a=10
# b=10
# print(id(a))
# print(id(b))

# data types

# a=12
# print(type(a))
# a=-12
# print(type(a))

# a=2.23
# print(type(a))

# a=1+2j
# print(type(a))

# a=True
# print(type(a))

# a=1
# b=2.2
# c=True
# d=2+2j
# print(type(a),type(b),type(c),type(d))


# d=int(input("enter the something:"))
# print(d)
# print(type(d)) 


# simple intrest  si=(pxrxt)/100
# p=int(input("enter the principal amount:"))
# r=float(input("enter the rate of%:"))
# t=int(input("enter the time period:"))
# si=(p*r*t)/100
# print("simple intrest:" ,si+p)

#ci=px(1+r/100)**t
# p=int(input("enter the principal amount:"))
# r=float(input("enter the rateof%:"))
# t=int(input("enter the time period:"))
# ci=p** pow((1+r/100),t)
# print("compound intrest:",ci)

# (a+b)**2 =a**2+b**2+2*a*b
# a=int(input("enter the value of a:"))
# b=int(input("enter the value of b:"))
# result=(a*a)+(b*b)+(2*a*b)
# print(result)


#conditional statement

#if keyword

# if 2>1:
    # print('this is if')
    
# if elif keywords
# if 2>1:
#     print('this if if')
# elif 2>1:
#     print('this is elif')

# elif
# if 2>3:
#     print('this is if')
# elif 2<3:
#     print('this is elif')

# else
# if 2>3:
#     print('this is if')
# elif 2>3:
#     print('this is  elif')
# else:
#     print('this is else')

# nested if    if with in if

# if 2>1:
#     print('this is outer if')
#     if 2>0:
#         print('this is inner if')
#     else:
#         print('inner else')
# else:
    # print('outer else')
    
# shot hand if
# if 2>1:print('this is if')

# shot hand if and else
# a=1
# b=2
# print('this is if') if a<b else print('this is else')


# for loop
# while loop
# while True:
#     print('this is loop') 

# while False:
#     print('this is loop')
# else:
#     print('this is else')
# thirumala=20
# while thirumala<40:
#     print('this is while',thirumala)
#     thirumala+=1
    
# for loop
# for i in 'dinesh':
#     print(i)
    
# for i in range(0,10,2):
#     print(i)

# for i in 'python':
#     print(i)
    
# for j in 'python':
    # if j=='t':
    #     break
    # print(j)
    # if j=='t':
    #     continue
    # print(j)
    

# if True:
#     pass

# for i in range(1,1001):
#     for j in range(1,11):
#         print(i*j,end=' ')  
    # print()
    
# for i in 'dinesh':
#     print(i,end='    ')


'''

# super market bill 
# from datetime import datetime
'''
name=input("Enter your name:")


lists='''
      Rice   Rs  20/kg
      Sugar  Rs  30/kg
      Salt   Rs  20/kg
      Oil    Rs  80/litre
      Maggi  Rs  80/eack
      Paneer Rs  100//each
      Boost  Rs  80/each
'''
price=0
pricelist=[]
totalprice=0
finalprice=0
ilist=[]
qlist=[]
plist=[]

items={"Rice":20,
        "Sugar":30,
        "Salt":20,
        "Oil":80,
        "Maggi":80,
        "Paneer":100,
        "Boost":80}

option=int(input("for list of iteams press 1:"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("if you want you buy press 1 or 2 exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("Enter your items:")
        quantity=int(input("Enter quantity:"))
        if item in items.keys():
            price=quantity*dinesh
            (items(item))
            pricelist.append(item,quantity,items,price)
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("sorry you enter item is not available")
    else:
        print("your entered wrong number")
    inp=input("can i bill the the items yes or no:")
    if inp=='yes':
        pass
        if 'finalamount'!=0:
            print(25*"=","dinesh supermarket",25*"=")
            print(28*"=","marrichetlapalem",28*"=")
            print("Name:",name,30*"=","Date:",datetime.noe())
            print(75*"-")
            print("sno",8*" ",'items',8*" ",'quantity',3*" ",'price')
            for i in range(len(pricelist)):
                print(i,8*'  ',lists[i],3*' ',qlist[i],plist[i])
                print(75*"-")
                print(50*"-",'TotalAmount:','Rs',totalprice)
                print("gst amount",50*" ",'Rs',gst)
                print(75*"-")
                print(50*" ",'finalAmount:','Rs',finalamount)
                print(75*"-")
                print(50*" ","Thanks for Visiting")
                                                              '''
   '''