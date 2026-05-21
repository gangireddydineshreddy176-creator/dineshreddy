c=0
s=0
for i in range(1,100):
    if i%2==0:
        s=s+i
        c=c+1
print(f"{s/c:.2f}")