marks =[]
n = int(input("How many marks do you want to enter? "))

for i in range(n):
	m = int(input("Enter mark: "))
	marks.append(m)

failing = []
for m in marks:
	if m < 40:
		failing. append (m)

minimum = min (marks)
maximum = max (marks)
average = sum (marks) / len (marks)

print("Marks entered:", marks)
print("Failing marks (<40):", failing)
print("Minimum mark:", minimum)
print ("Maximum mark:", maximum)
print ("Average mark:", average)