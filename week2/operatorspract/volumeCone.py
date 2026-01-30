import math
#Write a program that calculates then outputs the volume of a cone.
#The user should be able to pick r (the radius) and h (the height).
#Use the value of π from the math module in your calculation.

radiusSquared=(int(input("What is the radius of the cone? ")))**2
heightCone=int(input("What is the height of the cone? "))

coneVol=math.pi*((radiusSquared*heightCone)/3)
print(f"The volume of the cone is {coneVol}.")