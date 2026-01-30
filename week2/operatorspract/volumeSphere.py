import math

# Write a program that calculates and then outputs the volume of a sphere. The user should be able to
#pick the radius. Use the value of π from the math module in your calculation.

radiusCubed=(int(input("What is the radius of the sphere? ")))**3
sphereVol=radiusCubed*math.pi*(4/3)
print(f"The volume of the sphere is {sphereVol}.")