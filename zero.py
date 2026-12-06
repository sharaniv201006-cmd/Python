l=list(map(int,input().split()))
n=[]
for i in l:
    if i==0:
        n.insert(0,i)
    else:
        n.append(i)
print(n)