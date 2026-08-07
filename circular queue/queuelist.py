class myqueue():
	def __init__(self,top):
		self.front=-1
		self.rear=-1
		self.max=top
		self.arr=[0]*self.max
	def enqueue(self,ele):
		if self.rear==self.max-1:
			print("queue overflow")
			return
		if self.front==-1:
			self.front=0
		self.rear=self.rear+1
		self.arr[self.rear]=ele
		print(ele,"\tdata insert")	
	def disp(self):
		if self.front==-1:
			print("queue empty")
		i=self.front
		while i<=self.rear:
			print(self.arr[i])
			i+=1
	def dequeue(self):
		if self.front==-1:
			print("no element")
			return
		print("delete element=",self.arr[self.front])
		if self.front==self.rear:
			self.front=-1
			self.rear=-1
			return 
		self.front=self.front+1		

q=myqueue(2)
q.enqueue(22)
q.enqueue(32)
q.disp()
q.dequeue()
q.disp()			
			