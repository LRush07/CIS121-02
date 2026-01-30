import math



sum = 5+10
# print(sum)

product=5*2
# print(product)

subtraction=sum-product
#print(subtraction)

division=sum/2
#print(division)

modulus=division%2 # 7.5 Mod 2 = 1.5 (2*3=6 , 7.5-6=1.5)
#print(modulus)

floorDiv=10//3 # 10/3=3.333333333... 10//3=3 
#print(floorDiv)

floorDiv2=int(10/3) # type casting into a different data type, float=>int
#print(floorDiv2)

pie= round(math.pi, 1)  # rounds ___, to ___ decimal place
#print(pie)

radius=5           # rSquared=radius**2 # 5^2
areaCircle=(radius**2)*math.pi         # areaCircle=math.pi*rSquared
print(areaCircle)

volumeSphere=(radius**3)*math.pi*(4/3)
print(volumeSphere)

print(f"If the radius is {radius} the area is {round(areaCircle,1)} and the volume is {round(volumeSphere,1)}")

