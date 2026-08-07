front=-1
rear=-1
max=5
arr=[0]*5
def enqueuer(ele):      #insert rear
	global front,rear
	if front==(rear+1)%max:

		print("cequeue overflow")
		return
	if front==-1:
		front=0
	rear=(rear+1)%max
	arr[rear]=ele
	print(ele,"\tdata insert")
def enqueuef(ele):
	global front,rear
	if front==(rear+1)%max:
		print("cequeue overflow")
		return
	if front==0:
		front=max
	front=(front-1)%max
	arr[front]=ele
	print(ele,"\tdata insert")
def dequeuef():        # del front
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
def dequeuer():        # del front
	global front,rear
	if front==-1:
		print("no element")
		return
	print("delete element=",arr[rear])
	if front==rear:
		front=-1
		rear=-1
		return
	rear=(rear-1)%max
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
choice=int(input("enter your choice: 1:addr  \n 2:delete \n 3:peek \n 4:display\n 5:addf\n 6:delr \n 7:end"))
while choice!=7:
	if choice==1:
		ele=int(input("enter the element :"))
		enqueuer(ele)
	elif choice==2:
		dequeue()
	elif choice==3:
		peek()
	elif choice==4:
		display()
	elif choice==5:
		ele=int(input("enter the element :"))
		enqueuef(ele)
	elif choice==6:
		dequeuer()
	else:
		break	
	choice=int(input("enter your choice :"))
				