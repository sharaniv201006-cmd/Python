t1 = input()

h = int(t1[0:2])
m = t1[2:4]
a = t1[4:6]

if a == "am":
    if h == 12:
        h = 0
    print(f"{h:02d}{m}")

elif a == "pm":
    if h != 12:
        h += 12
    print(f"{h:02d}{m}")

else:
    print("invalid") 