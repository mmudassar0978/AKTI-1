
# Web scrapping, important concept
# Adoptive streaming
   
class Task():
    def __init__(self, l1):
        self.l1 = l1

    def display_l1(self):
        if self.l1 == []:
              print("The list is empty.")
        else:
            for i, task in enumerate(self.l1):
                print("{Title : ", task['Title'], ",", "Description : ", task['Description'],"}")


class Task_Manager():
    def __init__(self, l2):
        self.l2 = l2

    def Add_new_item(self, title, description):
        l3 = {
            "Title": title,
            "Description": description
        }
        
        self.l2.append(l3)

    def Update_item(self, index, title, des):
            self.l2[index]["Title"] = title
            self.l2[index]["Description"] = des

    def Delete_item(self, index):
            self.l2.pop(index)

            
        
        


task = [
        {
            "Title" : "Make a list",
            "Description" : "List can be created by a square bracket, containing different datatypes"
        }, 
        {
            "Title" : "Make a tuple",
            "Description" : "Tuple can be created by a small bracket, containing different datatypes"
        }, 
        {
            "Title" : "Make a dictionary",
            "Description" : "Dictionary can be created by a curly bracket, containing different datatypes in key-value pairs"
            
        }, 
        {
            "Title" : "Make a set",
            "Description" : "Set can be created by a curly bracket, containing different datatypes with no repeation in data"
        }]

obj1 = Task(task)
obj2 = Task_Manager(task)


while True:
    print(" ")
    choice = int(input("1 for adding item\n2 for updating item\n3 for deleting item\n4 for displaying items\n5 for exit the programm\n Enter repective number for any operation to perform : "))
    print(" ")


    if choice == 1:
        title = input("Enter the task name : ")
        description = input("Enter the task description : ")
        obj2.Add_new_item(title, description)

    elif choice == 2:
        index = int(input("Please enter the index of the item you want to update : "))
        title1 = input("Enter the new title : ")
        des = input("Enter the new description : ")
        if index >= 0 and index < len(task):
            obj2.Update_item(index, title1, des)
        else:
             print("Enter a valid index!")

    elif choice == 3:
        index = int(input("Please enter the index of the item you want to update : "))
        if index >= 0 and index < len(task):
            obj2.Delete_item(index)
        else:
             print("Enter a valid index!")

    elif choice == 4:
        obj1.display_l1()
    elif choice == 5:
        break
    else:
        print("Please enter a valid choice!")



