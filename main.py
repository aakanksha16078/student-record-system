Student = {}

num = int(input("For how many students? : "))

for i in range(num):

    name = input("Enter student name : ")
    marks = int(input("Enter marks : "))

    Student[name] = marks

print("\nStudent Records:")
print(Student)

topper = max(Student, key=Student.get)

print("\nTopper is :", topper)
print("Marks :", Student[topper])

average = sum(Student.values())/len(Student)
print("The Average ",average)