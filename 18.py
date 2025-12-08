numbers = input("Enter numbers separated by spaces: ")

t = tuple(int(num) for num in numbers.split())
print("Original Tuple:", t)

choice = input("Do you want to add or remove an element? (add/remove): ").lower()

match choice:
    case "add":
        value = int(input("Enter value to add: "))
        temp_list = list(t)    
        temp_list.append(value)
        t = tuple(temp_list)   
        print("Updated Tuple:", t)

    case "remove":
        value = int(input("Enter value to remove: "))
        temp_list = list(t)
        if value in temp_list:
            temp_list.remove(value)
            t = tuple(temp_list)
            print("Updated Tuple:", t)
        else:
            print("Value not found in tuple.")

    case _:
        print("Invalid choice. Please enter 'add' or 'remove'.")
