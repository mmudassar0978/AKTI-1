'''
fruits = ["Apple", "Banana", "Leechi", "Pine-apple", "Graps", "Apple"]

#names = ["Ali", "Mudassar", "Waleed", "Haris", "Nabeel"]


for i in range(len(fruits)):
    for j in range(0, len(fruits)-i-1):
        if fruits[j] > fruits[j+1]:   
            temp = fruits[j]
            fruits[j] = fruits[j+1]
            fruits[j+1] = temp

print("Fruit list after sorting : ", fruits)

'''

#Sets: No duplicate values,
# A = {1,2,3,4,5}
# B = {6,7,8,9,10}


# print(A.union(B))
# print(A.intersection(B))
# print(A - B)
# print(A + B)


'''
#Dictionary

person = {
    "name" : "Mudassar",
    "age" : 23,
    "cnic" : 37404-3456784-9
}

print(person["age"])
print(person.get("name"))

person["name"] = "Ali" # Update element
person["Phone"] = "0324554443"   #Add new element

print(person)

person.pop("age")
del person["name"]

print(person)

person["name"] = "Ali"
person["age"] = "23"   

print(person)

print(person.keys())
print(person.values())
print(person.items())



student = {
    "name" : "Ali",
    "class" : 9,
    "roll_no" : 12,
    "subjects" : ["English", "Urdu", "Math", "Chemistry"],
    "marks" : [84, 45, 65, 76],

    "GamesRating" : {
        "Football" : 9,
        "Cricket" : 10,
    },
}

sum=0
count = 0
for key in student.keys():
    if key == "marks":
        for i in student[key]:
            sum = sum + i
            count+=100

print("Average marks : ", (sum*100)/count)

'''


#Args and kwargs

student = {
    "name" : "Ali",
    "class" : 9,
    "roll_no" : 12,
    "subjects" : ["English", "Urdu", "Math", "Chemistry"],
    "marks" : [84, 45, 65, 76],

    "GamesRating" : {
        "Football" : 9,
        "Cricket" : 10,
    },
}

def cal_per(**kwargs):
    for key in student.keys():
        if key == "marks":
            for i in student[key]:
                sum = sum + i
                count+=100
    # print(type(args))
    # sum = 0
    # total = 0
    # for i in args:
    #     sum = sum + i
    #     total+=100
    # per = (sum/total)*100
    # return per


# Assignment, perform different operations


    

