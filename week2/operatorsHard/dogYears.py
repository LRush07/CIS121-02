# 1 human year = 7 dog years
# Write some code that takes a human age and translates it into dog age

humanYear=float(input("What is your age? "))    #type casting to float to make sure multiplying works and has decimal points
dogYear=humanYear*7  # multiplying by 7
print(f"Your age in dog years is {round(dogYear, 2)}.")    # using format function to add variable into string output, using round to 2 decimal places to make output cleaner


# Modify your code above to report age in years, months, and days instead of fractional years.

humanYearA=float(input("What is your age? "))          #type casting to float to make sure multiplying works and has decimal points
dogYearA=int(humanYearA*7)       # type casting to int to not have decimals and multiplying by 7
dogMonth=int(((humanYearA*7)-dogYearA)*12)        # using humanYearA to keep the decimal (14.7) using "-dogYearA" to isolate decimal (0.7) and multiplying by 12 to get number of months
dogDays=int(((humanYearA*7-dogYearA)*12-dogMonth)*30)        # refer to last note, again using previous to keep decimal, (~8.4), using "-dogMonth" to isolate decimal (0.4) and multiplying by 30 to get number of days


print(f"Your age in dog years is {dogYearA} years, {dogMonth} months, and {dogDays} days old.")      # using format function to add variable into string output

