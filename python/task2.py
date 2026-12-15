#create a shopping cart
item=input("name of the item? ")
price=float(input("what is teh price of teh item?"))
quant=int(input("how mnay items are u going to take ? "))
total=quant*price
print(f"Total amount u ahve to pay is {total:2}")
