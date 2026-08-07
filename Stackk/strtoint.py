def toint(s):
	sum=0
	i=0
	while i<len(s):
		r=s[i]
		if r>='0' and r<='9':
			x=ord(r)-48
			sum=sum*10+x
		i=i+1
	return sum

strn="245"
print(int(strn))
print(toint(strn))
