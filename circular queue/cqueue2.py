front=-1
rear=-1
max=5
arr=[0]*5
def enqueue(ele):
	global front,rear
	if front==(rear+1)%max:

		print("cequeue overflow")
		return
	if front==-1:
		front=0
	rear=(rear+1)%max
	arr[rear]=ele
	print(ele,"\tdata insert")
def dequeue():
	global front,rear
	if front==-1:
		print("no element")
		return
	print("delete element=",arr[front])
	arr[front]=0
	if front==rear:
		front=-1
		rear=-1
		return

	front=(front+1)%max
def peek():
	global front
	if front==-1:
		print("no element")
		return
	print("top element=",arr[front])
def display():
	global front,rear
	if front==-1:
		print("no element")
		return
	i=front
	while i!=rear:
		print(arr[i])
		i=(i+1)%max
	print(arr[i])
choice=int(input("enter your choice: 1:add \n 2:delete \n 3:peek \n 4:display\n 5:end"))
while choice!=5:

	if choice==1:
		ele=int(input("enter the element :"))
		enqueue(ele)
	elif choice==2:
		dequeue()
	elif choice==3:
		peek()
	elif choice==4:
		display()
	else:
		break	
	choice=int(input("enter your choice :"))
				