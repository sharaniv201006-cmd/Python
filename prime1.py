n = int(input())
count = 0
i = 100

while count < n:
    i += 1
    c = 0

    for j in range(1, i+1):
        if i % j == 0:
            c += 1

    if c == 2:
        print(i)
        count += 1