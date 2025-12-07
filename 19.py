n = int(input("Enter number of classes: "))

class_teachers = {}

for i in range(n):
    class_name = input("Enter class name: ")
    teacher_name = input("Enter class teacher's name: ")
    class_teachers[class_name] = teacher_name

print("\nClass - Teacher details:")
for c, t in class_teachers.items():
    print(f"{c} : {t}")

search_class = input("\nEnter class to search: ")

if search_class in class_teachers:
    print(f"Class teacher of {search_class} is {class_teachers[search_class]}")
else:
    print("Class not found!")
