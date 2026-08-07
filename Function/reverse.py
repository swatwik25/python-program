'''def rev(n):
	a=0
	while(n!=0):
		s=n%10
		n=n//10
		a=a*10+s
		rev(n)
	return a
print(rev(2348))'''
'''
def rev(n):
    if n != 0:
        print(n % 10, end="")
        rev(n // 10)

rev(43587)


'''





a = 0
def rev(n):
    global a
    if n == 0:
        return a
    s = n % 10
    a = a * 10 + s
    return rev(n // 10)
print(rev(43587))



