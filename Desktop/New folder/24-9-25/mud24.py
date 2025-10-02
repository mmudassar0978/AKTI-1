# Recursion

'''
def disk_pattern(disks, post1, post2, post3):
    disk_dict = {}
    if disks <= 0:
        print("Please enter valid number of disks")
    elif disks == 1:
        print("Disk {} moves from {} to {}".format(disks, post1, post3))
    else:
        disk_pattern(disks-1, post1, post3, post2)
        print("Disk {} moves from {} to {}".format(disks, post1, post3))
        disk_pattern(disks-1, post2, post1, post3)
        
    
        
    

disk = int(input("Please enter the number of disks : "))
P1 = "A"
P2 = "B"
P3 = "C"
disk_pattern(disk, P1, P2, P3)

'''


def square(list1):
        list2 = list1.copy()
        if list1 == []:
                return []
        else:
            num1 = [list2[0] * list2[0]]
            list2.pop(0)
            return  num1 + square(list2)
        


l1 = [2,3,4,5,6, 7]
l2 = square(l1)
print(l1)
print(l2)
