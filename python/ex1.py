#circumfernce of a circle
#c=2*Pi*r
import math
radius=float(input("enter the raduis of the circle: "))
pi=math.pi
circum=2*pi*radius
print(f"the circumference of the cirle is {round(circum,2)}")#this will round to 2 decimal points in the deciamls

#find the area of the circle 
#area=pi*r*r
radius1=float(input("enter the radius of circle : "))
area=math.pi*pow(radius1,2)
print(f" The area of teh cirlce is given as {round(area,2)}")

#cal teh hypotenuse of triangle
#c=rootof asquare plus bsquare
a=float(input("enter the value of a :"))
b=float(input("enter  the value of b: "))
c=math.sqrt(pow(a,2)+pow(b,2))
print(f"the hypotenuse of the traingle is {round(c,2)}")