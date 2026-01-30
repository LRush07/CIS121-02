


humanYear=float(input("What is your age? "))    #type casting to float to make sure math functions work and has decimal points
horseYear=3*(((((humanYear)**2)-47)/7)+12)   #refer to formula to calculate 
print(f"Your age in dog years is {round(horseYear, 4)}.")   # using format function to output variable nicely, round function to round to 4 decimal places.


#Modify your code above to report age in years, months, and days instead of fractional years

humanYearA=float(input("What is your age? "))          #type casting to float to make sure math functions work and has decimal points
horseYearA=int(3*(((((humanYear)**2)-47)/7)+12))       # type casting to int to not have decimals and use horse formula
horseMonth=int((3*(((((humanYear)**2)-47)/7)+12)-horseYearA)*12)        # using humanYearA to keep the decimal (77.5714) using "-horseYearA" to isolate decimal (0.5714) and multiplying by 12 to get number of months
horseDays=int(((3*(((((humanYear)**2)-47)/7)+12)-horseYearA)*12-horseMonth)*30)        # refer to last note, again using previous to keep decimal, using "-horseMonth" to isolate decimal and multiplying by 30 to get number of days


print(f"Your age in horse years is {horseYearA} years, {horseMonth} months, and {horseDays} days old.")      # using format function to add variable into string output
