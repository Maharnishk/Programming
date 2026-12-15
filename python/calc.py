#simple calc program
operator=input("enter a operator to perform(+ - * /): ")
num1=float(input("enter the number 1: "))
num2=float(input("enter the number 2: "))
if operator=="+":#we can also create a result variable and perform teh opertor action there 

    print(f"the answer is {num1+num2}")
elif operator=="-":
    print(f"the answer is{num1-num2} ")
elif operator=="*":
    print(f"the answer is {num1*num2}")
elif operator=="/":
    print(f"the answer is {num1/num2}")
else:
    print(f"{operator} is invalid,enter the valid operator ")        
 