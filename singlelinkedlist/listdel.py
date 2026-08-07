L=[1,1,1,3,3,2,4,4,4,3,3,1,1,2,2,4,4,4]
"""result = []
for x in l:
    if x not in result:
        result.append(x)
print(result)"""
i=0
c=0
while i<len(L)-c-1:
	if L[i]==L[i+1]:
		j=i+1
		while(j<len(L)-c-1):
			L[j]=L[j+1]
			j=j+1
		c=c+1
		i=i-1
	i=i+1

"""for i in range(c):
	L.pop()
"""
L=L[0:len(L)-c]
print(L)


