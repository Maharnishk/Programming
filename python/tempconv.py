#temperature conversion form c to f
unit=input("enter the unit of temp (C/F): ")
temp=float(input("enter the temperature: "))
if unit=="C":
    final_temp=round((temp*9/5)+32,1)
    print(f"the temperature in farenheit is {final_temp} degrees")
elif unit=="F":
    final_temp=round((temp-32)*5/9,1)    
    print(f"teh temperature in celcius is {final_temp} degree")
else:
    print(f"{unit} is a invalid unit , enter valid one ")