user_input = input("Enter numbers separated by spaces: ")
numbers = [int(x) for x in user_input.split()]

numbers.sort()

second_smallest = numbers[1]
second_largest = numbers[-2]

print("Sorted List:", numbers)
print("Second Smallest:", second_smallest)
print ("Second Largest:", second_largest)