# for i in range(10):
#     if i == 4:
#         continue
#     print(i)


a = 10
        
def add(num1, num2):
    res = num1 + num2
    global a
    a = 4
    a = a + 1
    print(a)
    return res


add(4,4)