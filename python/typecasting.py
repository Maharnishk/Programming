#typecasting is converting one variable from one data type to another data type
#str(),int(),bool(),float()
name=("jobs")
age=42
gpa=9.8
is_student=False
type(age)
print(type(age))# this will print the current data type of the variable
#typecasting gpa to int before it was float
gpa=int(gpa)
print(type(gpa))
print(gpa)

#try casting age to float
age = float(age)
print(type(age))
print(age)

#typecasting age to str
age=str(age)
print(type(age))
print(age)
print(len(age))

#String concatination doesnt happen when u type cast to a int
#boool
#if the text si empty the bool will return flase if not true
name=bool(name)
print(name)

dfsadfasdfasdf