user_input = input("Enter numbers separated by spaces: ")
num_list = user_input.split()

num_list = [int(x) for x in num_list]
target = int(input("Enter the number to search: "))

for num in num_list:
	if num == target:
		print(target ," found in the list!")
		break
	else:
		print(target ," not found in the list.")