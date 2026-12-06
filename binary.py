n = int(input())

b = bin(n)
count = 0

for i in b:
    if i == '1':
        count += 1

print(count)