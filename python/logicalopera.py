#logical operators =evaluate multiple conditions (or and not )
#                   or=atleast one condition must be true 
#                   and = both the conditions must be ture
#                   not = inverts the condition(not false and not true)'

#or
temp=25
is_raining=True
if temp>35 or temp<0 or is_raining:
    print("teh outdoor event is cancelled ")
else:
    print("out dorr is schedules")
#and
temperature=21
is_sunny=True
if  temperature>30 and is_sunny:
    print("its hot 💭💭☁️")
elif temperature<=0 and is_sunny:
    print("it is NOT hot 🏢💭✅")
elif 28>temp>0 and is_sunny:#this will create a range for thsi temp
    print("its sunny and war out side 🔥🔥")
#not 
if  temperature>30 and not is_sunny:
    print("its hot 💭💭☁️")
elif temperature<=0 and not is_sunny:
    print("it is NOT hot 🏢💭✅")
elif 28>temp>0 and not is_sunny:
    print("its sunny and war out side 🔥🔥")