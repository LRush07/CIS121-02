# You are counting points for a basketball game. Ask the user the amount of 3-pointers scored and the
#amount 2-pointers scored, find the final points for the team and output the value.
#For example, if a team scored 5 2-pointers and 7 3-pointers, then their score would be 31.
#If a team scored 6 2-pointers and 5 3-pointers, then their score would be 27.

threePointers=3*int(input("How many 3 pointers were scored? "))     #multiplying by 3 while defining variable to keep clean
twoPointers=2*int(input("How many 2 pointers were scored? "))        #multiplying by 2 while defining variable to keep clean 
totalScore=threePointers+twoPointers
print(f"The total score of the game is {totalScore}.")

#2.1