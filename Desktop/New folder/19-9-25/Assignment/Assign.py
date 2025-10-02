def seven(list1):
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
    


def eight(list1):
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
   


def nine(list1):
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
    

def ten(list1):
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



def school_level(list1):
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
    
    
    
        
       

# Main Code

with open('data.txt', mode = 'r') as f:
    data = f.read()

    data_list = eval(data)
    data_dict = data_list[0]
    student = data_dict["students"]

    list1, list2, list3, list4, list5 = [], [], [], [], []

    for i,j in enumerate(student):
        if j["Class"] == "7th":
            list1.append(j)
        
        if j["Class"] == "8th":
            list2.append(j)

        if j["Class"] == "9th":
            list3.append(j)

        if j["Class"] == "10th":
            list4.append(j)

        if j["Class"] == "7th" or j["Class"] == "8th" or j["Class"] == "9th" or j["Class"] == "10th":
            list5.append(j)



    with open("Report.txt", mode = 'w') as f:
        avg, name1, marks1, name2, marks2 = seven(list1)
        f.write("CLASS 7TH\n")
        f.write(f"Average marks : {avg}\n")
        f.write(f"Highest marks : {name1} {marks1}\n")
        f.write(f"Lowest marks  : {name2} {marks2}\n\n")

        avg, name1, marks1, name2, marks2 = eight(list2)
        f.write("CLASS 8TH\n")
        f.write(f"Average marks : {avg}\n")
        f.write(f"Highest marks : {name1} {marks1}\n")
        f.write(f"Lowest marks  : {name2} {marks2}\n\n")

        avg, name1, marks1, name2, marks2 = nine(list3)
        f.write("CLASS 9TH\n")
        f.write(f"Average marks : {avg}\n")
        f.write(f"Highest marks : {name1} {marks1}\n")
        f.write(f"Lowest marks  : {name2} {marks2}\n\n")

        avg, name1, marks1, name2, marks2 = ten(list4)
        f.write("CLASS 10TH\n")
        f.write(f"Average marks : {avg}\n")
        f.write(f"Highest marks : {name1} {marks1}\n")
        f.write(f"Lowest marks  : {name2} {marks2}\n\n")

        avg, name1, marks1, name2, marks2 = school_level(list5)
        f.write("SCHOOL LEVEL\n")
        f.write(f"Average marks : {avg}\n")
        f.write(f"Highest marks : {name1} {marks1}\n")
        f.write(f"Lowest marks  : {name2} {marks2}\n\n")


   
    