while True:
    try:
        x = float(input("Give me a number from 1 to 10: "))  # Get a number
        if x >= 1 and x <= 10:  # Check if it is between 1 and 10
            print("Thank you")  # good, say thank you
            break  # break out from the loop
        else:
            print("No that is not between 1 and 10")  # but if it is not then "complain"
    except:
        print("No, that is not a number")  # this runs if IT IS NOT AN NUMBER AND WOULD CRASH

print("Your number is", x)
