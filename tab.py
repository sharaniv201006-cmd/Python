n=int(input())
a=[]
for i in range(1,n+1):
    v=10*i
    k=v/2
    a.append(v)
    if len(a)==n:
        break;
    a.append(k)
    if len(a)==n:
        break;
print(a)
