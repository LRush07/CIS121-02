#Write a program that calculates then outputs the area of a trapezoid. The user should be able to pick
#both bases and the height (that is: a, b, and h).

bottomBaseZoid=int(input("What is the bottom base of the trapezoid? "))
heightZoid=int(input("What is the height of the trapezoid? "))
topBaseZoid = int(input("What is the top base of the trapezoid? "))

zoidArea = ((bottomBaseZoid + topBaseZoid) / 2) * heightZoid      #using formula for trapezoid
print(f"The area of the trapezoid is {zoidArea}")

#2.2