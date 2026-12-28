n=int(input("enter a number:"))
total=0
s=0
while n > 0:
    s += n %10
    n//=10
    print("sum=",s)