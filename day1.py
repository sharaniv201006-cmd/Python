'''n= int(input())
t = int(input())

pos = 0

for i in range(n):
    for j in range(n):
        pos += 1

        if i==0 or i == n-1 or j == 0 or j == n-1:
            color = "white"
        else:
            color = "red"

        if pos == t:
            print(color)
     
x=float(input())
y=float(input())
if (x>0 and y>0):
    print("First Quadrant")
elif (x<0 and y>0):
    print("Second Quadrant")
elif (x<0 and y<0):
    print("Third Quadrant")
elif (x>0 and y<0):
    print("Fourth Quadrant")
elif (x==0 and y==0):
    print("origin")
elif(x==0 or y>0 and y<0):
    print("Y axis")
elif(y==0 or x>0 and x<0):
    print("X axis")'''

n=int(input())
t=int(input())
if t>0 and t<=5:
    print("White")
elif t%n==1 or t%n==0:
    print("White")
elif t>n*(n-1) or t<=n:
    print("White")
else:
    print("Red")