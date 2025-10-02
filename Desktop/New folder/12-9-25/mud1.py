# p1 = ("Mudassar", 1, 3.9, "Ali") #tuple
# print(p1)

# p1 = {"Mudassar", 1, 3.9, "Ali"}  #set
# print(p1)

'''
marks = int(input("Please enter marks "))  

if marks >= 50 and marks <= 60:
    print("Grade D")
elif marks > 60 and marks <= 70:
    print("Grade C")
elif marks > 70 and marks <= 80:
    print("Grade B")
elif marks > 80 and marks <= 90:
    print("Grade A")
elif marks > 90 and marks <= 100:
    print("Grade A+")
elif marks > 100 or marks < 0:
    print("Please enter valid marks!")
else:
    print("FAIL")

'''

#Even/Odd checking
'''
choice = int(input("Please enter a number, 1 for Even/Odd and 2 for Prime number: "))
num = int(input("Enter the number for checking :"))

if choice == 1:
    if num % 2 == 0:
        print("The number is Even")
    else:
        print("The number is Odd")
elif choice == 2:
    if num % 2 == 0 or num % 7 == 0 or num % 11 == 0 or num % 17 == 0 or num % 19 == 0:
        print("The number is prime")
    else:
        print("Number is not prime")
else:
    print("You entered an invalid number!")

'''

num = int(input("Enter a number : "))
for i in range(2, int(((num**0.5) + 1))):
    if num % i == 0:
        print("The number is not prime.")
    else:
        print("The number is prime.")

# num = int(input("Enter a number : "))
# for i in range(2, int(((num**0.5) + 1))):
#     if num % i == 0:
#         print("The number is not prime.")
#     else:
#         print("The number is prime.")



'''
Assignment
take year as user input and check weather it is leap or not.
'''
        
        


