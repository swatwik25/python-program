def operand(i):
    if ('a' <= i <= 'z') or ('A' <= i <= 'Z') or ('0' <= i <= '9'):
        return True
    return False
def precident(i):
	if i=='^':
		return 3
	elif i=='*'or i=='/':
			return 2
	else:
		return 1
def operator(i):
    if i=='+'or i=='-'or i=='*'or i=='/'or i=='^' :
    	print("precidence",precident(i))
    	return True
    return False
ch=input("enter a ch ")
print("operand: ",operand(ch))
print( "operator: ",operator(ch))