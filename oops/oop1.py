'''

class Student:
    clg="iter"  #class variable common for all object
    def __init__(self,name,rollno):   
        self.name=name # instance variable  object data 
        self.rollno=rollno
s=Student("ram",1) # object create  got where constrcutor 
print("my name=",s.name)
print("my rollno=",s.rollno)
print("clg name=",s.clg)
s1=Student("sita",2)
print("my name=",s1.name)
print("my rollno=",s1.rollno)
print("clg name=",s1.clg)

'''

class Employee:
    company="micro"  #class variable common for all object
    def __init__(self,Ename,Eid,Edesignation,Esalary):   
        self.Ename=Ename # instance variable  object data 
        self.Eid=Eid
        self.Edesignation=Edesignation
        self.Esalary=Esalary
    def show(self):
    	print("Employee name=",self.Ename)
    	print("Employee id=",self.Eid)
    	print("Employee designation=",self.Edesignation)
    	print("Employee salary= ",self.Esalary)
    	print("Employee company name= ",self.company)


E1=Employee("swat",1234,"Manager","30,000")
E1.show()
E2=Employee("abhinav",8566,"Hr","10,000")
E2.show()






