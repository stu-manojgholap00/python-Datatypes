#This program is related to python datatypes.........
# 1.Integer Datatype
age=50
num=20
print(age+num)
print(type(num))
# 2. Float Datatype
price= 99.343
print(type(price))

#3.String Data Types.
name="manoj"
fath_name='Dinesh'
Last_name="'Gholap'"
print(type(name))
print(type(Last_name))
print(type(fath_name))

#4. Boolean (bool)
age=True
print(type(age))
# 5. List
#Lists are written in []brackets.
#It allows duplicate values.
#List are ordered.
#We can modify list any time.
subjects=["python","C++","DBMS","OOP"]
print(type(subjects))
print(subjects)
# in list python contains index 0 and c contains 1 and so on.....
# we can access each item in list using its indexes.
print(subjects[0])
print(subjects[1])

#6.Tuple 
#tuples are same as lists but it was written in parantheses ().
colors=("Red","Yellow")
# Also we can access the data in tuple using its indexes
print(colors[0])

#7.Sets
# It is used to store unique valuse in one variable.
# sets are written in {....}.
# We can modify the set.
#Sets are unordered.
# we can add new element in set using add() function.
numbers={6,8,3,6,7}
print(type(numbers))
numbers.add(10)
print(numbers)

# 8.Dictionary (dict)
# it is used to store data in key-value pairs.
# dict are written i {......}
# we can easily modify it.
# Each value in dictonary has its unique key.
student={
    "Name": "Manoj GHolap",
    "Age": 18,
    "Branch": "COmputer"
}
print(type(student))
print(student)
#we can access data in dict using:-
print(student["Name"])
# Modifying the dict:-
student["Age"]=21
print(student)

#9.Complex
# It is used to store the complex numbers have real and imaginary part.
#In python , j represent the imaginary part 
a=5+3j
print(a)
print(type(a))

#10.None Type
# It is used to represent the absence of value to that variable.
a=None
print(type(a))