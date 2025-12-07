n = int(input("Enter how many numbers you want in the list: "))
numbers = []

for i in range(n):
	num = int(input("Enter number: "))
	numbers. append (num)

positive = []
negative = []

for num in numbers:
	if num >= 0:
		positive. append (num)
	else:
		negative. append (num)

print( "Original List:", numbers)
print("Positive Numbers:", positive)
print ("Negative Numbers:", negative)