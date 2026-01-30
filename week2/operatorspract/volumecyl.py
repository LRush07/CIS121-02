import math
#import math to use math.pi function

#Write a program that calculates the volume of a cylinder. The user should be able to pick the height
# and radius. Use the value of π from the math module in your calculation

heightCyl=int(input("What is the height of the cylinder? "))
radiusCylSquared=(int(input("What is the radius of the cylinder? ")))**2     #exponent to 2 while assigning variable
cylVolume=math.pi*heightCyl*radiusCylSquared      # multiplying all parts together
print(f"The volume of the cylinder is {cylVolume}.")

#2.3 