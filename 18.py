user_input = input("Enter numbers separated by spaces: ")

t = tuple(int(x) for x in user_input.split())
print("Original Tuple:", t)

choice = input("Do you want to add or remove an element? (add/remove): ").lower()

if choice == "add":
    value = int(input("Enter value to add: "))
    temp = list(t)        # Convert tuple to list
    temp.append(value)
    t = tuple(temp)       # Convert back to tuple
    print("Updated Tuple:", t)

elif choice == "remove":
    value = int(input("Enter value to remove: "))
    temp = list(t)
    if value in temp:
        temp.remove(value)
        t = tuple(temp)
        print("Updated Tuple:", t)
    else:
        print("Value not found in tuple.")

else:
    print("Invalid choice.")
