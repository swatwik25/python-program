import numpy as np
"""
---------------------------------------
a=np.array([[1,2,3],[4,5,6]])
print(type(a))
print(a.ndim)  # return dimension
print(a.size)  # number of element
print(a.shape)   #both the dimension of array
print(a.dtype)

a=np.ones((2,3))  # all one array
print(a)

a=np.empty((2,2))   # all 0 array
print(a)
------------------------------------------

a=np.array([10,20,30,40,50])

print(a[0])
print(a[-1])
print(a[1:4])
----------------------------------
a=np.array([[1,2,3],
            [4,5,6]])
print(a[1,2])
print(a[1])
print(a[:,1])
---------------------------------
a=np.arange(18)
b=a.reshape(3,6)
print(b)
print(b.flatten())
print(b.ravel())# print in one line
print(b.T)  #transpose


---------------------------------
a=np.array([10,20,30])

for i in a:
    print(i)

--------------------------------------
a=np.array([[1,2],
            [3,4]])

for row in a:
    print(row)

for x in np.nditer(a):  # used to print all the ele. of 2d array one by one
    print(x)
---------------------------------------
"""
a=np.array([1,2,3])
b=np.array([4,5,6])
print(a+b)            #  [5 7 9]  Add all the element of array
print(a-b)            #  [-3 -3 -3]   sub "  "  "  "
print(a*b)            #  [ 4 10 18]  mul "  "  "  "
print(a/b)            #  [0.25 0.4  0.5 ]  divide "  "  "  "
print(a**2)           #  [1 4 9] square all the element of "a"
print(np.sqrt(a))     #[1.     1.41421356 1.73205081] sqrt. of each ele. of a
print(np.sum(a))      # 6  (sum of all ele)
print(np.mean(a))     #2.0 (float value)(mean of all ele.)
print(np.max(a))      #3 maximum]
print(np.std(a))      # 0.816496580927726   (standard division)
print(np.min(a))      # 1 minimum
"""
------------------------------------------------------------------------------

a=np.array([1,2,3])

print(np.sin(a))      #    [0.84147098 0.90929743 0.14112001]    sin value of all ele
print(np.cos(a))      #  [ 0.54030231 -0.41614684 -0.9899925 ] cos value of each ele
print(np.tan(a))      # [ 1.55740772 -2.18503986 -0.14254654] tan of each ele.

print(np.exp(a))      #  [ 2.71828183  7.3890561  20.08553692]
print(np.log(a))      #  [0.         0.69314718 1.09861229]  
print(np.abs(a))      #  1 2 3  absolute value
 -----------------------------------------------------------------------------------------

print(np.random.randint(1,100))  # a random integer btw 1 to 100
print(np.random.randint(1,10,size=(3,3)))  # a random 3X3 matrix with ele. btw. 1 to 10

print(np.random.rand(2,2))  # a randon 2X2 matrix by any random number
print(np.random.randn(5))  # dont know :(

a=np.array([1,2,3,4,5])

np.random.shuffle(a) # shuffel the element

print(a)


#---------------------------------------------------------
sorting
___________

a=np.array([8,2,6,1])

print(np.sort(a))  #acending order

a=np.array([[5,2],[9,1]])

print(np.sort(a))

--------------------------------------------------------

searching
__________

a=np.array([10,20,30,20])

print(np.where(a==20))
----------------------------------------------------


  ----------------------------
@ SOME VERY IMPORTANT QUESTION @
  ----------------------------
Q1 create a numpy array
import numpy as np

a=np.array([10,20,30,40])
print(a)
----------------------------------------

Q2 find sum avg
a=np.array([5,10,15,20])

print("Sum =",np.sum(a))
print("Average =",np.mean(a))
-------------------------------------------

Q3 find even odd
a=np.array([1,2,3,4,5,6,7,8])

print(a[a%2==0])
------------------------------------------
Q4 search an ele

a=np.array([1,2,3,4,5,6,7,8])

print(a[a%2==0])
-----------------------------------------
Q5 find determinant

A=np.array([[2,3],
            [1,4]])

print(np.linalg.det(A))
------------------------------------------------

"""
