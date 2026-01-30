import math

#Write a program that calculates and then outputs the area of a semi–circle. The user should be able
#to pick the radius. Use the value of π from the math module in your calculation

radiusSquared=(int(input("What is the radius of the semi-circle? ")))**2
semiArea=radiusSquared*math.pi*(1/2)
print(f"The area of the semi-circle is {semiArea}.")