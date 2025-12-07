numbers = [14, 1, 9, 3, 7, 1, 51]

numbers. sort ()
print("Sorted List:", numbers)

numbers. append (10)
print("After appending 10:", numbers)

numbers. remove (1)
print("After removing first 1:", numbers)

popped = numbers.pop ()
print("Popped element:", popped)

if popped in numbers:
	print(popped, "is still in the list.")
else:
	print (popped, "is NOT in the list.")