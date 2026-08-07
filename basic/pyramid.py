'''for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")

    for k in range(4, i, -1):
        print(" ", end="")

    for s in range(4, i, -1):
        print(" ", end="")

    for a in range(i, 0, -1):
        print(a, end="")

    print()
    



for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")

    for s in range(0, 2*(4-i), 1):
        print(" ", end="")

    for a in range(i, 0, -1):
        print(a, end="")
    
    print()
'''





    
for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")

    for s in range(0, (2*(4-i))-1, 1):
        print(" ", end="")
    if i==4:
    	for j in range(i-1,0,-1):
    		print(j, end="")
    	print()
    	continue

    for j in range(i, 0, -1):
        print(j, end="")
    print()












    
for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print(j, end="")

    for s in range(0, (2*(4-i))-1, 1):
        print(" ", end="")
    if i==4:
    	c=i-1
    else:
    	c=i

    for j in range(c, 0, -1):
        print(j, end="")
    print()