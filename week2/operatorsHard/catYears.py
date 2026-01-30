#Calculate age in cat years. Cats have 9 lives. As a result, 1 cat year is equal to 9 human years

# repurposed dogYear code
humanYear=float(input("What is your age? "))    #type casting to float to make sure division works and has decimal points
catYear=humanYear/9  # dividing human years by 9
print(f"Your age in cat years is {round(catYear, 2)}.")    # using format function to output variable as string and using round to 2 decimal points to make output cleaner


# Modify your code above to report age in years, months, and days instead of fractional years

humanYearA=float(input("What is your age? "))         
catYearA=int(humanYearA/9)       # type casting to int to not have decimals and dividing by 9
catMonth=int(((humanYearA/9)-catYearA)*12)       # using humanYearA to keep the decimal (2.4) using "-catYearA" to isolate decimal (0.4) and multiplying by 12 to get number of months
catDays=int(((humanYearA/9-catYearA)*12-catMonth)*30)       # refer to last note, again using previous to keep decimal, using "-catMonth" to isolate decimal and multiplying by 30 to get number of days

print(f"Your age in dog years is {catYearA} years, {catMonth} months, and {catDays} days old.")      # using format function to add variable into string output

