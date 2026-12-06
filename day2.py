m=float(input())
if m>100 or m<0:
    print("Invalid")
elif m>=90:
    print("A")
elif m>=80 and m<90:
    print("B")
elif m>=70 and m<80:
    print("C")
elif m>=60 and m<70:
    print("D")
elif m<60:
    print("E")