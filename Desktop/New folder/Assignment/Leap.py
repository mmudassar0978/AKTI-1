
yrs = int(input("Kindly Enter a year: "))


if yrs > 0:
    if (yrs % 4 == 0 and yrs % 100 != 0) or (yrs % 100 == 0 and yrs % 400 == 0):
        print("The year is a Leap year.")
    else:
        print("The year is not a Leap year.")
else:
    print("Enter a valid year.")
