import threading
from threading import *
from time import sleep

# class first_threding(Thread):
#     def run(self):
#         for i in range(1,10):
#             print(i,'This is 1st threading')
#             sleep(1)
# class second_threading(Thread):
#     def run(self):
#         for i in range(1,10):
#             print(i,'This is 2nd threading')
#             sleep(1)
# t1=first_threding()
# t2=second_threading()
# t1.start()
# print(t1.is_alive())
# t2.start()
# print(t2.is_alive())
# t1.join()
# t2.join()
# print(t1.is_alive())
# print(t2.is_alive())


# print(threading.current_thread().getName(
    
# class dinesh_reddy(Thread):
#     def run(self):
#         for i in range(1,10):
#             print(i,"This is Dineshreddy")
#             sleep(1)
# class mahendra_reddy(Thread):
#     def run(self):
#         for i in range(1,10):
#             print(i,"Mahendrareddy")
#             sleep(1)
# t1=dinesh_reddy()
# t2=mahendra_reddy()
# t1.start()
# print(t1.is_alive())
# t2.start()
# print(t1.is_alive())
# t1.join()
# t2.join()
# print(t1.is_alive())
# print(t2.is_alive())

# f='python \nprogramming'
# print(f)
# f=r"python \n programming"
# print(f)

import re
address="78 hi 11 89 main,4th cross,123,road,marathalli,5678 banglore,560023 67893"
# add_noss=re.findall(R'\d+',address)
# print(f'sorting the only nums from address{add_noss}')
# add_din=re.findall(r'\d{2}',address)
# print(f'sorting the only nums from address{add_din}')
# add_digs=re.findall(r'\d{1,6}',address)
# print(f'sorting only nums{add_digs}')
# 
# 
# '''
s='''
<html>
<head>
<title> Current IP Address Allocations
</title>
</head>
<body>
IP Address are 172.45.78.109
LookBack Address:127.0.0.1
Computer 1:10.67.89.101
Computer 2:11.67.98.102
Computer 3:12.68.98.102
</body>
</html>
'''

# ip_s=re.findall(r'\d{1,3}.\d{1,3}.\d{1,3}.\d{1,3}',s)
# print(f'ip addresssare-:{ip_s}')

# ip_s1=re.findall(r'1[0-1].\d{1,3}.\d{1,3}.\d{1,3}',s)
# print(f'ip Address num-:{ip_s1}')

matches=re.findall(r'[A-Z][a-z]+\s\d{1,2}',"these are the match dates  June  24,August 9,Dec 12")
print(f'gives Month Date format-{matches}')