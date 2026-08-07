'''class Student:
    def __init__(self,n,r):   #parameter constructor   but in java and c++ constructor same as classname
        self.name=n # instance variable or  object data 
        self.rollno=r
    def show(self):
        print("my name=",self.name)
        print("my rollno=",self.rollno)
s=Student("muna",1) # object create  go to  constrcutor 
s1=Student("kuna",2)
s.show()
s1.show()'''





class Student:
    def __init__(self,n,r):   #parameter constructor   but in java and c++ constructor same as classname
        self.name=n # instance variable or  object data 
        self.rollno=r
    def show(self):
        print("my name=",self.name)
        print("my rollno=",self.rollno)
print("enter student name :")
n=input()
print("enter student name and rollno:")
r=int(input())
s=Student(n,r)
s.show()