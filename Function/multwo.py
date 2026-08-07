print("without recursuion ")
def mul(x,y):
	s=0
	while y!=0:
		s=s+x
		y=y-1

	return s
print(mul(2,3))


print("with recursion")
s=0
def mul(x,y):
	global s
	if y!=0:
		s=s+x
		mul(x,y-1)

	return s
print(mul(2,3))



