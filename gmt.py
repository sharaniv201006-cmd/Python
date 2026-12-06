gmt=int(input())
if gmt>1830:
    ist=gmt-1830
    print(ist)
else:
    ist=gmt+530
    print(ist)