n = 21
p=n
s=0
while(n>0):
    s+=n%10
    n=n//10
if(p%s==0):
    print("Harshad number")
else:
    print("Not harshad number")
