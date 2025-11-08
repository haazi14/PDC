# Find the sum and average of numbers in a list

numbers = [6, 6, 3, 8, -3, 2, 5, 44, 12]
total = 0

for val in numbers:
    total += val

average = total / len(numbers)

print("The sum is", total)
print("The average is", average)


# Check if a number is positive, negative, or zero

num = float(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")
