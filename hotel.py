s=int(input())
e=int(input())
m=int(input())
count=e-s

if m<1 or m>12:
    print("Invalid month")
elif m==1 or m==12:
    print(count*1200)
elif m>=3 and m<=7:
    print(count*1000)
elif m==2 or m>=8 and m<=11:
    print(count*900)
  