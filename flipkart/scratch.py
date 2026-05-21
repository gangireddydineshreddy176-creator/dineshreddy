l1=[1,2,3,4]
l2=[10,20,30,40]
def function(x):
     return l1*l2`
result=list(map(lambda x,y:x*y,l1,l2))
print(result)