def Each_class_students_progress(list1):
    marks1 = 0
    marks2 = 1000
    avg = 0
    sum1 = 0
    count = 0
    name1 = ''
    name2 = ''

    for i in list1: 
        if marks1 < sum(list(i["Marks"].values())):
            marks1 = sum(list(i["Marks"].values()))
            name1 = i["StudentName"]
        if marks2 > sum(list(i["Marks"].values())):
            marks2 = sum(list(i["Marks"].values()))
            name2 = i["StudentName"]
        sum1 = sum1 + sum(list(i["Marks"].values()))
        count+=1
        
    avg = sum1/count
    return avg, name1, marks1, name2, marks2



with open('data.txt', mode = 'r') as f:
    data = f.read()

    data_list = eval(data)
    data_dict = data_list[0]
    students = data_dict["students"]
    classes_dict = {}

    
    for i in students:
        class_name = i["Class"]
        if class_name not in classes_dict.keys():
            classes_dict[class_name] = []
        classes_dict[class_name].append(i)

    classes_dict["SCHOOL LEVEL"] = students  

    with open("Report.txt", mode='w') as f:
        for class_name, list1 in classes_dict.items():
            avg, name1, marks1, name2, marks2 = Each_class_students_progress(list1)
            if class_name != "SCHOOL LEVEL":
                f.write(f"CLASS {class_name}\n")
            else:
                f.write(f"{class_name}\n")

            f.write(f"Average marks : {avg}\n")
            f.write(f"Highest marks : {name1} {marks1}\n")
            f.write(f"Lowest marks  : {name2} {marks2}\n\n")

    
