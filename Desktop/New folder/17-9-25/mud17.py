#fruits = ["apple","apple", "Avocado", "apple"]
# print(fruits)

# fruits.append("Orange")
# print(fruits)

# fruits.insert(0, "graps")
# print(fruits)

# fruits.extend(["lemon", "Anaar", "Dryfruit"])
# print(fruits)

# fruits[0] = "Leechi"
# print(fruits)

# fruits.remove("mango")
# print(fruits)

# fruits.pop()
# print(fruits)

# fruits.clear() # Delete complete list (items only not list)
# print(fruits)



'''
fruits1 = []

while True:
    ch = input("Please enter yes for adding more fruits and no for exit:  ")
    if ch == "yes":
        fruit = input("Please enter the fruits: ")
        fruits1.append(fruit)
    elif ch == "no":
        print(fruits1)
        exit()
    else:
        print("You entered an invalid input")

        '''

# for i in range(-len(fruits)):
#     print(fruits[i], i)
#     fruits.remove("apple")



def sorting_list(fruit):
    l1 = []
    for i in fruit:
        ch = i[0]
        l1.append(ch)
    print(l1)
    
    ch = l1[0]
    for j in ch:
        if j > ch:
            ch = j
            l1.append(ch)
    print(l1)
        
    
         
        
    
            
        


    



fruit_list = ["Apple", "Mango", "Avocado", "Banana", "Capri", "Leechi"]
sorting_list(fruit_list)



