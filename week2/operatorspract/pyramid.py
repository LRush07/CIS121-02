#Write a program that calculates then outputs the volume of a right square pyramid. The user should
# be able to pick b (the base edge) and h (the height).

baseEdgeSquared=(int(input("What is the base edge of the pyramid? ")))**2
heightPyra=int(input("What is the height of the pyramid? "))

pyraVolume=(baseEdgeSquared*heightPyra)/3
print(f"The volume of the pyramid is {pyraVolume}.")