#input()= it is a function that prompt the user t enter data
#            returns the entered data as a string
name=input("What is ur name ?? ")
age=int(input("What is ur age ?? "))
#this will type cast age into interger so that u can add and tell ur age
age=int(age)#instead of using it in a new line u can typecast in the input fuctionitself

age+=1

print(f"hello {name}")
print(f"you are {age} years old ")
print(f"updated age : {age}")
