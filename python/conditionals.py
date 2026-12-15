#if statement is used when there is a condition whihc is true and u want to excecute a part of code
#else is to do if the condition of if is false
age=int(input("enter ur age: "))
if age>=100:
    print("u are too old mate to sign up")
elif age >=18:
    print("your are eligible ")
elif age<0:
    print("age must be in positive numbers")
else:
    print("u are not eligible  you have to be 18+ to enter this ")

#asking user the food 
response=input("would u liek some food ??(y/n) ")
if response=="y":#double == is used to compare stufff
    print("here is ur food " )
else:
    print("no food ,its okay ahve a great day30")

#asking user to type his or her name 
name=input("wat is ur name hehhehe? ")
if name=="":
    print("you did not enter ur name empty")
else:
    print(f"Your name is {name},this ")

#using boolean
for_sale=True
if for_sale:
    print("item is for sale ")
else:
    print("the item is not for sale")

