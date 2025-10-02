# products = [
#     ["A", 250],
#     ["B", 300],
#     ["C", 200]
# ]

# for product in products:
#     name = product[0]
#     price = product[1] 

#     if price > 230:
#         print(product)


# p = ["P1", "P2", "P3", "P4"]

# i = 0

# while i < len(p):
#     if p[i] == "P3":
#         i = i+1
#         continue
#     print(p[i])
#     i = i+1


'''
cars = ["car A", "car B", "car C", "car D"]

i = 0
while i < len(cars):
    if cars[i] == "car C":
        print("The index of car C is :", i)
    i = i+1

for i in range(len(cars)):
    if cars[i] == "car C":
        print("The index of 'car C' is :", i)

for i in cars:
    if i == "car C":
        print("The index of car C is :", cars.index(i))

'''

'''
loop for and print each value;
inside foro loop greater 45 with cond;
now under 45 print;
update for loop to find index 36;
create new var count outside for loop, increament and print outside ;
find and break,
'''

#num = [22, 26, 30, 34, 36, 38, 40, 42, 44, 45, 48, 50, 55, 58, 59, 60]

# count = 0
# for i in range(len(num)):
#     count+=1
#     print(num[i])
# print("Total length of list is : ", count)

'''
list1 = []
list2 = []
for i in range(len(num)):
    if num[i] > 45:
        list1 = list1 + [num[i]]
    if num[i] < 45:
        list2 = list2 + [num[i]]

print("Number lower then 45 are :", list2)
print("Numbers greater then 45 are :", list1)
'''


# for i in range(len(num)):
#     if num[i] == 36:
#         print("The index of 36 is : ", i)
#         break





'''
Assignment
5 students (name + marks) with separate 2 lists, loop on marks list with less then 50 marks student fails. at the end print name, makrs, grades of each. Also prine top, average and lowest student(name, makrs, grades)
'''

student_name = ["Ali", "Mudassar", "Waleed", "Haris", "Nabeel"]
student_marks = [94, 75, 45, 81, 62]
student_grades = []


for i in range(len(student_marks)):
    if student_marks[i] < 0 or student_marks[i] > 100:
        print("Enter valid marks for student.")
    elif student_marks[i] >= 50 and student_marks[i] <= 60:
        print(student_marks[i], student_name[i],"Grade D")
        student_grades.append("Grade D")
    elif student_marks[i] > 60 and student_marks[i] <= 70:
        print(student_marks[i], student_name[i], " ", "Grade C")
        student_grades.append("Grade C")
    elif student_marks[i] > 70 and student_marks[i] <= 80:
        print(student_marks[i], student_name[i],"Grade B")
        student_grades.append("Grade B")
    elif student_marks[i] > 80 and student_marks[i] <= 90:
        print(student_marks[i], student_name[i], "  ", "Grade A")
        student_grades.append("Grade A")
    elif student_marks[i] > 90 and student_marks[i] <= 100:
        print(student_marks[i], student_name[i], "    ","Grade A+")
        student_grades.append("Grade A+")
    else:
        print(student_marks[i], student_name[i], " ", "FAIL")
        student_grades.append("FAIL")


max_marks = student_marks[0]
min_marks = student_marks[0]
count = 0
num1 = 0
num2 = 0

for mark in student_marks:
    if mark > max_marks:
        max_marks = mark
        num1 = student_marks.index(max_marks)
    if mark < min_marks:
        min_marks = mark
        num2 = student_marks.index(min_marks)
    count = count + mark
avg = count / len(student_marks)

print(" ")
print("Student with heighest marks is ", student_name[num1], " and his marks is : ", max_marks, " ", student_grades[num1])
print("Student with lowest marks is ", student_name[num2], "and his marks is : ", min_marks, " ",student_grades[num2])
print("Average marks of the students are : ", avg)





        