# This program will look for the maximum and minimum of any integer array
int_list = [4, 5, 7, 2, 1, 0, 19, 2355]

# Set a maximum and minium dummy value
minNum = 100000
maxNum = 0

# Go through each eelment in the integer list.
for num in int_list:
  if num > maxNum:
    maxNum = num
  elif num < minNum:
    minNum = num

# Output the results
print(f"The maximum number is {maxNum} and the minimum number is {minNum}")
