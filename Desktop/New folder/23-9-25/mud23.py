'''
list1 = ["M1", "M2", "M3"]

def copy_list(list1):
    ai = list1.copy()
    ai.append("M4")
    return ai

res = copy_list(list1)
print(res)

'''

# output -> ["M1", "M2", "M3", "M5"]
# Pure function concept -> .copy() function of list, an indepedent copy
# Recursion

# Call_stack concept, it has an upper limit. whan recursion etc function used it gives and error when callstack limits exceeded.


def fac(num):
    if num == 0:
        return 1
    else:
        return num*fac(num - 1)
 

num = int(input("Enter a number : "))
res1 = fac(num)
print("Result : ", res1)





