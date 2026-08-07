import pandas as pd
import numpy as np
data = {
    "Name":["Ram","Hari","Sita"],
    "Age":[20,21,22],
    "Marks":[80,90,85]
}

df = pd.DataFrame(data)
print(df)
print("----------------------------")
'''

# Create a simple Series
s = pd.Series([10,20,30,40])
print(s)

# Create Series with custom index
s = pd.Series([100,200,300], index=["A","B","C"])
print(s)

# Access elements
print(s["A"])
print(s[0])


----------------------------------------------------------
2. CREATE DATAFRAME
----------------------------------------------------------

# From Dictionary
data = {
    "Name":["Ram","Hari","Sita"],
    "Age":[20,21,22],
    "Marks":[80,90,85]
}

df = pd.DataFrame(data)
print(df)

# From List
data = [
    ["Ram",20,80],
    ["Hari",21,90],
    ["Sita",22,85]
]

df = pd.DataFrame(data,columns=["Name","Age","Marks"])
print(df)

# From NumPy Array
arr = np.array([[1,2],[3,4],[5,6]])

df = pd.DataFrame(arr,columns=["A","B"])
print(df)

----------------------------------------------------------
4. VIEW DATA
----------------------------------------------------------
"""

data={
    "Name":["Ram","Hari","Sita","Mohan","Raju"],
    "Age":[20,21,22,23,24],
    "Marks":[80,90,85,75,95]
}

df=pd.DataFrame(data)

# First 5 rows
print(df.head())

# First 3 rows
print(df.head(3))

# Last 5 rows
print(df.tail())

# Last 2 rows
print(df.tail(2))

# Information
print(df.info())

# Shape
print(df.shape)

# Columns
print(df.columns)

# Data Types
print(df.dtypes)

# Index
print(df.index)

"""
----------------------------------------------------------
5. SELECTING COLUMNS
----------------------------------------------------------
"""

# Single Column
print(df["Name"])

# Multiple Columns
print(df[["Name","Marks"]])

"""
----------------------------------------------------------
6. SELECTING ROWS
----------------------------------------------------------
"""

# First Row
print(df.iloc[0])

# Second Row
print(df.iloc[1])

# First Three Rows
print(df[0:3])

"""
----------------------------------------------------------
7. LOC (Label Based Indexing)
----------------------------------------------------------
"""

print(df.loc[0])

print(df.loc[0:2])

print(df.loc[0:2,["Name","Marks"]])


----------------------------------------------------------
8. ILOC (Position Based Indexing)
----------------------------------------------------------

# From Dictionary

'''
print(df.iloc[0])  # print the ele. of fits member
print("-----------")
print(df.iloc[0:3]) #no erreo
print("_-----------")
print(df.iloc[0:3,0:2]) 
print("-------")
print(df.iloc[:,1])
'''
----------------------------------------------------------
9. FILTERING
----------------------------------------------------------

# Marks > 80
print(df[df["Marks"]>80])

# Age > 21
print(df[df["Age"]>21])

# Multiple Conditions
print(df[(df["Age"]>20) & (df["Marks"]>80)])

# OR Condition
print(df[(df["Age"]>22) | (df["Marks"]>90)])


----------------------------------------------------------
10. SORTING
----------------------------------------------------------


# Ascending
print(df.sort_values("Marks"))

# Descending
print(df.sort_values("Marks",ascending=False))

# Sort by Multiple Columns
print(df.sort_values(["Age","Marks"]))



#---------------------------------------
# Check Missing Values
#---------------------------------------

print(df.isnull())

#---------------------------------------
# Count Missing Values
#---------------------------------------

print(df.isnull().sum())

#---------------------------------------
# Remove Missing Values
#---------------------------------------

print(df.dropna())

#---------------------------------------
# Fill Missing Values
#---------------------------------------

print(df.fillna(0))

#---------------------------------------
# Fill Age with Mean
#---------------------------------------

df["Age"] = df["Age"].fillna(df["Age"].mean())
print(df)

#---------------------------------------
# Fill Marks with Mean
#---------------------------------------

df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
print(df)

"""
----------------------------------------------------------
12. GROUP BY
----------------------------------------------------------
"""

data={
    "Department":["IT","IT","HR","HR","Sales","Sales"],
    "Salary":[50000,60000,35000,40000,45000,48000]
}

df=pd.DataFrame(data)

print(df)

# Average Salary
print(df.groupby("Department").mean())

# Sum
print(df.groupby("Department").sum())

# Maximum
print(df.groupby("Department").max())

# Minimum
print(df.groupby("Department").min())

# Count
print(df.groupby("Department").count())

"""
----------------------------------------------------------
13. MERGE
----------------------------------------------------------
"""

df1=pd.DataFrame({
    "ID":[1,2,3],
    "Name":["Ram","Hari","Sita"]
})

df2=pd.DataFrame({
    "ID":[1,2,3],
    "Marks":[85,90,95]
})

print(pd.merge(df1,df2,on="ID"))

# Left Merge
print(pd.merge(df1,df2,on="ID",how="left"))

# Right Merge
print(pd.merge(df1,df2,on="ID",how="right"))

# Inner Merge
print(pd.merge(df1,df2,on="ID",how="inner"))

# Outer Merge
print(pd.merge(df1,df2,on="ID",how="outer"))

"""
----------------------------------------------------------
14. JOIN
----------------------------------------------------------
"""

print(df1.join(df2["Marks"]))

"""
----------------------------------------------------------
15. CONCATENATION
----------------------------------------------------------
"""

# Row Wise

print(pd.concat([df1,df2]))

# Column Wise

print(pd.concat([df1,df2],axis=1))

"""
----------------------------------------------------------
16. PIVOT TABLE
----------------------------------------------------------
"""

data={
    "Department":["IT","IT","HR","HR"],
    "Employee":["A","B","C","D"],
    "Salary":[50000,60000,35000,40000]
}

df=pd.DataFrame(data)

print(pd.pivot_table(df,
                     values="Salary",
                     index="Department",
                     aggfunc="mean"))

print(pd.pivot_table(df,
                     values="Salary",
                     index="Department",
                     aggfunc="sum"))

"""
----------------------------------------------------------
17. STATISTICS
----------------------------------------------------------
"""

print(df["Salary"].mean())

print(df["Salary"].median())

print(df["Salary"].mode())

print(df["Salary"].max())

print(df["Salary"].min())

print(df["Salary"].std())

print(df.describe())

"""
----------------------------------------------------------
18. EXPORT DATA
----------------------------------------------------------
"""

# CSV

# df.to_csv("student.csv",index=False)

# Excel

# df.to_excel("student.xlsx",index=False)

# JSON

# df.to_json("student.json")

"""
----------------------------------------------------------
19. RENAME COLUMN
----------------------------------------------------------
"""

print(df.rename(columns={"Salary":"Income"}))

"""
----------------------------------------------------------
20. DROP COLUMN
----------------------------------------------------------
"""

print(df.drop("Employee",axis=1))

"""
----------------------------------------------------------
21. ADD NEW COLUMN
----------------------------------------------------------
"""

df["Bonus"]=[5000,6000,4000,4500]

print(df)

"""
----------------------------------------------------------
22. DELETE ROW
----------------------------------------------------------
"""

print(df.drop(1))

"""
----------------------------------------------------------
23. UNIQUE VALUES
----------------------------------------------------------
"""

print(df["Department"].unique())

"""
----------------------------------------------------------
24. VALUE COUNTS
----------------------------------------------------------
"""

print(df["Department"].value_counts())

"""
----------------------------------------------------------
25. DUPLICATE VALUES
----------------------------------------------------------
"""

print(df.duplicated())

print(df.drop_duplicates())

"""
----------------------------------------------------------
26. IMPORTANT PROGRAMS
----------------------------------------------------------
"""

# Q1 Create DataFrame

data={
    "Name":["Ram","Hari","Sita"],
    "Marks":[80,90,85]
}

df=pd.DataFrame(data)

print(df)

#-------------------------------------

# Q2 Read CSV

  df=pd.read_csv("student.csv")

#-------------------------------------

# Q3 Filter Marks > 80

print(df[df["Marks"]>80])

#-------------------------------------

# Q4 Sort

print(df.sort_values("Marks"))

#-------------------------------------

# Q5 Find Average Marks

print(df["Marks"].mean())

#-------------------------------------

# Q6 Highest Marks

print(df["Marks"].max())

#-------------------------------------

# Q7 Lowest Marks

print(df["Marks"].min())

#-------------------------------------

# Q8 GroupBy

emp=pd.DataFrame({
    "Dept":["IT","IT","HR"],
    "Salary":[50000,60000,40000]
})

print(emp.groupby("Dept").mean())

#-------------------------------------

# Q9 Merge

a=pd.DataFrame({
    "ID":[1,2],
    "Name":["Ram","Hari"]
})

b=pd.DataFrame({
    "ID":[1,2],
    "Marks":[85,90]
})

print(pd.merge(a,b,on="ID"))

#-------------------------------------

'''